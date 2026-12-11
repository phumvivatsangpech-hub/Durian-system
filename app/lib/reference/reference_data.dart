import 'dart:convert';

import 'package:flutter/foundation.dart' show compute;
import 'package:flutter/services.dart' show AssetBundle;

/// Read-only reference data built from data/*.csv by tool/build_reference.py
/// (design doc section 1.2). Loaded once at start-up, kept in memory.
///
/// Agricultural values come only from that file; the app never fills gaps.
class ReferenceData {
  ReferenceData._(this.meta, this._tables);

  static const String assetPath = 'assets/reference.json';

  /// The schema version this code understands. Bump together with
  /// tool/build_reference.py when the JSON shape changes.
  static const int supportedSchemaVersion = 1;

  /// Tables the app relies on. A missing table means a broken build of the
  /// JSON, so loading fails loudly instead of showing empty screens.
  static const List<String> requiredTables = [
    'active_ingredient',
    'moa_group',
    'product',
    'pest',
    'pest_window',
    'pest_stage_offset',
    'visual_group',
    'recommendation',
    'disease_rule',
    'tank_mix_warning',
    'pest_identification',
    'pest_image',
    'source',
    'rotation_sequence',
    'spray_interval',
    'pest_non_chem',
  ];

  final ReferenceMeta meta;
  final Map<String, List<Map<String, dynamic>>> _tables;

  /// Raw rows of one table. Typed accessors below wrap the tables phase 0 uses;
  /// later phases add their own.
  List<Map<String, dynamic>> table(String name) {
    final rows = _tables[name];
    if (rows == null) throw ArgumentError.value(name, 'name', 'unknown table');
    return rows;
  }

  late final List<ActiveIngredient> activeIngredients = List.unmodifiable(
    table('active_ingredient').map(ActiveIngredient.fromJson),
  );

  late final Map<String, ActiveIngredient> activeIngredientById = {
    for (final a in activeIngredients) a.id: a,
  };

  late final List<PestStageOffset> pestStageOffsets = List.unmodifiable(
    table('pest_stage_offset').map(PestStageOffset.fromJson),
  );

  /// Parses an already-decoded JSON object. Throws [ReferenceFormatException].
  factory ReferenceData.fromJson(Object? json) {
    if (json is! Map<String, dynamic>) {
      throw const ReferenceFormatException('root is not an object');
    }
    final metaJson = json['ref_meta'];
    if (metaJson is! Map<String, dynamic>) {
      throw const ReferenceFormatException('ref_meta missing');
    }
    final meta = ReferenceMeta.fromJson(metaJson);
    if (meta.schemaVersion != supportedSchemaVersion) {
      throw ReferenceFormatException(
        'schema_version ${meta.schemaVersion} not supported '
        '(expected $supportedSchemaVersion)',
      );
    }
    final tables = <String, List<Map<String, dynamic>>>{};
    for (final name in requiredTables) {
      final rows = json[name];
      if (rows is! List) {
        throw ReferenceFormatException('table "$name" missing');
      }
      tables[name] = List.unmodifiable(rows.cast<Map<String, dynamic>>());
    }
    return ReferenceData._(meta, Map.unmodifiable(tables));
  }

  /// Decodes JSON text. Runs on a background isolate in the app so a
  /// low-end phone does not stutter while parsing (~0.5 MB).
  static ReferenceData parse(String text) =>
      ReferenceData.fromJson(jsonDecode(text));

  static Future<ReferenceData> load(AssetBundle bundle) async {
    final text = await bundle.loadString(assetPath);
    return compute(parse, text);
  }
}

class ReferenceMeta {
  const ReferenceMeta({
    required this.schemaVersion,
    required this.refVersion,
    required this.builtAt,
  });

  factory ReferenceMeta.fromJson(Map<String, dynamic> j) {
    final schema = j['schema_version'];
    final version = j['ref_version'];
    if (schema is! int || version is! String || version.isEmpty) {
      throw const ReferenceFormatException('ref_meta incomplete');
    }
    return ReferenceMeta(
      schemaVersion: schema,
      refVersion: version,
      builtAt: DateTime.tryParse((j['built_at'] as String?) ?? ''),
    );
  }

  final int schemaVersion;

  /// Saved into every spray record (design doc 1.1 item 3).
  final String refVersion;
  final DateTime? builtAt;
}

class ActiveIngredient {
  const ActiveIngredient({
    required this.id,
    required this.nameTh,
    required this.type,
    required this.moaSystem,
    required this.moaGroupCode,
    required this.thaiStatus,
    required this.oncePerGeneration,
    required this.rainfastHours,
    required this.beeToxicity,
    required this.beeVerified,
    required this.maxPerYear,
    required this.sourceIds,
  });

  factory ActiveIngredient.fromJson(Map<String, dynamic> j) => ActiveIngredient(
    id: j['id'] as String,
    nameTh: j['name_th'] as String,
    type: j['type'] as String?,
    moaSystem: j['moa_system'] as String?,
    moaGroupCode: j['moa_group_code'] as String?,
    thaiStatus: j['thai_status'] as String?,
    oncePerGeneration: (j['once_per_generation'] as bool?) ?? false,
    rainfastHours: (j['rainfast_hours'] as num?)?.toInt(),
    beeToxicity: j['bee_toxicity'] as String?,
    beeVerified: (j['bee_verified'] as bool?) ?? false,
    maxPerYear: (j['max_per_year'] as num?)?.toInt(),
    sourceIds: List<String>.from((j['source_ids'] as List?) ?? const []),
  );

  final String id;
  final String nameTh;
  final String? type;
  final String? moaSystem;
  final String? moaGroupCode;
  final String? thaiStatus;
  final bool oncePerGeneration;

  /// null = no value in the file; the weather rule default applies later.
  final int? rainfastHours;

  /// 'high' | 'moderate' | 'low' | null, read as-is from the file.
  final String? beeToxicity;
  final bool beeVerified;

  /// null = no yearly cap.
  final int? maxPerYear;
  final List<String> sourceIds;
}

class PestStageOffset {
  const PestStageOffset({
    required this.pestId,
    required this.stage,
    required this.daysFromGenStart,
    required this.stageDescTh,
  });

  factory PestStageOffset.fromJson(Map<String, dynamic> j) => PestStageOffset(
    pestId: j['pest_id'] as String,
    stage: j['stage'] as String,
    daysFromGenStart: (j['days_from_gen_start'] as num?)?.toInt(),
    stageDescTh: j['stage_desc_th'] as String?,
  );

  final String pestId;
  final String stage;

  /// null = "count a full generation from the day seen". Never treat as 0.
  final int? daysFromGenStart;
  final String? stageDescTh;
}

class ReferenceFormatException implements Exception {
  const ReferenceFormatException(this.message);

  final String message;

  @override
  String toString() => 'ReferenceFormatException: $message';
}
