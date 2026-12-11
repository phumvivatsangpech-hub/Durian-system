import 'package:intl/intl.dart';

/// Dates are stored as ISO (Gregorian) and shown in the Buddhist Era
/// (design doc 1.1 item 6). Needs Thai date symbols loaded: the app gets them
/// from GlobalMaterialLocalizations; tests call initializeDateFormatting('th').

/// "วันพุธ 9 ธ.ค. 2569"
String formatThaiLongDate(DateTime d) =>
    '${DateFormat('EEEE d MMM', 'th').format(d)} ${d.year + 543}';

/// "9 ธ.ค. 2569"
String formatThaiShortDate(DateTime d) =>
    '${DateFormat('d MMM', 'th').format(d)} ${d.year + 543}';
