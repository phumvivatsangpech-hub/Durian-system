import 'dart:convert';
import 'dart:io';

import 'package:spraybook/logic/logic.dart';
import 'package:spraybook/reference/reference_data.dart';

/// Calendar day (UTC midnight). Buddhist year 2569 = 2026.
DateTime d(int y, int m, int day) => DateTime.utc(y, m, day);

LogicRef? _real;

/// The real reference built from data/*.csv. Tests read values from it so
/// they follow the data; expected dates in the design doc are checked
/// against it, never typed into the app.
LogicRef realRef() => _real ??= LogicRef.fromReference(
  ReferenceData.fromJson(
    jsonDecode(File('assets/reference.json').readAsStringSync()),
  ),
);

Map<String, dynamic> rawReference() =>
    jsonDecode(File('assets/reference.json').readAsStringSync())
        as Map<String, dynamic>;

SprayFact spray(
  DateTime on,
  List<String> ais, {
  List<String> pests = const [],
  List<String> groups = const [],
  bool deleted = false,
}) => SprayFact(
  sprayedOn: on,
  items: [SprayItemFact(aiIds: ais)],
  targetPestIds: pests,
  targetVisualGroups: groups,
  deleted: deleted,
);

ActiveIngredient testAi(
  String id,
  String system,
  String group, {
  bool once = false,
  String? bee,
  bool beeVerified = true,
  int? maxPerYear,
  String thaiStatus = 'ใช้ได้',
}) => ActiveIngredient(
  id: id,
  nameTh: id,
  type: null,
  moaSystem: system,
  moaGroupCode: group,
  thaiStatus: thaiStatus,
  oncePerGeneration: once,
  rainfastHours: null,
  beeToxicity: bee,
  beeVerified: beeVerified,
  maxPerYear: maxPerYear,
  sourceIds: const [],
);

/// Made-up reference for design 2.8's unit test: groups A, B, C (not real
/// group numbers), one insect "p1" in visual group "G1" with W = [w].
/// No spray interval rows, so the plan uses the no-interval assumption.
LogicRef synthRef({
  List<String> sequence = const ['A', 'B', 'C'],
  int w = 14,
  List<ActiveIngredient> extraAis = const [],
  List<SprayIntervalRow> intervals = const [],
}) => LogicRef(
  activeIngredients: [
    testAi('a', MoaSystem.irac, 'A'),
    testAi('b', MoaSystem.irac, 'B'),
    testAi('c', MoaSystem.irac, 'C'),
    ...extraAis,
  ],
  pests: const [
    PestInfo(id: 'p1', type: PestType.insect, nameTh: 'p1', visualGroup: 'G1'),
  ],
  pestWindows: [PestWindow(pestId: 'p1', windowDays: w, isEstimate: false)],
  stageOffsets: const [],
  visualGroups: [
    VisualGroupInfo(
      name: 'G1',
      type: PestType.insect,
      windowDays: w,
      windowPestId: 'p1',
      isEstimate: false,
      pestIds: const ['p1'],
    ),
  ],
  rotationSteps: [
    for (var i = 0; i < sequence.length; i++)
      RotationStep(
        targetType: 'pest_group',
        targetId: 'G1',
        step: i + 1,
        role: RotationStep.roleRotation,
        moaGroupCode: sequence[i],
        aiOptions: [
          [sequence[i].toLowerCase()],
        ],
        basisPestIds: const ['p1'],
      ),
  ],
  sprayIntervals: intervals,
  diseaseRules: const [],
);
