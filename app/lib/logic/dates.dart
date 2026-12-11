/// Calendar-day helpers for the rule logic.
///
/// Every date the logic touches is a calendar day stored as UTC midnight, so
/// adding days never drifts across a time-zone or DST change and comparisons
/// are plain DateTime comparisons. Convert input with [asDay] first.
library;

/// The calendar day of [d] (its local y/m/d), as UTC midnight.
DateTime asDay(DateTime d) => DateTime.utc(d.year, d.month, d.day);

/// [d] + [n] calendar days (n may be negative). Handles month/year rollover.
DateTime addDays(DateTime d, int n) => DateTime.utc(d.year, d.month, d.day + n);

/// Whole days from [from] to [to] (to − from). Both must be days from [asDay].
int daysBetween(DateTime from, DateTime to) => to.difference(from).inDays;

/// Inclusive range of calendar days.
class DayRange {
  DayRange(DateTime start, DateTime end)
    : start = asDay(start),
      end = asDay(end);

  final DateTime start;
  final DateTime end;

  bool contains(DateTime d) {
    final x = asDay(d);
    return !x.isBefore(start) && !x.isAfter(end);
  }

  bool overlaps(DateTime from, DateTime to) =>
      !asDay(to).isBefore(start) && !asDay(from).isAfter(end);

  @override
  String toString() => 'DayRange(${_iso(start)}..${_iso(end)})';
}

String _iso(DateTime d) => d.toIso8601String().substring(0, 10);
