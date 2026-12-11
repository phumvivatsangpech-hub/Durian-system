/// Warnings when a product is picked in S3 (design doc 2.5, plus the group
/// checks of 2.3 / 2.4). Warnings never block saving. The logic returns
/// codes and values only; the screen turns them into ARB strings.
library;

import 'dates.dart';
import 'disease.dart';
import 'generations.dart';
import 'inputs.dart';
import 'logic_ref.dart';

/// Values as written in active_ingredients.csv.
abstract final class RefValues {
  static const thaiStatusBanned = 'ห้ามใช้';
  static const thaiStatusUnregistered = 'ไม่มีทะเบียนที่ใช้ได้';

  /// Only `high` warns (Q43); moderate / low do not in round 1.
  static const beeHigh = 'high';
}

enum SprayWarningKind {
  /// Red, "[ห้ามใช้] ... ระบบบันทึกให้ได้ แต่ไม่ควรใช้อีก". Needs confirm.
  banned,

  /// Orange, "... ไม่มีทะเบียนที่ใช้ได้แล้ว ...".
  unregistered,

  /// Red full-width banner, spray day inside a flowering period the user set
  /// (Q30): "สารนี้มีพิษต่อผึ้ง ควรพ่นช่วงเย็นหลังผึ้งกลับรัง". No confirm.
  beeFlowering,

  /// Bee icon line outside flowering (or no period set):
  /// "อันตรายต่อผึ้ง ห้ามพ่นช่วงดอกบาน".
  beeIcon,

  /// Orange, product registration expired before the spray day.
  registrationExpired,

  /// "รอระบุสารออกฤทธิ์ ..." tap → S13.
  needIngredient,

  /// Orange "งดใช้ ... งดใช้ถึง `until` ใช้ได้อีกครั้งตั้งแต่ `freeOn`".
  /// Needs confirm.
  groupResting,

  /// "สารกลุ่ม G ใช้ได้ 1 ครั้งต่อรุ่น รุ่นปัจจุบันใช้แล้ว".
  oncePerGenerationUsed,

  /// Per-365-day cap of one active ingredient (Q27).
  aiYearCap,

  /// Disease side "[ต้องสลับกลุ่ม]".
  diseaseNeedOtherGroup,

  /// Disease side per-365-day cap of a FRAC group.
  diseaseYearCap,

  /// `app_message_th` from disease_rules.csv (e.g. metalaxyl), always shown.
  diseaseMessage,
}

class SprayWarning {
  const SprayWarning(
    this.kind, {
    this.aiId,
    this.group,
    this.until,
    this.freeOn,
    this.unverified = false,
    this.message,
  });

  final SprayWarningKind kind;
  final String? aiId;
  final String? group;

  /// Last resting day (shown "งดใช้ถึง ...").
  final DateTime? until;

  /// First usable day ("ใช้ได้อีกครั้งตั้งแต่ ...").
  final DateTime? freeOn;

  /// Append "(ข้อมูลยังไม่ยืนยัน)" (bee_verified = 0).
  final bool unverified;

  /// Text from the data (diseaseMessage) — shown as is.
  final String? message;

  /// The save confirm box lists only resting groups and banned substances.
  bool get needsConfirm =>
      kind == SprayWarningKind.banned || kind == SprayWarningKind.groupResting;

  @override
  String toString() =>
      'SprayWarning($kind, ai=$aiId, group=$group, until=$until, '
      'freeOn=$freeOn, unverified=$unverified)';
}

/// Bee warning for one active ingredient, or null (design 2.5, Q30, Q43).
SprayWarning? beeWarning(
  LogicRef ref,
  String aiId,
  DateTime sprayedOn,
  List<DayRange> floweringPeriods,
) {
  final a = ref.ai[aiId];
  if (a == null || a.beeToxicity != RefValues.beeHigh) return null;
  final inFlowering = floweringPeriods.any((p) => p.contains(sprayedOn));
  return SprayWarning(
    inFlowering ? SprayWarningKind.beeFlowering : SprayWarningKind.beeIcon,
    aiId: aiId,
    unverified: !a.beeVerified,
  );
}

