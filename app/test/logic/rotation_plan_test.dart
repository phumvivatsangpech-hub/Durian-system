import 'package:flutter_test/flutter_test.dart';
import 'package:spraybook/logic/logic.dart';

import 'helpers.dart';

/// Design doc 2.8 (groups per generation) and 2.9 (plan dates, Q26, Q32).
void main() {
  List<String?> groupsOf(InsectPlan p) => [
    for (final g in p.generations) g.group,
  ];
  List<(DateTime, String?)> days(InsectPlan p) => [
    for (final s in p.sprays) (s.date, s.group),
  ];

  group('2.8 made-up sequence A B C, no interval (assumption applies)', () {
    final sprays = [
      spray(d(2026, 11, 28), ['a']),
      spray(d(2026, 12, 2), ['a']),
      spray(d(2026, 12, 7), ['a']),
    ];
    const t = PestTarget(type: PestType.insect, visualGroup: 'G1');

    test('A full → B, then C (A resting + B assumed), then A again', () {
      final p = rotationPlan(
        synthRef(),
        t,
        sprays: sprays,
        today: d(2026, 12, 9),
        horizonGenerations: 3,
      ).insect!;
      expect(p.interval.basis, IntervalBasis.none);
      expect(groupsOf(p), ['B', 'C', 'A']);
      expect(p.generations[0].generation.start, d(2026, 11, 28));
      expect(p.generations[1].generation.start, d(2026, 12, 12));
      expect(p.generations[1].generation.end, d(2026, 12, 25));
      expect(p.generations[2].generation.start, d(2026, 12, 26));
      expect(p.generations[2].generation.end, d(2027, 1, 8));
      expect(p.generations[1].banned, containsAll(['A', 'B']));
      expect(p.sprays, isEmpty, reason: 'no interval → no dates');
      expect(p.rest['A']!.single.until, d(2026, 12, 25));
    });

    test('single group [A]: no recommendation for 2 generations, then A', () {
      final r = rotationPlan(
        synthRef(sequence: ['A']),
        t,
        sprays: sprays,
        today: d(2026, 12, 9),
        horizonGenerations: 3,
      );
      expect(r.sequence.singleGroup, isTrue);
      expect(groupsOf(r.insect!), [null, null, 'A']);
    });

    test('horizon 2 gives the first two generations unchanged', () {
      final p = rotationPlan(
        synthRef(),
        t,
        sprays: sprays,
        today: d(2026, 12, 9),
        horizonGenerations: 2,
      ).insect!;
      expect(groupsOf(p), ['B', 'C']);
    });

    test('no chain yet → current generation assumed from today', () {
      final p = rotationPlan(
        synthRef(),
        t,
        sprays: const [],
        today: d(2026, 12, 9),
      ).insect!;
      expect(p.generations.first.generation.assumed, isTrue);
      expect(p.generations.first.generation.start, d(2026, 12, 9));
      expect(groupsOf(p), ['A', 'B']);
    });

    test('group used but not full in current generation is kept', () {
      final p = rotationPlan(
        synthRef(),
        t,
        sprays: [
          spray(d(2026, 12, 5), ['b']),
        ],
        today: d(2026, 12, 9),
      ).insect!;
      expect(p.generations.first.group, 'B');
      expect(p.generations.first.usedActual, {'B': 1});
    });
  });

  group('thrips with real data (mockup S11: 4 → 2 → 4)', () {
    final ref = realRef();
    const t = PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยไฟ');
    final sprays = [
      for (final day in [d(2026, 11, 28), d(2026, 12, 2), d(2026, 12, 7)])
        spray(day, ['imidacloprid'], groups: ['เพลี้ยไฟ']),
    ];

    test('3 generations: 14, 21 Dec group 2; 28 Dec, 4 Jan group 4', () {
      final r = rotationPlan(
        ref,
        t,
        sprays: sprays,
        today: d(2026, 12, 9),
        horizonGenerations: 3,
      );
      final p = r.insect!;
      expect(p.interval.days, 7);
      expect(groupsOf(p), ['2', '2', '4']);
      expect(p.generations[0].sprays, isEmpty, reason: 'no day in 28/11–11/12');
      expect(days(p), [
        (d(2026, 12, 14), '2'),
        (d(2026, 12, 21), '2'),
        (d(2026, 12, 28), '4'),
        (d(2027, 1, 4), '4'),
      ]);
      expect(p.generations[1].banned, contains('4'));
      expect(p.generations[0].usedActual, {'4': 3});
      expect(r.sequence.near, isTrue);
    });

    test('round 1 horizon (2, counting the current one) stops at 25 Dec', () {
      final p = rotationPlan(
        ref,
        t,
        sprays: sprays,
        today: d(2026, 12, 9),
      ).insect!;
      expect(kHorizonGenerations, 2);
      expect(days(p), [(d(2026, 12, 14), '2'), (d(2026, 12, 21), '2')]);
    });
  });

  group('red mite with real data (12 → 10 → 19)', () {
    final ref = realRef();
    const t = PestTarget(type: PestType.mite);

    test('seen 3 Dec, no sprays, today 9 Dec, interval 5', () {
      final r = rotationPlan(
        ref,
        t,
        sprays: const [],
        observations: [ObservationFact(genStartOn: d(2026, 12, 3))],
        today: d(2026, 12, 9),
      );
      expect(r.sequence.groups, ['12', '10', '19']);
      final p = r.insect!;
      expect(p.interval.days, 5);
      expect(p.generations[0].generation.end, d(2026, 12, 16));
      // propargite and hexythiazox are both once per generation in the file,
      // so the 2nd day of generation 1 is switched to 10, and both rest in
      // generation 2, which takes 19 (n = 2), leaving the 3rd day empty.
      expect(days(p), [
        (d(2026, 12, 9), '12'),
        (d(2026, 12, 14), '10'),
        (d(2026, 12, 19), '19'),
        (d(2026, 12, 24), '19'),
        (d(2026, 12, 29), null),
      ]);
      expect(p.sprays[1].forcedSwitch, isTrue);
      expect(groupsOf(p), ['12', '19']);
      expect(p.generations[1].banned, containsAll(['12', '10']));
    });

    test('hexythiazox at its 365-day cap is skipped by the plan', () {
      final r = rotationPlan(
        ref,
        t,
        sprays: [
          spray(d(2026, 3, 1), ['hexythiazox']),
          spray(d(2026, 8, 1), ['hexythiazox']),
        ],
        observations: [ObservationFact(genStartOn: d(2026, 12, 3))],
        today: d(2026, 12, 9),
      );
      final groups = [for (final s in r.insect!.sprays) s.group];
      expect(groups, isNot(contains('10')));
      expect(groups.first, '12');
      expect(groups[1], '19', reason: '10 skipped, next step 19');
    });
  });

  group('seed borer: interval 7 < life cycle 10 → 4th day switches (Q26)', () {
    test('3 days group 3, then group 1 in the same generation', () {
      final ref = realRef();
      const t = PestTarget(type: PestType.insect, visualGroup: 'หนอนเจาะเมล็ด');
      final p = rotationPlan(
        ref,
        t,
        sprays: const [],
        today: d(2026, 12, 9),
      ).insect!;
      expect(p.window.days, 30);
      expect(p.window.isEstimate, isTrue);
      final g0 = p.generations[0].sprays;
      expect([for (final s in g0) s.group], ['3', '3', '3', '1', '1']);
      expect(g0[3].date, d(2026, 12, 30));
      expect(g0[3].forcedSwitch, isTrue);
      // The switched-in group leads the next generation; 3 rests there.
      expect(p.generations[1].group, '1');
      expect(p.generations[1].banned, contains('3'));
      for (final g in p.generations) {
        final counts = <String, int>{};
        for (final s in g.sprays) {
          if (s.group != null) counts[s.group!] = (counts[s.group!] ?? 0) + 1;
        }
        expect(counts.values.every((n) => n <= 3), isTrue);
      }
    });
  });

  group('diseases', () {
    final ref = realRef();

    test('powdery mildew: sulfur first, every 7 days, alternating', () {
      final r = rotationPlan(
        ref,
        const PestTarget(type: PestType.disease, pestId: 'powdery_mildew'),
        sprays: const [],
        today: d(2026, 12, 9),
      );
      final p = r.disease!;
      expect(p.interval.days, 7);
      expect([for (final i in p.items) i.group], ['M 02', '1', 'M 02']);
      expect(
        [for (final i in p.items) i.date],
        [d(2026, 12, 9), d(2026, 12, 16), d(2026, 12, 23)],
      );
    });

    test('max_consecutive = 1 group is never suggested twice in a row', () {
      final r = rotationPlan(
        ref,
        const PestTarget(type: PestType.disease, pestId: 'phomopsis_leaf_spot'),
        sprays: const [],
        today: d(2026, 12, 9),
      );
      expect(r.sequence.singleGroup, isTrue);
      final p = r.disease!;
      expect(p.interval.basis, IntervalBasis.none);
      expect([for (final i in p.items) i.group], ['1', null, null]);
      expect(p.items.every((i) => i.date == null), isTrue);
    });

    test('after a benomyl spray the next suggestion is another group', () {
      final r = rotationPlan(
        ref,
        const PestTarget(type: PestType.disease, pestId: 'powdery_mildew'),
        sprays: [
          spray(d(2026, 12, 5), ['benomyl'], pests: ['powdery_mildew']),
        ],
        today: d(2026, 12, 9),
      );
      final p = r.disease!;
      expect(p.items.first.group, 'M 02');
      // Last fungicide spray 5 Dec + 7 days (sulfur step) = 12 Dec.
      expect(p.items.first.date, d(2026, 12, 12));
    });

    test('root/foot rot is a calendar task, not a plan', () {
      final r = rotationPlan(
        ref,
        const PestTarget(
          type: PestType.disease,
          pestId: 'phytophthora_root_foot_rot',
        ),
        sprays: const [],
        today: d(2026, 12, 9),
      );
      expect(r.sequence.kind, SequenceKind.calendarOnly);
    });
  });

  test('group without a sequence → no chemical advice', () {
    final r = rotationPlan(
      realRef(),
      const PestTarget(type: PestType.insect, visualGroup: 'เพลี้ยอ่อน'),
      sprays: const [],
      today: d(2026, 12, 9),
    );
    expect(r.sequence.kind, SequenceKind.noChemicalAdvice);
    expect(r.insect, isNull);
  });

  test('type "แมลง" alone has many groups → user must pick', () {
    final r = rotationPlan(
      realRef(),
      const PestTarget(type: PestType.insect),
      sprays: const [],
      today: d(2026, 12, 9),
    );
    expect(r.sequence.kind, SequenceKind.needGroupChoice);
  });

  test('a species outside basis_pest_ids gets the "near" label', () {
    final s = rotationSequenceFor(
      realRef(),
      const PestTarget(pestId: 'coconut_scale'),
    );
    expect(s.kind, SequenceKind.steps);
    expect(s.near, isTrue);
  });
}
