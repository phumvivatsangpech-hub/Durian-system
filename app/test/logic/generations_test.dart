import 'package:flutter_test/flutter_test.dart';
import 'package:spraybook/logic/logic.dart';

import 'helpers.dart';

/// Design doc 2.1–2.3, examples (ก) 2.6 and (ข) 2.7.
void main() {
  final ref = realRef();
  const thrips = PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยไฟ');
  const mites = PestTarget(type: PestType.mite);

  group('2.1 windowFor reads the file', () {
    test('thrips group = 14 days, not an estimate (from the data)', () {
      final w = windowFor(ref, thrips)!;
      final vg = ref.visualGroupByName['เพลี้ยไฟ']!;
      expect(w.days, vg.windowDays);
      expect(w.days, 14, reason: 'design 2.6');
      expect(w.isEstimate, isFalse);
    });

    test('type only "ไร" → shortest mite, african_red_mite 14 days (2.7)', () {
      final w = windowFor(ref, mites)!;
      expect(w.days, 14);
      expect(w.sourcePestId, 'african_red_mite');
    });

    test('leaf beetle group uses the 30-day estimate row with its label', () {
      final w = windowFor(
        ref,
        const PestTarget(pestId: 'leaf_beetle_aprosterna'),
      )!;
      expect(w.days, ref.windowByPest['leaf_beetle_aprosterna']!.windowDays);
      expect(w.days, 30);
      expect(w.isEstimate, isTrue);
    });

    test('coconut scale = 35 days as in the file', () {
      final w = windowFor(ref, const PestTarget(pestId: 'coconut_scale'))!;
      expect(w.days, 35);
      // The file says is_estimate = false, design 2.1 / memory say estimate.
      // Reported as a data mismatch; the app shows what the file says.
      expect(w.isEstimate, ref.windowByPest['coconut_scale']!.isEstimate);
    });

    test('disease has no window', () {
      expect(windowFor(ref, const PestTarget(pestId: 'anthracnose')), isNull);
    });
  });

  group('2.2 observation window (chili thrips seen 9 Dec 2569)', () {
    const t = PestTarget(pestId: 'chili_thrips');
    final seen = d(2026, 12, 9);

    test('egg → ends 22 Dec', () {
      final o = observationWindow(ref, t, seen, 'egg')!;
      expect(o.genStartOn, d(2026, 12, 9));
      expect(o.nextGenOn, d(2026, 12, 23));
      expect(o.windowEndOn, d(2026, 12, 22));
    });

    test('larva → starts 3 Dec, ends 16 Dec', () {
      final o = observationWindow(ref, t, seen, 'nymph_or_larva')!;
      expect(o.genStartOn, d(2026, 12, 3));
      expect(o.windowEndOn, d(2026, 12, 16));
    });

    test('pupa → starts 27 Nov, ends 10 Dec', () {
      final o = observationWindow(ref, t, seen, 'pupa')!;
      expect(o.genStartOn, d(2026, 11, 27));
      expect(o.windowEndOn, d(2026, 12, 10));
    });

    test('adult (blank in file) and unsure → full generation, offset null', () {
      for (final s in ['adult', kStageUnsure]) {
        final o = observationWindow(ref, t, seen, s)!;
        expect(o.stageOffsetDays, isNull, reason: s);
        expect(o.windowEndOn, d(2026, 12, 22), reason: s);
      }
    });

    test('(ข) mite, unsure stage, seen 3 Dec → ends 16 Dec', () {
      final o = observationWindow(ref, mites, d(2026, 12, 3), kStageUnsure)!;
      expect(o.window.days, 14);
      expect(o.windowEndOn, d(2026, 12, 16));
    });

    test('(ข) mite adult seen 3 Dec → next gen 8 Dec, shown 7 Dec', () {
      final o = observationWindow(ref, mites, d(2026, 12, 3), 'adult')!;
      expect(o.nextGenOn, d(2026, 12, 8));
      expect(o.windowEndOn, d(2026, 12, 7));
    });
  });

  group('2.3 example (ก): imidacloprid 28 Nov, 2 Dec, 7 Dec 2569', () {
    final sprays = [
      spray(d(2026, 11, 28), ['imidacloprid']),
      spray(d(2026, 12, 2), ['imidacloprid']),
      spray(d(2026, 12, 7), ['imidacloprid']),
    ];
    final today = d(2026, 12, 9);

    test('generation 1 = 28 Nov – 11 Dec', () {
      final gens = generations(14, const [], toGroupUses(ref, sprays), today);
      expect(gens.first.start, d(2026, 11, 28));
      expect(gens.first.end, d(2026, 12, 11));
    });

    test('group 4: 3 uses → rest until 25 Dec, usable again 26 Dec', () {
      final st = insectGroupStatus(ref, '4', 14, const [], sprays, today);
      expect(st.resting, isTrue);
      expect(st.used, 3);
      expect(st.rest!.until, d(2026, 12, 25));
      expect(st.rest!.freeOn, d(2026, 12, 26), reason: 'not 12 Dec');
      expect(st.restGeneration!.start, d(2026, 12, 12));
      expect(st.capReachedInCurrentGeneration, isTrue);
    });

    test('still resting on 25 Dec, free on 26 Dec', () {
      expect(
        insectGroupStatus(
          ref,
          '4',
          14,
          const [],
          sprays,
          d(2026, 12, 25),
        ).resting,
        isTrue,
      );
      expect(
        insectGroupStatus(
          ref,
          '4',
          14,
          const [],
          sprays,
          d(2026, 12, 26),
        ).resting,
        isFalse,
      );
    });

    test('group 2 usable 0/3 in the current generation', () {
      final st = insectGroupStatus(ref, '2', 14, const [], sprays, today);
      expect(st.resting, isFalse);
      expect(st.used, 0);
      expect(st.limit, 3);
      expect(st.currentGeneration!.end, d(2026, 12, 11));
    });

    test('2 uses = usable 2/3; the 3rd use starts the rest', () {
      final two = sprays.take(2).toList();
      final st = insectGroupStatus(ref, '4', 14, const [], two, today);
      expect(st.resting, isFalse);
      expect(st.used, 2);
    });

    test('deleted sprays and non-counting items are ignored', () {
      final s = [
        ...sprays.take(2),
        spray(d(2026, 12, 7), ['imidacloprid'], deleted: true),
        SprayFact(
          sprayedOn: d(2026, 12, 8),
          items: const [
            SprayItemFact(aiIds: ['imidacloprid'], countsForRotation: false),
          ],
        ),
      ];
      expect(insectGroupStatus(ref, '4', 14, const [], s, today).used, 2);
    });

    test('mixture product counts every component group', () {
      final s = [
        spray(d(2026, 12, 1), ['thiamethoxam', 'lambda_cyhalothrin']),
      ];
      expect(insectGroupStatus(ref, '4', 14, const [], s, today).used, 1);
      expect(insectGroupStatus(ref, '3', 14, const [], s, today).used, 1);
    });
  });

  group('2.3 edge cases', () {
    final base = [
      spray(d(2026, 11, 28), ['imidacloprid']),
      spray(d(2026, 12, 2), ['imidacloprid']),
      spray(d(2026, 12, 7), ['imidacloprid']),
    ];

    test('new observation cutting a generation does not shorten the rest', () {
      // Seen on 15 Dec during the rest generation, and one seen on 10 Dec
      // (cuts generation 1 itself): rest stays until 25 Dec.
      for (final obsDay in [d(2026, 12, 15), d(2026, 12, 10)]) {
        final st = insectGroupStatus(
          ref,
          '4',
          14,
          [ObservationFact(genStartOn: obsDay)],
          base,
          d(2026, 12, 20),
        );
        expect(st.resting, isTrue, reason: '$obsDay');
        expect(st.rest!.until, d(2026, 12, 25), reason: '$obsDay');
      }
    });

    test('silence longer than one generation starts a new chain', () {
      final s = [
        ...base,
        spray(d(2026, 12, 26), ['imidacloprid']),
      ];
      final uses = toGroupUses(ref, s);
      final gens = generations(14, const [], uses, d(2026, 12, 27));
      expect(gens.last.start, d(2026, 12, 26));
      final st = insectGroupStatus(ref, '4', 14, const [], s, d(2026, 12, 27));
      expect(st.resting, isFalse);
      expect(st.used, 1);
    });

    test(
      'forcing the group in the rest generation counts, 3 more → rest again',
      () {
        final s = [
          ...base,
          spray(d(2026, 12, 13), ['imidacloprid']),
          spray(d(2026, 12, 17), ['imidacloprid']),
          spray(d(2026, 12, 21), ['imidacloprid']),
        ];
        final st = insectGroupStatus(
          ref,
          '4',
          14,
          const [],
          s,
          d(2026, 12, 22),
        );
        expect(st.resting, isTrue);
        expect(st.rest!.until, d(2027, 1, 8));
      },
    );

    test('generation and rest across the year end (Dec 2569 → Jan 2570)', () {
      final s = [
        spray(d(2026, 12, 20), ['fipronil']),
        spray(d(2026, 12, 24), ['fipronil']),
        spray(d(2026, 12, 28), ['fipronil']),
      ];
      final st = insectGroupStatus(ref, '2', 14, const [], s, d(2027, 1, 1));
      expect(st.currentGeneration!.start, d(2026, 12, 20));
      expect(st.currentGeneration!.end, d(2027, 1, 2));
      expect(st.rest!.until, d(2027, 1, 16));
      expect(st.rest!.freeOn, d(2027, 1, 17));
    });
  });

  group('once per generation (hexythiazox, propargite)', () {
    test('(ข) hexythiazox 4 Dec, mite seen 3 Dec → rest until 30 Dec', () {
      final st = insectGroupStatus(
        ref,
        '10',
        14,
        [ObservationFact(genStartOn: d(2026, 12, 3))],
        [
          spray(d(2026, 12, 4), ['hexythiazox']),
        ],
        d(2026, 12, 9),
      );
      expect(st.limit, 1);
      expect(st.resting, isTrue);
      expect(st.rest!.until, d(2026, 12, 30));
      expect(st.rest!.freeOn, d(2026, 12, 31));
    });

    test('(ข) propargite 4 Dec: also once per generation per the file', () {
      expect(ref.ai['propargite']!.oncePerGeneration, isTrue);
      final st = insectGroupStatus(
        ref,
        '12',
        14,
        [ObservationFact(genStartOn: d(2026, 12, 3))],
        [
          spray(d(2026, 12, 4), ['propargite']),
        ],
        d(2026, 12, 9),
      );
      // Design 2.7 screen still says "ใช้แล้ว 1/3" (written before Q37).
      expect(st.resting, isTrue);
      expect(st.limit, 1);
    });
  });

  group('365-day cap per active ingredient (hexythiazox max_per_year)', () {
    final cap = realRef().ai['hexythiazox']!.maxPerYear!;

    test('cap is read from the file', () => expect(cap, 2));

    test('2 uses within 365 days → resting until the oldest + 365', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 1, 10), ['hexythiazox']),
        spray(d(2026, 6, 1), ['hexythiazox']),
      ]);
      final s = aiYearStatus(ref, 'hexythiazox', d(2026, 12, 11), uses);
      expect(s.used, 2);
      expect(s.resting, isTrue);
      expect(s.freeOn, d(2027, 1, 10));
      expect(
        aiYearStatus(ref, 'hexythiazox', d(2027, 1, 9), uses).resting,
        isTrue,
      );
      expect(
        aiYearStatus(ref, 'hexythiazox', d(2027, 1, 10), uses).resting,
        isFalse,
      );
    });

    test('rolling window, not calendar year (no reset on 1 Jan)', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 12, 20), ['hexythiazox']),
        spray(d(2026, 12, 31), ['hexythiazox']),
      ]);
      expect(
        aiYearStatus(ref, 'hexythiazox', d(2027, 1, 1), uses).resting,
        isTrue,
      );
    });

    test('active ingredient without max_per_year is never capped', () {
      final uses = toGroupUses(ref, [
        for (var i = 0; i < 10; i++) spray(d(2026, 1, 1 + i), ['fipronil']),
      ]);
      final s = aiYearStatus(ref, 'fipronil', d(2026, 2, 1), uses);
      expect(s.cap, isNull);
      expect(s.resting, isFalse);
    });

    test('other group-10 sprays do not count (per ingredient, not group)', () {
      final uses = toGroupUses(ref, [
        spray(d(2026, 6, 1), ['hexythiazox']),
      ]);
      expect(aiYearStatus(ref, 'hexythiazox', d(2026, 12, 11), uses).used, 1);
    });
  });

  test('combineStatuses: resting for any target wins, latest free day', () {
    final s = [
      spray(d(2026, 11, 28), ['imidacloprid']),
      spray(d(2026, 12, 2), ['imidacloprid']),
      spray(d(2026, 12, 7), ['imidacloprid']),
    ];
    final a = insectGroupStatus(ref, '4', 14, const [], s, d(2026, 12, 9));
    final b = insectGroupStatus(ref, '4', 27, const [], s, d(2026, 12, 9));
    final c = combineStatuses([a, b]);
    expect(c.resting, isTrue);
    expect(c.rest!.until, b.rest!.until);
    expect(b.rest!.until.isAfter(a.rest!.until), isTrue);
  });
}
