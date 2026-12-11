import 'dart:io';

import 'package:flutter/foundation.dart' show SynchronousFuture;
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:spraybook/app.dart';
import 'package:spraybook/data/local/local_backend.dart';
import 'package:spraybook/reference/reference_data.dart';

/// Phase 0 path on the local stand-in backend:
/// S0 → S0x → S1 (name) → home → bottom bar → S21 → S17 → sign out → S0 →
/// sign in again → straight to home with the same farm.
void main() {
  final ref = ReferenceData.parse(
    File('assets/reference.json').readAsStringSync(),
  );

  testWidgets('first run to home, menu, sign out and back in', (tester) async {
    // Typical mid-range Android phone: 1080 x 2340 px at 2.75x.
    tester.view.physicalSize = const Size(1080, 2340);
    tester.view.devicePixelRatio = 2.75;
    addTearDown(tester.view.reset);
    final backend = createLocalBackend();
    await tester.pumpWidget(
      SprayBookApp(
        backend: backend,
        referenceLoader: () => SynchronousFuture(ref),
      ),
    );
    await tester.pumpAndSettle();

    // S0
    expect(find.text('เข้าสู่ระบบด้วย Google'), findsOneWidget);
    expect(find.textContaining('โหมดทดลองในเครื่อง'), findsOneWidget);
    await tester.tap(find.text('เข้าสู่ระบบด้วย Google'));
    await tester.pumpAndSettle();

    // S0x
    expect(find.text('ก่อนเริ่มใช้งาน'), findsOneWidget);
    expect(find.text('ข้อควรทราบ'), findsOneWidget);
    await tester.tap(find.text('รับทราบ'));
    await tester.pumpAndSettle();

    // S1 name step, default name, rename
    expect(find.text('ตั้งค่าสวน'), findsOneWidget);
    expect(find.text('สวนของฉัน'), findsOneWidget);
    await tester.enterText(find.byType(TextField), 'สวนทดสอบ');
    await tester.tap(find.text('ถัดไป'));
    await tester.pumpAndSettle();

    // S2 + bottom bar with 5 buttons
    expect(find.text('สวนทดสอบ'), findsOneWidget);
    expect(find.text('ยังไม่มีแผนพ่นสาร'), findsOneWidget);
    expect(find.text('+ บันทึกการพ่นสาร'), findsOneWidget);
    for (final label in ['หน้าหลัก', 'ปฏิทิน', 'แผน', 'สำรวจ', 'เพิ่มเติม']) {
      expect(
        find.descendant(
          of: find.byType(NavigationBar),
          matching: find.text(label),
        ),
        findsOneWidget,
        reason: label,
      );
    }

    // Top-level tabs open their own titles
    await tester.tap(find.text('ปฏิทิน'));
    await tester.pumpAndSettle();
    expect(find.text('ปฏิทินงานสวน'), findsOneWidget);

    // S21 has 8 rows
    await tester.tap(
      find.descendant(
        of: find.byType(NavigationBar),
        matching: find.text('เพิ่มเติม'),
      ),
    );
    await tester.pumpAndSettle();
    for (final row in [
      'ภาพรวมการพ่นสาร',
      'ค่าใช้จ่าย',
      'ผลิตภัณฑ์ของฉัน',
      'คำแนะนำกลุ่มสาร',
      'กลุ่มสาร (IRAC / FRAC)',
      'คลังภาพศัตรูพืช',
      'การตั้งค่า',
      'แจ้งปัญหา',
    ]) {
      expect(find.widgetWithText(ListTile, row), findsOneWidget, reason: row);
    }

    // S17 shows reference version, then sign out
    await tester.tap(find.widgetWithText(ListTile, 'การตั้งค่า'));
    await tester.pumpAndSettle();
    expect(find.text(ref.meta.refVersion), findsOneWidget);
    await tester.tap(find.text('ออกจากระบบ'));
    await tester.pumpAndSettle();
    expect(find.text('เข้าสู่ระบบด้วย Google'), findsOneWidget);

    // Sign in again: no S0x, no S1, same farm
    await tester.tap(find.text('เข้าสู่ระบบด้วย Google'));
    await tester.pumpAndSettle();
    expect(find.text('ก่อนเริ่มใช้งาน'), findsNothing);
    expect(find.text('สวนทดสอบ'), findsOneWidget);
  });

  test('no on-screen string says "ลุง" (design doc 3.1)', () {
    final arb = File('lib/l10n/app_th.arb').readAsStringSync();
    expect(arb.contains('ลุง'), isFalse);
  });
}
