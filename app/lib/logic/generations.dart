/// Generation length, generation chains and the insect/mite group rule
/// "max 3 uses of one group per generation, then rest the whole next
/// generation" (design doc 2.1, 2.2, 2.3).
library;

import 'dates.dart';
import 'inputs.dart';
import 'logic_ref.dart';

// ---------------------------------------------------------------------------
// 2.1 generation length
// ---------------------------------------------------------------------------

class WindowInfo {
  const WindowInfo(this.days, this.isEstimate, this.sourcePestId);

  /// W: length of one generation in days.
  final int days;

  /// true → the screen must show "ค่าประมาณ" next to the number.
  final bool isEstimate;

  /// The pest whose value was used (stage offsets come from this pest).
  final String sourcePestId;
}

/// Design 2.1 `windowFor`. Returns null for diseases (no generations).
WindowInfo? windowFor(LogicRef ref, PestTarget t) {
  var visualGroup = t.visualGroup;
  var type = t.type;
  if (t.pestId != null) {
    final w = ref.windowByPest[t.pestId];
    if (w != null) return WindowInfo(w.windowDays, w.isEstimate, w.pestId);
    final p = ref.pestById[t.pestId];
    visualGroup ??= p?.visualGroup;
    type ??= p?.type;
  }
  if (visualGroup != null) {
    final g = ref.visualGroupByName[visualGroup];
    if (g != null && g.windowDays != null && g.windowPestId != null) {
      return WindowInfo(g.windowDays!, g.isEstimate, g.windowPestId!);
    }
    type ??= g?.type;
  }
  if (type == PestType.insect || type == PestType.mite) {
    PestWindow? best;
    for (final p in ref.pests) {
      if (p.type != type) continue;
      final w = ref.windowByPest[p.id];
      if (w != null && (best == null || w.windowDays < best.windowDays)) {
        best = w;
      }
    }
    if (best != null) {
      return WindowInfo(best.windowDays, best.isEstimate, best.pestId);
    }
  }
  return null;
}

// ---------------------------------------------------------------------------
// 2.2 where does this generation end
// ---------------------------------------------------------------------------

/// Stage value for "ไม่ทราบระยะ".
const String kStageUnsure = 'unsure';

/// Design 2.1 `stageOffset`: null = count a full generation from the day
/// seen (blank in the file, unknown stage). Never 0 by default.
int? stageOffset(LogicRef ref, String srcPestId, String? stage) {
  if (stage == null || stage == kStageUnsure) return null;
  for (final s in ref.stagesOf(srcPestId)) {
    if (s.stage == stage) return s.daysFromGenStart;
  }
  return null;
}

class ObservationWindow {
  const ObservationWindow({
    required this.window,
    required this.stageOffsetDays,
    required this.genStartOn,
    required this.nextGenOn,
  });

  final WindowInfo window;

  /// null = counted a full generation from the day seen (show the
  /// "ไม่มีข้อมูลระยะนี้ ..." line).
  final int? stageOffsetDays;
  final DateTime genStartOn;

  /// "วันจบรุ่น" in the owner's formula = first day of the next generation.
  final DateTime nextGenOn;

  /// Last day of this generation, the date shown on screen and used for
  /// the follow-up reminder.
  DateTime get windowEndOn => addDays(nextGenOn, -1);
}

/// Design 2.2 `saveObservation` / `previewObservation` (calculation only).
/// Returns null for diseases.
ObservationWindow? observationWindow(
  LogicRef ref,
  PestTarget target,
  DateTime seenOn,
  String? stage,
) {
  final w = windowFor(ref, target);
  if (w == null) return null;
  final seen = asDay(seenOn);
  final d = stageOffset(ref, w.sourcePestId, stage);
  if (d == null) {
    return ObservationWindow(
      window: w,
      stageOffsetDays: null,
      genStartOn: seen,
      nextGenOn: addDays(seen, w.days),
    );
  }
  return ObservationWindow(
    window: w,
    stageOffsetDays: d,
    genStartOn: addDays(seen, -d),
    nextGenOn: addDays(seen, w.days - d),
  );
}

// ---------------------------------------------------------------------------
// 2.3 generation chains
// ---------------------------------------------------------------------------

class Generation {
  Generation(
    this.start,
    this.end, {
    required int windowDays,
    this.assumed = false,
  }) : nominalEnd = addDays(start, windowDays - 1);

  final DateTime start;

  /// Last day. Earlier than [nominalEnd] when a later observation cut it.
  DateTime end;

  /// start + W − 1. Rest periods are measured from here so a new
  /// observation never shortens a rest (owner decision 11 Dec item 3).
  final DateTime nominalEnd;

  /// true = no chain yet, plan assumes a generation starting today
  /// (screen: "เริ่มนับรุ่นจากวันนี้").
  final bool assumed;

  bool contains(DateTime d) => !d.isBefore(start) && !d.isAfter(end);

  @override
  String toString() =>
      'Gen(${start.toIso8601String().substring(0, 10)}..'
      '${end.toIso8601String().substring(0, 10)})';
}

