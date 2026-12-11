/// Group rotation plan ahead (design doc 2.8) with spray dates (2.9).
///
/// The app never picks or orders groups itself: it walks `step` order from
/// rotation_sequences.csv and skips groups that are resting. Every interval
/// and cap is read from the reference data.
library;

import 'dates.dart';
import 'disease.dart';
import 'generations.dart';
import 'inputs.dart';
import 'intervals.dart';
import 'logic_ref.dart';

/// Round 1 ships a 2-generation plan (design doc 5, option ค). Round 2 sets
/// 3. Generation count includes the current generation (design 2.8 code).
const int kHorizonGenerations = 2;

/// Design 2.9 `planDates` for diseases: "every i days, 3 times".
const int kDiseasePlanSprays = 3;

// ---------------------------------------------------------------------------
// sequence lookup
// ---------------------------------------------------------------------------

enum SequenceKind {
  /// Rotation steps found.
  steps,

  /// Root/foot rot: calendar task, no plan rows (design 2.10).
  calendarOnly,

  /// No rotation rows for this target: show non-chemical control (Q16).
  noChemicalAdvice,

  /// Type-only target with several visual groups: user must pick a group.
  needGroupChoice,
}

class RotationSequence {
  const RotationSequence(
    this.kind, {
    this.steps = const [],
    this.supplementary = const [],
    this.near = false,
  });

  final SequenceKind kind;

  /// `role = rotation` rows sorted by step.
  final List<RotationStep> steps;

  /// `role = supplementary` rows: "ใช้เสริมได้ต่อเนื่อง".
  final List<RotationStep> supplementary;

  /// "อ้างอิงจากชนิดใกล้เคียง".
  final bool near;

  /// Unique group codes in step order.
  List<String> get groups => [
    for (final s in steps)
      if (!steps
          .take(steps.indexOf(s))
          .any((p) => p.moaGroupCode == s.moaGroupCode))
        s.moaGroupCode,
  ];

  /// Only one group in the sequence: orange warning on the card.
  bool get singleGroup => groups.length == 1;
}

/// Design 2.8 `rotationSequenceFor`.
RotationSequence rotationSequenceFor(LogicRef ref, PestTarget target) {
  final pest = target.pestId == null ? null : ref.pestById[target.pestId];
  final type = target.type ?? pest?.type;
  if (type == PestType.disease &&
      kCalendarOnlyDiseaseIds.contains(target.pestId)) {
    return const RotationSequence(SequenceKind.calendarOnly);
  }
  final key = ref.keyOf(target);
  if (key == null) return const RotationSequence(SequenceKind.needGroupChoice);
  final rows = [
    for (final r in ref.rotationSteps)
      if (r.targetType == key.type && r.targetId == key.id) r,
  ];
  final seq = [
    for (final r in rows)
      if (r.role == RotationStep.roleRotation) r,
  ]..sort((a, b) => (a.step ?? 0).compareTo(b.step ?? 0));
  final supp = [
    for (final r in rows)
      if (r.role == RotationStep.roleSupplementary) r,
  ];
  if (seq.isEmpty) {
    return RotationSequence(SequenceKind.noChemicalAdvice, supplementary: supp);
  }
  final near =
      seq.any((r) => r.inferredForGroup) ||
      (target.pestId != null &&
          !seq.first.basisPestIds.contains(target.pestId));
  return RotationSequence(
    SequenceKind.steps,
    steps: seq,
    supplementary: supp,
    near: near,
  );
}

// ---------------------------------------------------------------------------
// results
// ---------------------------------------------------------------------------

class PlannedSpray {
  const PlannedSpray({
    required this.date,
    required this.group,
    required this.step,
    required this.forcedSwitch,
  });

  final DateTime date;

  /// null = "ไม่มีกลุ่มสารในลำดับที่ใช้ได้".
  final String? group;
  final RotationStep? step;

  /// Group changed inside the generation because the main group reached
  /// its per-generation count (Q26).
  final bool forcedSwitch;
}

