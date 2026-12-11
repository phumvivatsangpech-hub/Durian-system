/// Typed view of the reference tables the rule logic needs.
///
/// Every agricultural number (generation length, stage offsets, intervals,
/// caps, bee toxicity) comes from here, never from code. Built from
/// [ReferenceData] in the app, or from hand-made rows in unit tests.
library;

import '../reference/reference_data.dart';
import 'inputs.dart';

/// Owner decision 9 Dec 2569 item 1 (DOA 2566 rule quoted in the note of
/// chili_thrips in pest_life_cycle.csv): one IRAC group at most 3 sprays per
/// generation. It is a rule, not a per-pest value, and reference.json has no
/// field for it yet (see report: proposal to move it into the data).
const int kMaxUsesPerGeneration = 3;

/// Owner decision Q23: root/foot rot is handled as a calendar task, not in
/// the spray plan. reference.json has no flag for this yet.
const Set<String> kCalendarOnlyDiseaseIds = {'phytophthora_root_foot_rot'};

/// Rolling "per year" window, owner decision 9 Dec 2569 item 5.
const int kYearWindowDays = 365;

class PestInfo {
  const PestInfo({
    required this.id,
    required this.type,
    required this.nameTh,
    this.visualGroup,
  });

  factory PestInfo.fromJson(Map<String, dynamic> j) => PestInfo(
    id: j['id'] as String,
    type: j['type'] as String,
    nameTh: (j['name_th'] as String?) ?? j['id'] as String,
    visualGroup: j['visual_group'] as String?,
  );

  final String id;
  final String type;
  final String nameTh;
  final String? visualGroup;
}

class PestWindow {
  const PestWindow({
    required this.pestId,
    required this.windowDays,
    required this.isEstimate,
  });

  factory PestWindow.fromJson(Map<String, dynamic> j) => PestWindow(
    pestId: j['pest_id'] as String,
    windowDays: (j['window_days'] as num).toInt(),
    isEstimate: (j['is_estimate'] as bool?) ?? false,
  );

  final String pestId;
  final int windowDays;
  final bool isEstimate;
}

class VisualGroupInfo {
  const VisualGroupInfo({
    required this.name,
    required this.type,
    required this.windowDays,
    required this.windowPestId,
    required this.isEstimate,
    required this.pestIds,
  });

  factory VisualGroupInfo.fromJson(Map<String, dynamic> j) => VisualGroupInfo(
    name: j['name'] as String,
    type: j['type'] as String,
    windowDays: (j['window_days'] as num?)?.toInt(),
    windowPestId: j['window_pest_id'] as String?,
    isEstimate: (j['is_estimate'] as bool?) ?? false,
    pestIds: List<String>.from((j['pest_ids'] as List?) ?? const []),
  );

  final String name;
  final String type;
  final int? windowDays;
  final String? windowPestId;
  final bool isEstimate;
  final List<String> pestIds;
}

class RotationStep {
  const RotationStep({
    required this.targetType,
    required this.targetId,
    required this.step,
    required this.role,
    required this.moaGroupCode,
    required this.aiOptions,
    this.basisPestIds = const [],
    this.inferredForGroup = false,
    this.verificationStatus,
  });

  factory RotationStep.fromJson(Map<String, dynamic> j) => RotationStep(
    targetType: j['target_type'] as String,
    targetId: j['target_id'] as String,
    step: (j['step'] as num?)?.toInt(),
    role: j['role'] as String,
    moaGroupCode: j['moa_group_code'] as String,
    aiOptions: [
      for (final o in (j['ai_options'] as List? ?? const []))
        List<String>.from(o as List),
    ],
    basisPestIds: List<String>.from((j['basis_pest_ids'] as List?) ?? const []),
    inferredForGroup: (j['inferred_for_group'] as bool?) ?? false,
    verificationStatus: j['verification_status'] as String?,
  );

  static const roleRotation = 'rotation';
  static const roleSupplementary = 'supplementary';

