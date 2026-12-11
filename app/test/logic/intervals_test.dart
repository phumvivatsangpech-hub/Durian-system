import 'package:flutter_test/flutter_test.dart';
import 'package:spraybook/logic/logic.dart';

import 'helpers.dart';

/// Design doc 2.9: interval choice and sprays per generation.
void main() {
  final ref = realRef();

  SprayIntervalRow rowOf(String type, String id, {String? ai}) =>
      ref.sprayIntervals.firstWhere(
        (r) =>
            r.targetType == type &&
            r.targetId == id &&
            (ai == null ? r.appliesTo.isEmpty : r.appliesTo.contains(ai)),
      );

  test('thrips: source interval_days_min', () {
    const t = PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยไฟ');
    final i = intervalFor(ref, t, const ['fipronil']);
    expect(i.basis, IntervalBasis.source);
    expect(i.days, rowOf('pest_group', 'เพลี้ยไฟ').intervalDaysMin);
    expect(i.days, 7);
    expect(i.near, isTrue, reason: 'row inferred_for_group = 1');
  });

  test('user setting beats the source value', () {
    const t = PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยไฟ');
    final i = intervalFor(ref, t, const ['fipronil'], userDays: 10);
    expect(i.basis, IntervalBasis.user);
    expect(i.days, 10);
  });

  group('powdery mildew rows split by applies_to (Q28)', () {
    const t = PestTarget(type: PestType.disease, pestId: 'powdery_mildew');

    test('sulfur → 7, benomyl → 10 (from the file)', () {
      final s = intervalFor(ref, t, const ['sulfur']);
      final b = intervalFor(ref, t, const ['benomyl']);
      expect(
        s.days,
        rowOf('disease', 'powdery_mildew', ai: 'sulfur').intervalDaysMin,
      );
      expect(
        b.days,
        rowOf('disease', 'powdery_mildew', ai: 'benomyl').intervalDaysMin,
      );
      expect([s.days, b.days], [7, 10]);
    });

    test('another fungicide has no interval (no catch-all row)', () {
      final c = intervalFor(ref, t, const ['carbendazim']);
      expect(c.basis, IntervalBasis.none);
      expect(c.days, isNull);
    });
  });

  group('no interval', () {
    test('user_setting disease → none, hint stays display-only', () {
      const t = PestTarget(
        type: PestType.disease,
        pestId: 'phomopsis_leaf_spot',
      );
      final i = intervalFor(ref, t, const ['benomyl']);
      expect(i.basis, IntervalBasis.none);
      expect(i.days, isNull);
      expect(i.row?.hintTextTh, isNotNull, reason: 'shown under the field');
    });

    test('group with no row at all → none', () {
      const t = PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยอ่อน');
      expect(
        intervalFor(ref, t, const ['imidacloprid']).basis,
        IntervalBasis.none,
      );
    });

    test('user setting gives an interval where the file has none', () {
      const t = PestTarget(type: PestType.disease, pestId: 'pink_disease');
      final i = intervalFor(ref, t, const ['tebuconazole'], userDays: 14);
      expect(i.days, 14);
      expect(i.basis, IntervalBasis.user);
    });
  });

  group('perGeneration n = min(3, floor(W / i))', () {
    int n(String group, List<String> option) {
      final t = PestTarget(type: PestType.insect, visualGroup: group);
      final w = windowFor(ref, t)!.days;
      final i = intervalFor(ref, t, option).days!;
      return perGeneration(ref, w, i, option);
    }

    test('thrips 14 / 7 → 2', () => expect(n('เพลี้ยไฟ', ['fipronil']), 2));
    test(
      'mealybug 27 / 7 → 3',
      () => expect(n('เพลี้ยแป้ง', ['malathion']), 3),
    );
    test('red mite 14 / 5 → 2, hexythiazox → 1', () {
      expect(n('ไรแดง', ['amitraz']), 2);
      expect(n('ไรแดง', ['hexythiazox']), 1);
    });
    test(
      'psyllid 19 / 14 → 1',
      () => expect(n('เพลี้ยไก่แจ้', ['carbaryl']), 1),
    );
    test(
      'fruit borer 23 / 20 → 1',
      () => expect(n('หนอนเจาะผล', ['lambda_cyhalothrin']), 1),
    );
    test('i > W still allows 1', () => expect(perGeneration(ref, 5, 9, []), 1));
  });

  test('seed borer: interval 7 shorter than life-cycle 10 → flagged (Q26)', () {
    const t = PestTarget(type: PestType.insect, visualGroup: 'หนอนเจาะเมล็ด');
    final i = intervalFor(ref, t, const ['deltamethrin']);
    expect(i.days, 7);
    expect(i.row!.intervalDaysLifecycle, 10);
    expect(i.shorterThanLifecycle, isTrue);
  });
}