class PlanGeneration {
  const PlanGeneration({
    required this.index,
    required this.generation,
    required this.group,
    required this.step,
    required this.banned,
    required this.usedActual,
    required this.sprays,
  });

  /// 0 = current generation.
  final int index;
  final Generation generation;

  /// Recommended main group. null = no group usable this generation.
  final String? group;
  final RotationStep? step;

  /// Groups resting for this generation (actual rest or plan assumption).
  final Set<String> banned;

  /// Actual uses per group in this generation (index 0 only).
  final Map<String, int> usedActual;

  /// Planned spray days with their group (empty when no interval).
  final List<PlannedSpray> sprays;
}

class InsectPlan {
  const InsectPlan({
    required this.window,
    required this.interval,
    required this.sequence,
    required this.past,
    required this.pastUses,
    required this.generations,
    required this.rest,
  });

  final WindowInfo window;

  /// basis none → card shows "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก", no dates.
  final IntervalInfo interval;
  final RotationSequence sequence;

  /// Earlier generations of the chain (solid bars, not planned).
  final List<Generation> past;

  /// Actual uses per group for each [past] generation (same order).
  final List<Map<String, int>> pastUses;
  final List<PlanGeneration> generations;

  /// Actual rest periods per group of the sequence (striped bars).
  final Map<String, List<RestInterval>> rest;

  List<PlannedSpray> get sprays => [for (final g in generations) ...g.sprays];
}

class DiseasePlanItem {
  const DiseasePlanItem({
    required this.order,
    required this.date,
    required this.group,
    required this.step,
  });

  /// 1-based.
  final int order;

  /// null when the disease has no interval (dots placed evenly, no date).
  final DateTime? date;
  final String? group;
  final RotationStep? step;
}

class DiseasePlan {
  const DiseasePlan({
    required this.interval,
    required this.sequence,
    required this.past,
    required this.items,
  });

  final IntervalInfo interval;
  final RotationSequence sequence;

  /// Actual fungicide sprays (solid dots).
  final List<GroupUse> past;
  final List<DiseasePlanItem> items;
}

class RotationPlanResult {
  const RotationPlanResult(this.sequence, {this.insect, this.disease});

  final RotationSequence sequence;
  final InsectPlan? insect;
  final DiseasePlan? disease;
}

// ---------------------------------------------------------------------------
// entry point
// ---------------------------------------------------------------------------

/// Design 2.8 `rotationPlan` + 2.9 `planDates` for one target.
///
/// [observations]: the target's observations (already matched by caller).
/// [userIntervalDays]: `pest_settings` value for this target, or null.
RotationPlanResult rotationPlan(
  LogicRef ref,
  PestTarget target, {
  required Iterable<SprayFact> sprays,
  required DateTime today,
  Iterable<ObservationFact> observations = const [],
  int horizonGenerations = kHorizonGenerations,
  int diseaseSprays = kDiseasePlanSprays,
  int? userIntervalDays,
}) {
  final seq = rotationSequenceFor(ref, target);
  if (seq.kind != SequenceKind.steps) return RotationPlanResult(seq);
  final uses = toGroupUses(ref, sprays);
  final t = asDay(today);
  final type = target.type ?? ref.pestById[target.pestId]?.type;
  if (type == PestType.disease) {
    return RotationPlanResult(
      seq,
      disease: _diseasePlan(
        ref,
        target,
        seq,
        uses,
        sprays,
        t,
        diseaseSprays,
        userIntervalDays,
      ),
    );
  }
  final w = windowFor(ref, target);
  if (w == null) return RotationPlanResult(seq);
  return RotationPlanResult(
    seq,
    insect: _insectPlan(
      ref,
      target,
      seq,
      w,
      uses,
      sprays,
      observations,
      t,
      horizonGenerations,
      userIntervalDays,
    ),
  );
}

// ---------------------------------------------------------------------------
// insects and mites
// ---------------------------------------------------------------------------

