import 'package:flutter_test/flutter_test.dart';
import 'package:spraybook/logic/logic.dart';

import 'helpers.dart';

/// Design doc 2.5 and the S3 group checks of 2.3 / 2.4.
void main() {
  final ref = realRef();
  final flowering = [DayRange(d(2027, 1, 10), d(2027, 2, 20))];

  List<SprayWarningKind> kinds(List<SprayWarning> w) => [
    for (final x in w) x.kind,
  ];

  group('bee warning only for bee_toxicity = high (Q30, Q43)', () {
    test('imidacloprid inside flowering → red banner, verified', () {
      final w = beeWarning(ref, 'imidacloprid', d(2027, 1, 15), flowering)!;
      expect(w.kind, SprayWarningKind.beeFlowering);
      expect(w.unverified, isFalse);
    });

    test('imidacloprid outside flowering → icon line only', () {
      final w = beeWarning(ref, 'imidacloprid', d(2026, 12, 15), flowering)!;
      expect(w.kind, SprayWarningKind.beeIcon);
    });

    test('flowering period edges are inclusive', () {
      expect(
        beeWarning(ref, 'imidacloprid', d(2027, 2, 20), flowering)!.kind,
        SprayWarningKind.beeFlowering,
      );
      expect(
        beeWarning(ref, 'imidacloprid', d(2027, 2, 21), flowering)!.kind,
        SprayWarningKind.beeIcon,
      );
    });

    test('no flowering period set → icon line', () {
      expect(
        beeWarning(ref, 'imidacloprid', d(2027, 1, 15), const [])!.kind,
        SprayWarningKind.beeIcon,
      );
    });

    test(
      'high but unverified (pyrazophos in the file) → "(ข้อมูลยังไม่ยืนยัน)"',
      () {
        final a = ref.ai['pyrazophos']!;
        expect(a.beeToxicity, 'high');
        expect(a.beeVerified, isFalse);
        expect(
          beeWarning(ref, 'pyrazophos', d(2027, 1, 15), flowering)!.unverified,
          isTrue,
        );
      },
    );

    test('moderate (benomyl, flutriafol) and low do not warn', () {
      for (final id in ['benomyl', 'flutriafol', 'amitraz']) {
        expect(
          beeWarning(ref, id, d(2027, 1, 15), flowering),
          isNull,
          reason: id,
        );
      }
    });
  });

  test('chlorpyrifos → banned (needs confirm), still only a warning', () {
    final w = itemWarnings(
      ref,
      const SprayItemFact(aiIds: ['chlorpyrifos']),
      sprayedOn: d(2026, 12, 11),
    );
    expect(kinds(w), contains(SprayWarningKind.banned));
    expect(
      w.firstWhere((x) => x.kind == SprayWarningKind.banned).needsConfirm,
      isTrue,
    );
  });

  test('carbosulfan → no valid registration', () {
    final w = itemWarnings(
      ref,
      const SprayItemFact(aiIds: ['carbosulfan']),
      sprayedOn: d(2026, 12, 11),
    );
    expect(kinds(w), contains(SprayWarningKind.unregistered));
  });

  test('expired registration and need-ingredient', () {
    final w = itemWarnings(
      ref,
      SprayItemFact(
        aiIds: const ['fipronil'],
        registrationExpiry: d(2026, 1, 1),
      ),
      sprayedOn: d(2026, 12, 11),
    );
    expect(kinds(w), contains(SprayWarningKind.registrationExpired));
    final n = itemWarnings(
      ref,
      const SprayItemFact(aiIds: [], needIngredient: true),
      sprayedOn: d(2026, 12, 11),
    );
    expect(kinds(n), [SprayWarningKind.needIngredient]);
  });

  test('resting group 4 on 9 Dec → orange warning with until / freeOn', () {
    final sprays = [
      spray(d(2026, 11, 28), ['imidacloprid']),
      spray(d(2026, 12, 2), ['imidacloprid']),
      spray(d(2026, 12, 7), ['imidacloprid']),
    ];
    final st = insectGroupStatus(
      ref,
      '4',
      14,
      const [],
      sprays,
      d(2026, 12, 9),
    );
    final w = itemWarnings(
      ref,
      const SprayItemFact(aiIds: ['imidacloprid']),
      sprayedOn: d(2026, 12, 9),
      insectStatusByGroup: {'4': st},
    );
    final r = w.firstWhere((x) => x.kind == SprayWarningKind.groupResting);
    expect(r.until, d(2026, 12, 25));
    expect(r.freeOn, d(2026, 12, 26));
    expect(r.needsConfirm, isTrue);
  });

  test('hexythiazox a 2nd time in the same generation → group 10 resting', () {
    final st = insectGroupStatus(
      ref,
      '10',
      14,
      [ObservationFact(genStartOn: d(2026, 12, 3))],
      [
        spray(d(2026, 12, 4), ['hexythiazox']),
      ],
      d(2026, 12, 10),
    );
    final w = itemWarnings(
      ref,
      const SprayItemFact(aiIds: ['hexythiazox']),
      sprayedOn: d(2026, 12, 10),
      insectStatusByGroup: {'10': st},
    );
    final r = w.firstWhere((x) => x.kind == SprayWarningKind.groupResting);
    expect(r.until, d(2026, 12, 30));
  });

  test('once-per-generation AI after another AI of the same group used', () {
    // Made-up group X: x_normal (limit 3) used once, then x_once picked.
    final r = synthRef(
      sequence: ['X'],
      extraAis: [
        testAi('x_normal', MoaSystem.irac, 'X'),
        testAi('x_once', MoaSystem.irac, 'X', once: true),
      ],
    );
    final st = insectGroupStatus(r, 'X', 14, const [], [
      spray(d(2026, 12, 1), ['x_normal']),
    ], d(2026, 12, 3));
    expect(st.resting, isFalse);
    expect(st.used, 1);
    final w = itemWarnings(
      r,
      const SprayItemFact(aiIds: ['x_once']),
      sprayedOn: d(2026, 12, 3),
      insectStatusByGroup: {'X': st},
    );
    expect(kinds(w), contains(SprayWarningKind.oncePerGenerationUsed));
  });

  test('hexythiazox at the 365-day cap → aiYearCap with freeOn', () {
    final uses = toGroupUses(ref, [
      spray(d(2026, 1, 10), ['hexythiazox']),
      spray(d(2026, 6, 1), ['hexythiazox']),
    ]);
    final w = itemWarnings(
      ref,
      const SprayItemFact(aiIds: ['hexythiazox']),
      sprayedOn: d(2026, 12, 11),
      uses: uses,
    );
    final y = w.firstWhere((x) => x.kind == SprayWarningKind.aiYearCap);
    expect(y.freeOn, d(2027, 1, 10));
    expect(y.until, d(2027, 1, 9));
  });

  group('disease side', () {
    test('metalaxyl message always shown (from disease_rules.csv)', () {
      final w = itemWarnings(
        ref,
        const SprayItemFact(aiIds: ['metalaxyl']),
        sprayedOn: d(2026, 12, 11),
      );
      expect(kinds(w), contains(SprayWarningKind.diseaseMessage));
    });

    test('benomyl twice in a row for powdery mildew → need other group', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 12, 1), ['benomyl']),
      ]);
      final st = diseaseGroupStatus(
        ref,
        '1',
        ['powdery_mildew'],
        d(2026, 12, 8),
        uses,
      );
      expect(st.state, DiseaseGroupState.needOtherGroupFirst);
      final w = itemWarnings(
        ref,
        const SprayItemFact(aiIds: ['benomyl']),
        sprayedOn: d(2026, 12, 8),
        diseaseStatusByGroup: {'1': st},
      );
      expect(kinds(w), contains(SprayWarningKind.diseaseNeedOtherGroup));
    });

    test('a sulfur spray in between resets the run', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 12, 1), ['benomyl']),
        spray(d(2026, 12, 5), ['sulfur']),
      ]);
      expect(
        diseaseGroupStatus(
          ref,
          '1',
          ['powdery_mildew'],
          d(2026, 12, 8),
          uses,
        ).usable,
        isTrue,
      );
    });

    test('insecticide-only spray and biologicals do not break the run', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 12, 1), ['benomyl']),
        spray(d(2026, 12, 3), ['imidacloprid']),
        spray(d(2026, 12, 4), ['trichoderma_spp']),
      ]);
      expect(
        diseaseGroupStatus(
          ref,
          '1',
          ['powdery_mildew'],
          d(2026, 12, 8),
          uses,
        ).state,
        DiseaseGroupState.needOtherGroupFirst,
      );
    });

    test('per-365-day cap, rolling across the year end', () {
      final cap = ref.diseaseRules
          .firstWhere(
            (r) => r.diseaseId == 'anthracnose' && r.fracGroup == '11',
          )
          .maxPerYearLow!;
      final uses = toGroupUses(ref, [
        for (var k = 0; k < cap; k++) ...[
          spray(d(2026, 6 + k, 1), ['azoxystrobin']),
          spray(d(2026, 6 + k, 10), ['mancozeb']),
        ],
      ]);
      final st = diseaseGroupStatus(
        ref,
        '11',
        ['anthracnose'],
        d(2027, 1, 5),
        uses,
      );
      expect(st.state, DiseaseGroupState.restingYear);
      expect(st.freeOn, d(2027, 6, 1));
    });

    test('risk months: December → powdery mildew at risk, pink not', () {
      final r = diseasesAtRisk(ref, d(2026, 12, 11));
      expect(r, contains('powdery_mildew'));
      expect(r, isNot(contains('pink_disease')));
      expect(diseasesWithoutRiskCalendar(ref), contains('phomopsis_leaf_spot'));
    });
  });
}
