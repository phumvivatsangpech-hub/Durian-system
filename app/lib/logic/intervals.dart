/// Spray interval and sprays per generation (design doc 2.9). Every number
/// comes from spray_intervals.csv or from a value the user set.
library;

import 'inputs.dart';
import 'logic_ref.dart';

enum IntervalBasis {
  /// Value the user set ("ค่าที่ตั้งเอง").
  user,

  /// `interval_days_min` of a `source` row.
  source,

  /// No interval: "ไม่มีคำแนะนำระยะห่าง โปรดดูฉลาก".
  none,
}

class IntervalInfo {
  const IntervalInfo(this.days, this.basis, {this.row, this.near = false});

  /// null when [basis] is none.
  final int? days;
  final IntervalBasis basis;

  /// The matching row, if any (for S9 range, life-cycle value, and the
  /// hint text under the user-setting field). A `user_setting` row is
  /// returned here with [days] null.
  final SprayIntervalRow? row;

  /// "อ้างอิงจากชนิดใกล้เคียง" label (design 2.8 Q15).
  final bool near;

  /// Source interval shorter than the life-cycle value (Q26): the plan may
  /// have more spray days than [perGeneration] in one generation.
  bool get shorterThanLifecycle =>
      basis == IntervalBasis.source &&
      row?.intervalDaysLifecycle != null &&
      days! < row!.intervalDaysLifecycle!;
}

/// Design 2.9 `intervalFor` for one option (list of AI ids, a mixture has
/// several). [userDays]: the user's own setting for this target, or null.
IntervalInfo intervalFor(
  LogicRef ref,
  PestTarget target,
  List<String> option, {
  int? userDays,
}) {
  final key = ref.keyOf(target);
  final rows = key == null
      ? const <SprayIntervalRow>[]
      : [
          for (final r in ref.sprayIntervals)
            if (r.targetType == key.type && r.targetId == key.id) r,
        ];
  SprayIntervalRow? row;
  for (final r in rows) {
    if (r.appliesTo.isNotEmpty &&
        option.isNotEmpty &&
        option.every(r.appliesTo.contains)) {
      row = r;
      break;
    }
  }
  row ??= rows.where((r) => r.appliesTo.isEmpty).firstOrNull;
  final near =
      row != null &&
      (row.inferredForGroup ||
          (target.pestId != null && !row.basisPestIds.contains(target.pestId)));

  if (userDays != null && userDays > 0) {
    return IntervalInfo(userDays, IntervalBasis.user, row: row);
  }
  if (row != null &&
      row.intervalBasis == SprayIntervalRow.basisSource &&
      row.intervalDaysMin != null &&
      row.intervalDaysMin! > 0) {
    return IntervalInfo(
      row.intervalDaysMin,
      IntervalBasis.source,
      row: row,
      near: near,
    );
  }
  return IntervalInfo(null, IntervalBasis.none, row: row, near: near);
}

/// Interval for a plan step that offers several options (`;`). Every option
/// must have a value, else none (the app does not guess which product the
/// user will pick); when all have one, the shortest is used (switches
/// groups sooner, owner's rule when values differ).
IntervalInfo intervalForStep(
  LogicRef ref,
  PestTarget target,
  RotationStep step, {
  int? userDays,
}) {
  if (step.aiOptions.isEmpty) {
    return intervalFor(ref, target, const [], userDays: userDays);
  }
  IntervalInfo? best;
  for (final o in step.aiOptions) {
    final i = intervalFor(ref, target, o, userDays: userDays);
    if (i.days == null) return i;
    if (best == null || i.days! < best.days!) best = i;
  }
  return best!;
}

/// Design 2.9 `perGeneration`: n = min(3, floor(W / i)), 1 for an
/// once-per-generation option, at least 1.
int perGeneration(LogicRef ref, int w, int i, List<String> option) {
  var n = w ~/ i;
  if (n > kMaxUsesPerGeneration) n = kMaxUsesPerGeneration;
  if (option.any((a) => ref.ai[a]?.oncePerGeneration ?? false) && n > 1) {
    n = 1;
  }
  return n < 1 ? 1 : n;
}

/// [perGeneration] for a step: the smallest over its options (if any option
/// is once-per-generation, plan as 1, the safer reading).
int perGenerationForStep(LogicRef ref, int w, int i, RotationStep step) {
  if (step.aiOptions.isEmpty) return perGeneration(ref, w, i, const []);
  var n = kMaxUsesPerGeneration;
  for (final o in step.aiOptions) {
    final x = perGeneration(ref, w, i, o);
    if (x < n) n = x;
  }
  return n;
}