/// All warnings for one product line.
///
/// - [insectStatusByGroup]: IRAC group → status for the open targets
///   (already combined with [combineStatuses] when several targets).
/// - [diseaseStatusByGroup]: FRAC group → status for the chosen diseases.
/// - [uses]: other sprays (exclude the one being edited) for the 365-day cap.
List<SprayWarning> itemWarnings(
  LogicRef ref,
  SprayItemFact item, {
  required DateTime sprayedOn,
  List<DayRange> floweringPeriods = const [],
  Map<String, InsectGroupStatus> insectStatusByGroup = const {},
  Map<String, DiseaseGroupStatus> diseaseStatusByGroup = const {},
  List<GroupUse> uses = const [],
}) {
  final day = asDay(sprayedOn);
  final out = <SprayWarning>[];
  if (item.needIngredient) {
    out.add(const SprayWarning(SprayWarningKind.needIngredient));
  }
  for (final id in item.aiIds) {
    final a = ref.ai[id];
    if (a == null) continue;
    if (a.thaiStatus == RefValues.thaiStatusBanned) {
      out.add(SprayWarning(SprayWarningKind.banned, aiId: id));
    } else if (a.thaiStatus == RefValues.thaiStatusUnregistered) {
      out.add(SprayWarning(SprayWarningKind.unregistered, aiId: id));
    }
    final bee = beeWarning(ref, id, day, floweringPeriods);
    if (bee != null) out.add(bee);
  }
  final exp = item.registrationExpiry;
  if (exp != null && asDay(exp).isBefore(day)) {
    out.add(
      SprayWarning(SprayWarningKind.registrationExpired, until: asDay(exp)),
    );
  }
  if (!item.countsForRotation || item.needIngredient) return out;

  // 2.3 bottleCheck
  for (final g in ref.groupsOf(item.aiIds, MoaSystem.irac)) {
    final st = insectStatusByGroup[g];
    if (st == null) continue;
    if (st.resting) {
      out.add(
        SprayWarning(
          SprayWarningKind.groupResting,
          group: g,
          until: st.rest!.until,
          freeOn: st.rest!.freeOn,
        ),
      );
      continue;
    }
    final once = item.aiIds.any(
      (a) =>
          ref.ai[a]?.oncePerGeneration == true &&
          ref.ai[a]?.moaSystem == MoaSystem.irac &&
          ref.ai[a]?.moaGroupCode == g,
    );
    final lim = once ? 1 : st.limit;
    if (st.used >= lim) {
      out.add(SprayWarning(SprayWarningKind.oncePerGenerationUsed, group: g));
    }
  }

  // 2.3 per-365-day cap per active ingredient
  for (final id in item.aiIds) {
    final ys = aiYearStatus(ref, id, day, uses);
    if (ys.resting) {
      out.add(
        SprayWarning(
          SprayWarningKind.aiYearCap,
          aiId: id,
          until: addDays(ys.freeOn!, -1),
          freeOn: ys.freeOn,
        ),
      );
    }
  }

  // 2.4 disease side
  final fracAis = item.aiIds.where((a) => !ref.supplementaryAiIds.contains(a));
  for (final g in ref.groupsOf(fracAis, MoaSystem.frac)) {
    final ds = diseaseStatusByGroup[g];
    if (ds == null) continue;
    if (ds.state == DiseaseGroupState.needOtherGroupFirst) {
      out.add(SprayWarning(SprayWarningKind.diseaseNeedOtherGroup, group: g));
    } else if (ds.state == DiseaseGroupState.restingYear) {
      out.add(
        SprayWarning(
          SprayWarningKind.diseaseYearCap,
          group: g,
          until: addDays(ds.freeOn!, -1),
          freeOn: ds.freeOn,
        ),
      );
    }
  }
  final messages = {
    for (final r in ref.diseaseRules)
      if (r.appMessageTh case final m? when m.isNotEmpty)
        if (r.aiIds.any(item.aiIds.contains)) m,
  };
  for (final m in messages) {
    out.add(SprayWarning(SprayWarningKind.diseaseMessage, message: m));
  }
  return out;
}
