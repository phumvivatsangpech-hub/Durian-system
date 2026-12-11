import 'dart:io';

import 'package:flutter/foundation.dart' show SynchronousFuture;
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:spraybook/app.dart';
import 'package:spraybook/data/local/local_backend.dart';
import 'package:spraybook/reference/reference_data.dart';
import 'package:spraybook/ui/widgets/content_width.dart';

/// Layout checks for phase 0 screens. Any "RenderFlex overflowed" or
/// unbounded-constraint error during these runs fails the test
/// (skills flutter-fix-layout-issues, flutter-build-responsive-layout).
void main() {
  final ref = ReferenceData.parse(
    File('assets/reference.json').readAsStringSync(),
  );

  // Scroll the target into view first, as a user with large text would.
  Future<void> tapVisible(WidgetTester tester, Finder f) async {
    await tester.ensureVisible(f);
    await tester.pumpAndSettle();
    await tester.tap(f, warnIfMissed: true);
    await tester.pumpAndSettle();
  }

  Future<void> walkAllPhase0Screens(WidgetTester tester) async {
    await tester.pumpWidget(
      SprayBookApp(
        backend: createLocalBackend(),
        referenceLoader: () => SynchronousFuture(ref),
      ),
    );
    await tester.pumpAndSettle();
    await tapVisible(tester, find.text('เข้าสู่ระบบด้วย Google'));
    await tapVisible(tester, find.text('รับทราบ'));
    await tapVisible(tester, find.text('ถัดไป'));
    // Home content must still get room next to the fixed bars.
    expect(find.text('ยังไม่มีแผนพ่นสาร'), findsOneWidget);
    for (final tab in ['ปฏิทิน', 'แผน', 'สำรวจ', 'เพิ่มเติม']) {
      await tester.tap(
        find.descendant(
          of: find.byType(NavigationBar),
          matching: find.text(tab),
        ),
      );
      await tester.pumpAndSettle();
    }
    // S21 rows are built lazily; scroll the list until the row exists.
    final settingsRow = find.widgetWithText(ListTile, 'การตั้งค่า');
    await tester.scrollUntilVisible(
      settingsRow,
      100,
      scrollable: find
          .descendant(
            of: find.byType(ContentWidth),
            matching: find.byType(Scrollable),
          )
          .last,
    );
    await tapVisible(tester, settingsRow);
    final signOut = find.text('ออกจากระบบ');
    await tester.scrollUntilVisible(
      signOut,
      100,
      scrollable: find.byType(Scrollable).last,
    );
    expect(signOut, findsOneWidget);
  }

  void setView(WidgetTester tester, Size logical, {double textScale = 1.0}) {
    tester.view.physicalSize = logical * 2;
    tester.view.devicePixelRatio = 2;
    tester.platformDispatcher.textScaleFactorTestValue = textScale;
    addTearDown(tester.view.reset);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
  }

  testWidgets('small phone with the largest system font (200%)', (
    tester,
  ) async {
    setView(tester, const Size(360, 640), textScale: 2.0);
    await walkAllPhase0Screens(tester);
  });

  testWidgets('landscape phone', (tester) async {
    setView(tester, const Size(780, 360));
    await walkAllPhase0Screens(tester);
  });

  testWidgets('wide window keeps content at a readable width', (tester) async {
    setView(tester, const Size(1280, 800));
    await walkAllPhase0Screens(tester);
    final list = tester.getSize(
      find
          .descendant(
            of: find.byType(ContentWidth),
            matching: find.byType(ListView),
          )
          .last,
    );
    expect(list.width, lessThanOrEqualTo(ContentWidth.maxContentWidth));
  });

  testWidgets('main buttons are at least 48 dp tall', (tester) async {
    setView(tester, const Size(360, 640));
    await tester.pumpWidget(
      SprayBookApp(
        backend: createLocalBackend(),
        referenceLoader: () => SynchronousFuture(ref),
      ),
    );
    await tester.pumpAndSettle();
    expect(
      tester.getSize(find.byType(FilledButton)).height,
      greaterThanOrEqualTo(48),
    );
    await tester.tap(find.text('เข้าสู่ระบบด้วย Google'));
    await tester.pumpAndSettle();
    expect(
      tester.getSize(find.byType(FilledButton)).height,
      greaterThanOrEqualTo(48),
    );
    expect(
      tester.getSize(find.byType(BackButton)).height,
      greaterThanOrEqualTo(48),
    );
  });
}
