import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart' show rootBundle;
import 'package:flutter_test/flutter_test.dart';
import 'package:spraybook/reference/reference_data.dart';

/// Checks that assets/reference.json (built by tool/build_reference.py) loads
/// through dart:convert and keeps the meanings the design doc relies on.
/// Expected values are compared with the raw JSON, not typed in by hand,
/// except where design doc section 5 "0 ฐาน" names them explicitly.
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  late Map<String, dynamic> raw;
  late ReferenceData ref;

  setUpAll(() {
    raw = jsonDecode(
      File('assets/reference.json').readAsStringSync(),
    ) as Map<String, dynamic>;
    ref = ReferenceData.fromJson(raw);
  });

  test('loads through the asset bundle like the app does', () async {
    final loaded = await ReferenceData.load(rootBundle);
    expect(loaded.meta.refVersion, ref.meta.refVersion);
    expect(loaded.activeIngredients.length, ref.activeIngredients.length);
  });

  test('ref_meta is read', () {
    expect(ref.meta.schemaVersion, ReferenceData.supportedSchemaVersion);
    expect(ref.meta.refVersion, isNotEmpty);
    expect(ref.meta.refVersion, raw['ref_meta']['ref_version']);
    expect(ref.meta.builtAt, isNotNull);
  });

  test(
    'every required table is present with the same row count as the file',
    () {
      for (final name in ReferenceData.requiredTables) {
        expect(
          ref.table(name).length,
          (raw[name] as List).length,
          reason: name,
        );
        expect(ref.table(name), isNotEmpty, reason: name);
      }
    },
  );

  test('active ingredients parse and keep ids unique', () {
    expect(
      ref.activeIngredients.length,
      (raw['active_ingredient'] as List).length,
    );
    expect(ref.activeIngredientById.length, ref.activeIngredients.length);
  });

  test(
    'once_per_generation is hexythiazox and propargite (design doc 5, Q37)',
    () {
      final once = ref.activeIngredients
          .where((a) => a.oncePerGeneration)
          .map((a) => a.id)
          .toSet();
      expect(once, {'hexythiazox', 'propargite'});
    },
  );

  test('bee_toxicity only high / moderate / low / null (Q43)', () {
    for (final a in ref.activeIngredients) {
      expect(
        a.beeToxicity,
        anyOf(isNull, 'high', 'moderate', 'low'),
        reason: a.id,
      );
    }
  });

  test('blank days_from_gen_start stays null, never 0', () {
    final rawRows = (raw['pest_stage_offset'] as List)
        .cast<Map<String, dynamic>>();
    final rawNulls = rawRows
        .where((r) => r['days_from_gen_start'] == null)
        .length;
    expect(rawNulls, greaterThan(0), reason: 'file has blank stage offsets');
    final parsedNulls = ref.pestStageOffsets
        .where((s) => s.daysFromGenStart == null)
        .length;
    expect(parsedNulls, rawNulls);
    for (var i = 0; i < rawRows.length; i++) {
      expect(
        ref.pestStageOffsets[i].daysFromGenStart,
        rawRows[i]['days_from_gen_start'],
      );
    }
  });

  test('missing table is rejected', () {
    final broken = Map<String, dynamic>.of(raw)..remove('spray_interval');
    expect(
      () => ReferenceData.fromJson(broken),
      throwsA(isA<ReferenceFormatException>()),
    );
  });

  test('unknown schema version is rejected', () {
    final broken = Map<String, dynamic>.of(raw)
      ..['ref_meta'] = {
        ...raw['ref_meta'] as Map<String, dynamic>,
        'schema_version': 99,
      };
    expect(
      () => ReferenceData.fromJson(broken),
      throwsA(isA<ReferenceFormatException>()),
    );
  });

  test('non-object JSON is rejected', () {
    expect(
      () => ReferenceData.parse('[]'),
      throwsA(isA<ReferenceFormatException>()),
    );
  });
}