  final String targetType;
  final String targetId;
  final int? step;
  final String role;
  final String moaGroupCode;

  /// `;` = pick one option, `+` inside an option = mixture (all needed).
  final List<List<String>> aiOptions;
  final List<String> basisPestIds;
  final bool inferredForGroup;
  final String? verificationStatus;
}

class SprayIntervalRow {
  const SprayIntervalRow({
    required this.targetType,
    required this.targetId,
    required this.intervalBasis,
    this.intervalDaysMin,
    this.intervalDaysMax,
    this.intervalDaysLifecycle,
    this.appliesTo = const [],
    this.basisPestIds = const [],
    this.inferredForGroup = false,
    this.hintTextTh,
    this.timingNoteTh,
    this.spraysPerOutbreakTypical,
  });

  /// `v2_*` columns are not read on purpose (design doc 1.2).
  factory SprayIntervalRow.fromJson(Map<String, dynamic> j) => SprayIntervalRow(
    targetType: j['target_type'] as String,
    targetId: j['target_id'] as String,
    intervalBasis: j['interval_basis'] as String,
    intervalDaysMin: (j['interval_days_min'] as num?)?.toInt(),
    intervalDaysMax: (j['interval_days_max'] as num?)?.toInt(),
    intervalDaysLifecycle: (j['interval_days_lifecycle'] as num?)?.toInt(),
    appliesTo: List<String>.from(
      (j['applies_to_active_ingredient_ids'] as List?) ?? const [],
    ),
    basisPestIds: List<String>.from((j['basis_pest_ids'] as List?) ?? const []),
    inferredForGroup: (j['inferred_for_group'] as bool?) ?? false,
    hintTextTh: j['hint_interval_text_th'] as String?,
    timingNoteTh: j['timing_note_th'] as String?,
    spraysPerOutbreakTypical: j['sprays_per_outbreak_typical'] as String?,
  );

  static const basisSource = 'source';
  static const basisUserSetting = 'user_setting';

  final String targetType;
  final String targetId;
  final String intervalBasis;
  final int? intervalDaysMin;

  /// Display only (S9), never used for calculation.
  final int? intervalDaysMax;

  /// Display only (S9); also tells when the source interval is shorter than
  /// the life cycle. Never used as an interval.
  final int? intervalDaysLifecycle;

  /// Empty = applies to every active ingredient.
  final List<String> appliesTo;
  final List<String> basisPestIds;
  final bool inferredForGroup;

  /// Shown under the user-setting field only; never an interval (Q42).
  final String? hintTextTh;
  final String? timingNoteTh;

  /// "per outbreak" text from documents, display only (Q24).
  final String? spraysPerOutbreakTypical;
}

class DiseaseRule {
  const DiseaseRule({
    required this.diseaseId,
    required this.fracGroup,
    required this.aiIds,
    required this.riskMonths,
    this.maxConsecutive,
    this.maxPerYearLow,
    this.appMessageTh,
  });

  factory DiseaseRule.fromJson(Map<String, dynamic> j) => DiseaseRule(
    diseaseId: j['disease_id'] as String,
    fracGroup: j['frac_group'] as String?,
    aiIds: List<String>.from((j['ai_ids'] as List?) ?? const []),
    riskMonths: (j['risk_months'] as num?)?.toInt() ?? 0,
    maxConsecutive: (j['max_consecutive'] as num?)?.toInt(),
    maxPerYearLow: (j['max_per_year_low'] as num?)?.toInt(),
    appMessageTh: j['app_message_th'] as String?,
  );

  final String diseaseId;
  final String? fracGroup;
  final List<String> aiIds;

  /// 12-bit mask, bit (month − 1). 0 = not in the monthly calendar.
  final int riskMonths;
  final int? maxConsecutive;
  final int? maxPerYearLow;
  final String? appMessageTh;
}

