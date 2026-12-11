/// Disease side (design doc 2.4): risk months, consecutive sprays per FRAC
/// group, and the per-365-day cap. All limits come from disease_rules.csv.
library;

import 'dates.dart';
import 'generations.dart';
import 'logic_ref.dart';

enum DiseaseGroupState {
  /// "[ใช้ได้]"
  usable,

  /// "[ต้องสลับกลุ่ม] ต้องใช้สารกำจัดเชื้อรากลุ่มอื่นคั่น 1 ครั้งก่อน"
  needOtherGroupFirst,

  /// "[งดใช้] ถึง freeOn − 1" (per-365-day cap)
  restingYear,
}

class DiseaseGroupStatus {
  const DiseaseGroupStatus({
    required this.group,
    required this.state,
    required this.consecutive,
    required this.perYear,
    this.maxConsecutive,
    this.maxPerYear,
    this.freeOn,
    this.messages = const [],
  });

  final String group;
  final DiseaseGroupState state;
  final int consecutive;
  final int perYear;

  /// null = no cap in the file.
  final int? maxConsecutive;
  final int? maxPerYear;

  /// When [state] is restingYear: first day usable again.
  final DateTime? freeOn;

  /// `app_message_th` of the matching rows (e.g. metalaxyl).
  final List<String> messages;

  bool get usable => state == DiseaseGroupState.usable;
}

/// Design 2.4 `diseaseGroupStatus`. [diseases] empty = any disease (use the
/// lowest cap of every row with this group). Sprays after [today] ignored.
DiseaseGroupStatus diseaseGroupStatus(
  LogicRef ref,
  String group,
  List<String> diseases,
  DateTime today,
  Iterable<GroupUse> uses,
) {
  final t = asDay(today);
  final fung = [
    for (final u in uses)
      if (u.fracGroups.isNotEmpty && !u.date.isAfter(t)) u,
  ]..sort((a, b) => b.date.compareTo(a.date));

  var consec = 0;
  for (final u in fung) {
    if (!u.fracGroups.contains(group)) break;
    consec++;
  }
  final from = addDays(t, -kYearWindowDays);
  final yearDates = [
    for (final u in fung)
      if (u.fracGroups.contains(group) && u.date.isAfter(from)) u.date,
  ]..sort();

  final rows = [
    for (final r in ref.diseaseRules)
      if (r.fracGroup == group &&
          (diseases.isEmpty || diseases.contains(r.diseaseId)))
        r,
  ];
  int? minOf(Iterable<int?> xs) {
    int? m;
    for (final x in xs) {
      if (x != null && (m == null || x < m)) m = x;
    }
    return m;
  }

  final maxC = minOf(rows.map((r) => r.maxConsecutive));
  final maxY = minOf(rows.map((r) => r.maxPerYearLow));
  final messages = {
    for (final r in rows)
      if (r.appMessageTh case final m? when m.isNotEmpty) m,
  }.toList();

  if (maxY != null && yearDates.length >= maxY) {
    final oldest = yearDates[yearDates.length - maxY];
    return DiseaseGroupStatus(
      group: group,
      state: DiseaseGroupState.restingYear,
      consecutive: consec,
      perYear: yearDates.length,
      maxConsecutive: maxC,
      maxPerYear: maxY,
      freeOn: addDays(oldest, kYearWindowDays),
      messages: messages,
    );
  }
  return DiseaseGroupStatus(
    group: group,
    state: (maxC != null && consec >= maxC)
        ? DiseaseGroupState.needOtherGroupFirst
        : DiseaseGroupState.usable,
    consecutive: consec,
    perYear: yearDates.length,
    maxConsecutive: maxC,
    maxPerYear: maxY,
    messages: messages,
  );
}

/// Design 2.4 `riskNow`: diseases whose risk months include [today]'s month.
/// Diseases with mask 0 ("ไม่อยู่ในปฏิทินรายเดือน") are not returned; the
/// screen shows them as "no data", not "no risk".
List<String> diseasesAtRisk(LogicRef ref, DateTime today) {
  final bit = 1 << (today.month - 1);
  return {
    for (final r in ref.diseaseRules)
      if (r.riskMonths & bit != 0) r.diseaseId,
  }.toList();
}

/// Diseases whose rows have no risk-month data at all.
List<String> diseasesWithoutRiskCalendar(LogicRef ref) {
  final withData = {
    for (final r in ref.diseaseRules)
      if (r.riskMonths != 0) r.diseaseId,
  };
  return {
    for (final r in ref.diseaseRules)
      if (!withData.contains(r.diseaseId)) r.diseaseId,
  }.toList();
}
