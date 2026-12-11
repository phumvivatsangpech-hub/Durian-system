/// Plain inputs for the rule logic. The data layer maps its own records
/// (Firestore spray / observation documents) onto these, so the logic stays
/// pure Dart and testable without Firebase.
library;

import 'dates.dart';

/// Pest/disease type values exactly as written in pests.csv `type`.
abstract final class PestType {
  static const insect = 'แมลง';
  static const mite = 'ไร';
  static const disease = 'โรค';
}

/// What the user is treating. At least one field must be set.
/// - known species: [pestId] (visual group and type are looked up)
/// - only the look-alike group: [visualGroup] (+ [type])
/// - only the type, e.g. "ไร": [type]
class PestTarget {
  const PestTarget({this.type, this.visualGroup, this.pestId});

  final String? type;
  final String? visualGroup;
  final String? pestId;

  @override
  String toString() => 'PestTarget($type, $visualGroup, $pestId)';
}

/// One product line in a spray (design doc 1.3 `items`).
class SprayItemFact {
  const SprayItemFact({
    required this.aiIds,
    this.countsForRotation = true,
    this.needIngredient = false,
    this.registrationExpiry,
  });

  /// Active ingredient ids. A mixture product lists every component.
  final List<String> aiIds;

  /// false for foliar fertiliser, sticker, hormone: never counted.
  final bool countsForRotation;

  /// Product outside the list whose active ingredient is not known yet
  /// (item status `need_ingredient`). Not counted.
  final bool needIngredient;

  /// From the reference product, if any. Used only for the expiry warning.
  final DateTime? registrationExpiry;
}

/// One spray event (whole farm), design doc 1.3 `sprays`.
class SprayFact {
  SprayFact({
    required DateTime sprayedOn,
    required this.items,
    this.id,
    this.deleted = false,
    this.targetPestIds = const [],
    this.targetVisualGroups = const [],
  }) : sprayedOn = asDay(sprayedOn);

  final String? id;
  final DateTime sprayedOn;
  final List<SprayItemFact> items;
  final bool deleted;

  /// What the user said the spray was for. Only used to find "the last spray
  /// for this target" when placing plan dates; group counting ignores it
  /// because the spray hits every pest in the farm.
  final List<String> targetPestIds;
  final List<String> targetVisualGroups;
}

/// An observation already matched to the target by the caller.
/// Only its generation start matters for generation chains (design 2.3).
class ObservationFact {
  ObservationFact({required DateTime genStartOn, this.deleted = false})
    : genStartOn = asDay(genStartOn);

  final DateTime genStartOn;
  final bool deleted;
}