/// MoA systems as written in active_ingredients.csv `moa_system`.
abstract final class MoaSystem {
  static const irac = 'IRAC';
  static const frac = 'FRAC';
}

class LogicRef {
  LogicRef({
    required List<ActiveIngredient> activeIngredients,
    required List<PestInfo> pests,
    required List<PestWindow> pestWindows,
    required this.stageOffsets,
    required List<VisualGroupInfo> visualGroups,
    required this.rotationSteps,
    required this.sprayIntervals,
    required this.diseaseRules,
  }) : ai = {for (final a in activeIngredients) a.id: a},
       pests = List.unmodifiable(pests),
       pestById = {for (final p in pests) p.id: p},
       windowByPest = {for (final w in pestWindows) w.pestId: w},
       visualGroupByName = {for (final g in visualGroups) g.name: g};

  factory LogicRef.fromReference(ReferenceData r) {
    List<T> rows<T>(String t, T Function(Map<String, dynamic>) f) =>
        r.table(t).map(f).toList(growable: false);
    return LogicRef(
      activeIngredients: r.activeIngredients,
      pests: rows('pest', PestInfo.fromJson),
      pestWindows: rows('pest_window', PestWindow.fromJson),
      stageOffsets: r.pestStageOffsets,
      visualGroups: rows('visual_group', VisualGroupInfo.fromJson),
      rotationSteps: rows('rotation_sequence', RotationStep.fromJson),
      sprayIntervals: rows('spray_interval', SprayIntervalRow.fromJson),
      diseaseRules: rows('disease_rule', DiseaseRule.fromJson),
    );
  }

  final Map<String, ActiveIngredient> ai;
  final List<PestInfo> pests;
  final Map<String, PestInfo> pestById;
  final Map<String, PestWindow> windowByPest;
  final Map<String, VisualGroupInfo> visualGroupByName;
  final List<PestStageOffset> stageOffsets;
  final List<RotationStep> rotationSteps;
  final List<SprayIntervalRow> sprayIntervals;
  final List<DiseaseRule> diseaseRules;

  /// Stage rows of one pest in file order (egg → larva → pupa → adult).
  List<PestStageOffset> stagesOf(String pestId) =>
      stageOffsets.where((s) => s.pestId == pestId).toList(growable: false);

  /// Active ingredients listed as `role = supplementary` (biologicals, Q17).
  /// They neither count nor break a "consecutive" run on the disease side.
  late final Set<String> supplementaryAiIds = {
    for (final s in rotationSteps)
      if (s.role == RotationStep.roleSupplementary)
        for (final o in s.aiOptions) ...o,
  };

  /// Main MoA group codes of [aiIds] in [system]. Unknown ids are ignored.
  Set<String> groupsOf(Iterable<String> aiIds, String system) => {
    for (final id in aiIds)
      if (ai[id] case final a? when a.moaSystem == system) ?a.moaGroupCode,
  };

  /// (target_type, target_id) key used by rotation_sequences.csv and
  /// spray_intervals.csv. null when the target cannot be resolved to one
  /// (e.g. type-only target with several visual groups).
  ({String type, String id})? keyOf(PestTarget t) {
    final pest = t.pestId == null ? null : pestById[t.pestId];
    final type = t.type ?? pest?.type;
    if (type == PestType.disease) {
      final id = t.pestId;
      return id == null ? null : (type: 'disease', id: id);
    }
    final vg = t.visualGroup ?? pest?.visualGroup ?? _onlyGroupOfType(type);
    return vg == null ? null : (type: 'pest_group', id: vg);
  }

  /// Design 2.8: user knows only the type ("ไร") → use the single visual group
  /// of that type if there is exactly one, otherwise the user must pick.
  String? _onlyGroupOfType(String? type) {
    if (type == null) return null;
    final names = {
      for (final p in pests)
        if (p.type == type && p.visualGroup != null) p.visualGroup!,
    };
    return names.length == 1 ? names.first : null;
  }
}