/// A spray reduced to what the rules need.
class GroupUse {
  GroupUse({
    required this.date,
    required this.iracGroups,
    required this.fracGroups,
    required this.aiIds,
    required this.onceIracGroups,
    this.planned = false,
    this.targetPestIds = const [],
    this.targetVisualGroups = const [],
  });

  final DateTime date;
  final Set<String> iracGroups;
  final Set<String> fracGroups;

  /// Counted active ingredients (for the per-365-day cap).
  final Set<String> aiIds;

  /// IRAC groups in which this spray used an `once_per_generation` AI.
  final Set<String> onceIracGroups;
  final bool planned;
  final List<String> targetPestIds;
  final List<String> targetVisualGroups;
}

/// Converts sprays to [GroupUse], dropping deleted sprays and items that do
/// not count (fertiliser, sticker, need-ingredient). Sorted by date.
/// Supplementary biologicals (Q17) are removed from the FRAC side.
List<GroupUse> toGroupUses(LogicRef ref, Iterable<SprayFact> sprays) {
  final out = <GroupUse>[];
  for (final s in sprays) {
    if (s.deleted) continue;
    final ais = <String>{
      for (final i in s.items)
        if (i.countsForRotation && !i.needIngredient) ...i.aiIds,
    };
    if (ais.isEmpty) continue;
    final once = <String>{
      for (final id in ais)
        if (ref.ai[id] case final a?
            when a.oncePerGeneration && a.moaSystem == MoaSystem.irac)
          ?a.moaGroupCode,
    };
    out.add(
      GroupUse(
        date: s.sprayedOn,
        iracGroups: ref.groupsOf(ais, MoaSystem.irac),
        fracGroups: ref.groupsOf(
          ais.where((a) => !ref.supplementaryAiIds.contains(a)),
          MoaSystem.frac,
        ),
        aiIds: ais,
        onceIracGroups: once,
        targetPestIds: s.targetPestIds,
        targetVisualGroups: s.targetVisualGroups,
      ),
    );
  }
  out.sort((a, b) => a.date.compareTo(b.date));
  return out;
}

/// Design 2.3 `generations`. [uses] from [toGroupUses]; only uses with an
/// IRAC group start or extend a chain.
List<Generation> generations(
  int w,
  Iterable<ObservationFact> observations,
  Iterable<GroupUse> uses,
  DateTime today,
) {
  final events = <({DateTime d, bool obs})>[
    for (final u in uses)
      if (u.iracGroups.isNotEmpty) (d: u.date, obs: false),
    for (final o in observations)
      if (!o.deleted) (d: o.genStartOn, obs: true),
  ]..sort((a, b) => a.d.compareTo(b.d));

  final gens = <Generation>[];
  Generation make(DateTime s) =>
      Generation(s, addDays(s, w - 1), windowDays: w);

  for (final e in events) {
    if (gens.isEmpty || e.d.isAfter(addDays(gens.last.end, w))) {
      gens.add(make(e.d));
      continue;
    }
    while (e.d.isAfter(gens.last.end)) {
      gens.add(make(addDays(gens.last.end, 1)));
    }
    if (e.obs && e.d.isAfter(gens.last.start)) {
      gens.last.end = addDays(e.d, -1);
      gens.add(make(e.d));
    }
  }
  final t = asDay(today);
  while (gens.isNotEmpty &&
      t.isAfter(gens.last.end) &&
      !t.isAfter(addDays(gens.last.end, w))) {
    gens.add(make(addDays(gens.last.end, 1)));
  }
  return gens;
}

Generation? generationOn(List<Generation> gens, DateTime day) {
  final d = asDay(day);
  for (final g in gens) {
    if (g.contains(d)) return g;
  }
  return null;
}

/// Uses of IRAC group [g] inside [gen], in date order.
List<GroupUse> usesInGeneration(
  String g,
  Generation gen,
  Iterable<GroupUse> uses,
) => [
  for (final u in uses)
    if (u.iracGroups.contains(g) && gen.contains(u.date)) u,
];

/// Design 2.3 `limitFor`: 1 if any use of [g] had an once-per-generation AI.
int limitFor(String g, Iterable<GroupUse> usesOfG) =>
    usesOfG.any((u) => u.onceIracGroups.contains(g))
    ? 1
    : kMaxUsesPerGeneration;

class RestInterval {
  const RestInterval({
    required this.group,
    required this.from,
    required this.until,
    required this.fullGeneration,
  });

  final String group;

  /// Day after the spray that reached the cap.
  final DateTime from;

  /// Last rest day = nominal end of [fullGeneration] + W.
  final DateTime until;

  /// The generation in which the cap was reached.
  final Generation fullGeneration;

  DateTime get freeOn => addDays(until, 1);

  bool contains(DateTime d) => !d.isBefore(from) && !d.isAfter(until);

  bool overlaps(DateTime a, DateTime b) =>
      !b.isBefore(from) && !a.isAfter(until);
}

