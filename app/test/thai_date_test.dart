import 'package:flutter_test/flutter_test.dart';
import 'package:intl/date_symbol_data_local.dart';
import 'package:spraybook/util/thai_date.dart';

void main() {
  setUpAll(() => initializeDateFormatting('th'));

  test('Buddhist Era year and Thai month abbreviation', () {
    expect(formatThaiShortDate(DateTime(2026, 12, 9)), '9 ธ.ค. 2569');
    expect(formatThaiShortDate(DateTime(2027, 1, 9)), '9 ม.ค. 2570');
  });

  test('long date has the weekday', () {
    expect(formatThaiLongDate(DateTime(2026, 12, 9)), 'วันพุธ 9 ธ.ค. 2569');
  });
}