InsectPlan _insectPlan(
  LogicRef ref,
  PestTarget target,
  RotationSequence seq,
  WindowInfo win,
  List<GroupUse> uses,
  Iterable<SprayFact> sprays,
  Iterable<ObservationFact> observations,
  DateTime today,
  int horizon,
  int? userDays,
) {
  final w = win.days;
  final steps = seq.steps;
  final groups = seq.groups;
  final gens = generations(w, observations, uses, today);
  final cur =
      generationOn(gens, today) ??
      Generation(today, addDays(today, w - 1), windowDays: w, assumed: true);
  final planGens = <Generation>[cur];
  while (planGens.length < horizon) {
    final s = addDays(planGens.last.end, 1);
    planGens.add(Generation(s, addDays(s, w - 1), windowDays: w));
  }
  final past = [
    for (final g in gens)
      if (g.end.isBefore(cur.start)) g,
  ];
  Map<String, int> countIn(Generation g) => {
    for (final G in groups)
      if (usesInGeneration(G, g, uses).length case final n when n > 0) G: n,
  };
  final rest = {for (final G in groups) G: restIntervals(G, w, gens, uses)};

  int idxOf(String? g) =>
      g == null ? -1 : steps.indexWhere((s) => s.moaGroupCode == g);
  RotationStep stepOf(String g) => steps[idxOf(g)];

  // Planned uses (simulation). Counted together with actual uses.
  final planned = <GroupUse>[];
  List<GroupUse> usesOf(String g, Generation gen) => [
    ...usesInGeneration(g, gen, uses),
    ...usesInGeneration(g, gen, planned),
  ];
  GroupUse plannedUse(DateTime d, RotationStep st) {
    final once = st.aiOptions.any(
      (o) => o.any((a) => ref.ai[a]?.oncePerGeneration ?? false),
    );
    return GroupUse(
      date: d,
      iracGroups: {st.moaGroupCode},
      fracGroups: const {},
      aiIds: st.aiOptions.length == 1 ? st.aiOptions.first.toSet() : const {},
      onceIracGroups: once ? {st.moaGroupCode} : const {},
      planned: true,
    );
  }

  bool yearBlocked(RotationStep st, DateTime d) {
    if (st.aiOptions.isEmpty) return false;
    final all = [...uses, ...planned];
    return st.aiOptions.every(
      (o) => o.any((a) => aiYearStatus(ref, a, d, all).resting),
    );
  }

  // Previous index: most-used group of the generation just before cur
  // (same chain only; an older chain ended by silence does not count).
  int? prevIdx;
  if (past.isNotEmpty && addDays(past.last.end, 1) == cur.start) {
    final counts = countIn(past.last);
    var best = 0;
    for (final G in groups) {
      final n = counts[G] ?? 0;
      if (n > best) {
        best = n;
        prevIdx = idxOf(G);
      }
    }
  }

  RotationStep? firstFree(int startIdx, bool Function(RotationStep) ok) {
    for (var k = 0; k < steps.length; k++) {
      final s = steps[(startIdx + k) % steps.length];
      if (ok(s)) return s;
    }
    return null;
  }

  // Interval from the step the current generation would start with.
  Set<String> actualBanned(Generation g) => {
    for (final G in groups)
      if (rest[G]!.any((r) => r.overlaps(g.start, g.end))) G,
  };
  final curUsed = countIn(cur);
  RotationStep? pickCurrent(Set<String> banned) {
    final keep = <String>{
      for (final G in groups)
        if ((curUsed[G] ?? 0) > 0 &&
            !banned.contains(G) &&
            (curUsed[G] ?? 0) < limitFor(G, usesInGeneration(G, cur, uses)))
          G,
    };
    for (final s in steps) {
      if (keep.contains(s.moaGroupCode)) return s;
    }
    return firstFree(
      prevIdx == null ? 0 : (prevIdx + 1) % steps.length,
      (s) => !banned.contains(s.moaGroupCode) && !yearBlocked(s, today),
    );
  }

  final firstStep = pickCurrent(actualBanned(cur)) ?? steps.first;
  final interval = intervalForStep(ref, target, firstStep, userDays: userDays);
  final i = interval.days;

  // Spray days (design 2.9 planDates).
  final dates = <DateTime>[];
  if (i != null) {
    final last = _lastSprayFor(ref, target, sprays, today);
    var d = today;
    if (last != null) {
      final next = addDays(last, i);
      if (next.isAfter(d)) d = next;
    }
    final end = planGens.last.end;
    while (!d.isAfter(end)) {
      dates.add(d);
      d = addDays(d, i);
    }
  }

  final out = <PlanGeneration>[];
  String? carry;
  String? prevGroup;
  for (var k = 0; k < planGens.length; k++) {
    final g = planGens[k];
    final banned = actualBanned(g);
    if (k > 0) {
      if (i == null) {
        // Plan assumption (2.8): the group recommended last generation is
        // used up to the cap, so it rests now.
        if (prevGroup != null) banned.add(prevGroup);
      } else {
        // Q32: rests only if actual + planned uses reached the cap.
        final pg = planGens[k - 1];
        for (final G in groups) {
          final u = usesOf(G, pg);
          if (u.isNotEmpty && u.length >= limitFor(G, u)) banned.add(G);
        }
      }
    }

    RotationStep? choice;
    if (k == 0) {
      choice = pickCurrent(banned);
    } else {
      if (carry != null &&
          !banned.contains(carry) &&
          !yearBlocked(stepOf(carry), g.start)) {
        choice = stepOf(carry);
      }
      choice ??= firstFree(
        prevIdx == null ? 0 : (prevIdx + 1) % steps.length,
        (s) => !banned.contains(s.moaGroupCode) && !yearBlocked(s, g.start),
      );
    }

    bool eligible(RotationStep s, DateTime d) {
      final G = s.moaGroupCode;
      if (banned.contains(G)) return false;
      if (rest[G]!.any((r) => r.contains(d))) return false;
      final u = usesOf(G, g);
      if (u.length >= perGenerationForStep(ref, w, i!, s)) return false;
      if (u.length >= limitFor(G, u)) return false;
      return !yearBlocked(s, d);
    }

    final daySprays = <PlannedSpray>[];
    RotationStep? current = choice;
    RotationStep? lastForced;
    for (final d in dates) {
      if (!g.contains(d)) continue;
      RotationStep? pick;
      if (current != null && eligible(current, d)) {
        pick = current;
      } else {
        final from = current == null ? 0 : idxOf(current.moaGroupCode) + 1;
        pick = firstFree(from, (s) => eligible(s, d));
      }
      if (pick != null) {
        planned.add(plannedUse(d, pick));
        if (pick.moaGroupCode != choice?.moaGroupCode) lastForced = pick;
        current = pick;
      }
      daySprays.add(
        PlannedSpray(
          date: d,
          group: pick?.moaGroupCode,
          step: pick,
          forcedSwitch:
              pick != null && pick.moaGroupCode != choice?.moaGroupCode,
        ),
      );
    }

    out.add(
      PlanGeneration(
        index: k,
        generation: g,
        group: choice?.moaGroupCode,
        step: choice,
        banned: banned,
        usedActual: k == 0 ? curUsed : const {},
        sprays: daySprays,
      ),
    );

    prevGroup = choice?.moaGroupCode;
    if (i != null && daySprays.isEmpty) {
      // Q32: a generation with no plan day does not count as using the
      // group; the next generation starts from the same group.
      carry = choice?.moaGroupCode;
    } else if (lastForced != null) {
      // 2.9: a group switched in mid-generation is the next main group.
      carry = lastForced.moaGroupCode;
    } else {
      carry = null;
    }
    final anchor = carry ?? choice?.moaGroupCode;
    if (anchor != null) prevIdx = idxOf(anchor);
  }

  return InsectPlan(
    window: win,
    interval: interval,
    sequence: seq,
    past: past,
    pastUses: [for (final p in past) countIn(p)],
    generations: out,
    rest: rest,
  );
}