/// Design 2.8 `restIntervals`: every rest period of [g], actual sprays only.
List<RestInterval> restIntervals(
  String g,
  int w,
  List<Generation> gens,
  List<GroupUse> uses,
) {
  final out = <RestInterval>[];
  for (final gen in gens) {
    final u = usesInGeneration(g, gen, uses);
    final lim = limitFor(g, u);
    if (u.length >= lim) {
      out.add(
        RestInterval(
          group: g,
          from: addDays(u[lim - 1].date, 1),
          until: addDays(gen.nominalEnd, w),
          fullGeneration: gen,
        ),
      );
    }
  }
  return out;
}

class InsectGroupStatus {
  const InsectGroupStatus({
    required this.group,
    required this.windowDays,
    required this.resting,
    required this.used,
    required this.limit,
    this.currentGeneration,
    this.rest,
  });

  final String group;
  final int windowDays;

  /// "งดใช้". Details in [rest].
  final bool resting;

  /// Uses of the group in the current generation (0 if none).
  final int used;

  /// 3, or 1 when a use this generation had an once-per-generation AI.
  final int limit;

  /// null when there is no chain covering today.
  final Generation? currentGeneration;

  /// The rest that covers today (latest one), when [resting].
  final RestInterval? rest;

  /// Rest generation shown as "(ตลอดรุ่นถัดไป a–b)".
  DayRange? get restGeneration => rest == null
      ? null
      : DayRange(addDays(rest!.fullGeneration.end, 1), rest!.until);

  /// true → "ใช้ครบ ... ในรุ่นปัจจุบันแล้ว", false → "...ในรุ่นก่อนหน้าแล้ว".
  bool get capReachedInCurrentGeneration =>
      rest != null && identical(rest!.fullGeneration, currentGeneration);
}

/// Design 2.3 `insectGroupStatus` for one IRAC group and one target.
InsectGroupStatus insectGroupStatus(
  LogicRef ref,
  String group,
  int w,
  Iterable<ObservationFact> observations,
  Iterable<SprayFact> sprays,
  DateTime today,
) {
  final uses = toGroupUses(ref, sprays);
  return insectGroupStatusFromUses(
    group,
    w,
    generations(w, observations, uses, today),
    uses,
    today,
  );
}

InsectGroupStatus insectGroupStatusFromUses(
  String group,
  int w,
  List<Generation> gens,
  List<GroupUse> uses,
  DateTime today,
) {
  final t = asDay(today);
  RestInterval? latest;
  for (final r in restIntervals(group, w, gens, uses)) {
    if (latest == null || r.until.isAfter(latest.until)) latest = r;
  }
  final cur = generationOn(gens, t);
  final curUses = cur == null
      ? const <GroupUse>[]
      : usesInGeneration(group, cur, uses);
  final resting = latest != null && !t.isAfter(latest.until);
  return InsectGroupStatus(
    group: group,
    windowDays: w,
    resting: resting,
    used: curUses.length,
    limit: limitFor(group, curUses),
    currentGeneration: cur,
    rest: resting ? latest : null,
  );
}

/// Several targets at once (design 2.3): usable only if usable for all;
/// when resting for any, the latest free day wins. Returns the deciding one.
InsectGroupStatus combineStatuses(List<InsectGroupStatus> all) {
  if (all.isEmpty) throw ArgumentError('no statuses');
  InsectGroupStatus? worst;
  for (final s in all) {
    if (!s.resting) continue;
    if (worst == null || s.rest!.until.isAfter(worst.rest!.until)) worst = s;
  }
  if (worst != null) return worst;
  // All usable: the one with the least room left.
  return all.reduce((a, b) => (b.limit - b.used) < (a.limit - a.used) ? b : a);
}

// ---------------------------------------------------------------------------
// 2.3 per-active-ingredient cap over the last 365 days (Q27)
// ---------------------------------------------------------------------------

class AiYearStatus {
  const AiYearStatus({
    required this.aiId,
    required this.cap,
    required this.used,
    this.freeOn,
  });

  final String aiId;

  /// null = no cap in the file: the app does not enforce anything.
  final int? cap;
  final int used;

  /// Set when the cap is reached: first day it may be used again.
  /// Screen shows "งดใช้ถึง freeOn − 1".
  final DateTime? freeOn;

  bool get resting => freeOn != null;
}

/// Design 2.3 `aiYearStatus`. Counts sprays in (today − 365, today].
AiYearStatus aiYearStatus(
  LogicRef ref,
  String aiId,
  DateTime today,
  Iterable<GroupUse> uses,
) {
  final cap = ref.ai[aiId]?.maxPerYear;
  final t = asDay(today);
  final from = addDays(t, -kYearWindowDays);
  final dates = [
    for (final u in uses)
      if (u.aiIds.contains(aiId) && u.date.isAfter(from) && !u.date.isAfter(t))
        u.date,
  ]..sort();
  if (cap == null) {
    return AiYearStatus(aiId: aiId, cap: null, used: dates.length);
  }
  if (dates.length >= cap) {
    return AiYearStatus(
      aiId: aiId,
      cap: cap,
      used: dates.length,
      freeOn: addDays(dates[dates.length - cap], kYearWindowDays),
    );
  }
  return AiYearStatus(aiId: aiId, cap: cap, used: dates.length);
}