/// Last non-deleted spray (on or before [today]) whose target matches.
DateTime? _lastSprayFor(
  LogicRef ref,
  PestTarget target,
  Iterable<SprayFact> sprays,
  DateTime today, {
  bool Function(SprayFact)? where,
}) {
  final key = ref.keyOf(target);
  bool matches(SprayFact s) {
    if (target.pestId != null && s.targetPestIds.contains(target.pestId)) {
      return true;
    }
    if (key != null && key.type == 'pest_group') {
      if (s.targetVisualGroups.contains(key.id)) return true;
      if (s.targetPestIds.any((p) => ref.pestById[p]?.visualGroup == key.id)) {
        return true;
      }
    }
    return false;
  }

  DateTime? last;
  for (final s in sprays) {
    if (s.deleted || s.sprayedOn.isAfter(today) || !matches(s)) continue;
    if (where != null && !where(s)) continue;
    if (last == null || s.sprayedOn.isAfter(last)) last = s.sprayedOn;
  }
  return last;
}

// ---------------------------------------------------------------------------
// diseases
// ---------------------------------------------------------------------------

DiseasePlan _diseasePlan(
  LogicRef ref,
  PestTarget target,
  RotationSequence seq,
  List<GroupUse> uses,
  Iterable<SprayFact> sprays,
  DateTime today,
  int count,
  int? userDays,
) {
  final disease = target.pestId!;
  final steps = seq.steps;
  final past = [
    for (final u in uses)
      if (u.fracGroups.isNotEmpty && !u.date.isAfter(today)) u,
  ];

  int? prevIdx;
  if (past.isNotEmpty) {
    final latest = past.last.fracGroups;
    final i = steps.indexWhere((s) => latest.contains(s.moaGroupCode));
    if (i >= 0) prevIdx = i;
  }

  final sim = <GroupUse>[...uses];
  RotationStep? choose(DateTime day) {
    final start = prevIdx == null ? 0 : (prevIdx + 1) % steps.length;
    for (var k = 0; k < steps.length; k++) {
      final s = steps[(start + k) % steps.length];
      if (diseaseGroupStatus(ref, s.moaGroupCode, [disease], day, sim).usable) {
        return s;
      }
    }
    return null;
  }

  final firstStep = choose(today) ?? steps.first;
  final interval = intervalForStep(ref, target, firstStep, userDays: userDays);
  final i = interval.days;
  DateTime? first;
  if (i != null) {
    final last = _lastSprayFor(
      ref,
      target,
      sprays,
      today,
      where: (s) => ref
          .groupsOf(
            [
              for (final it in s.items)
                if (it.countsForRotation && !it.needIngredient) ...it.aiIds,
            ].where((a) => !ref.supplementaryAiIds.contains(a)),
            MoaSystem.frac,
          )
          .isNotEmpty,
    );
    first = today;
    if (last != null && addDays(last, i).isAfter(today)) {
      first = addDays(last, i);
    }
  }

  final items = <DiseasePlanItem>[];
  for (var k = 0; k < count; k++) {
    final date = first == null ? null : addDays(first, k * i!);
    final day = date ?? addDays(today, k);
    final choice = choose(day);
    items.add(
      DiseasePlanItem(
        order: k + 1,
        date: date,
        group: choice?.moaGroupCode,
        step: choice,
      ),
    );
    if (choice != null) {
      sim.add(
        GroupUse(
          date: day,
          iracGroups: const {},
          fracGroups: {choice.moaGroupCode},
          aiIds: const {},
          onceIracGroups: const {},
          planned: true,
        ),
      );
      prevIdx = steps.indexOf(choice);
    }
  }
  return DiseasePlan(
    interval: interval,
    sequence: seq,
    past: past,
    items: items,
  );
}
