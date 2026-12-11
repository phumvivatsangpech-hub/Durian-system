import 'dart:async';

import '../models.dart';
import '../repositories.dart';

/// In-memory stand-in for Firebase, used while android/app/google-services.json
/// is missing (and in tests). Data lives only while the app process lives.
Backend createLocalBackend() {
  final auth = LocalAuthRepository();
  return Backend(
    auth: auth,
    farms: LocalFarmRepository(),
    isLocalStandIn: true,
  );
}

class LocalAuthRepository implements AuthRepository {
  /// Fixed test account; contains no personal data.
  static const AppUser testUser = AppUser(uid: 'local-test-user');

  final _controller = StreamController<AppUser?>.broadcast();
  AppUser? _user;

  @override
  AppUser? get currentUser => _user;

  @override
  Stream<AppUser?> userChanges() async* {
    yield _user;
    yield* _controller.stream;
  }

  @override
  Future<AppUser> signInWithGoogle() async {
    _user = testUser;
    _controller.add(_user);
    return testUser;
  }

  @override
  Future<void> signOut() async {
    _user = null;
    _controller.add(null);
  }
}

class LocalFarmRepository implements FarmRepository {
  final Map<String, Farm> _farms = {};
  final Map<String, String> _lastFarmByUid = {};
  final _changes = StreamController<String>.broadcast();
  int _nextId = 1;

  @override
  Future<Farm?> findFarmForUser(String uid) async {
    final last = _lastFarmByUid[uid];
    if (last != null && _farms[last] != null) return _farms[last];
    for (final farm in _farms.values) {
      if (farm.memberUids.contains(uid)) return farm;
    }
    return null;
  }

  @override
  Stream<Farm?> watchFarm(String farmId) async* {
    yield _farms[farmId];
    yield* _changes.stream.where((id) => id == farmId).map((id) => _farms[id]);
  }

  @override
  Future<Farm> createFarm({
    required String uid,
    required String name,
    DateTime? cautionAckAt,
  }) async {
    final farm = Farm(
      id: 'local-farm-${_nextId++}',
      name: name,
      memberUids: [uid],
      cautionAckAt: cautionAckAt,
      createdAt: DateTime.now(),
    );
    _farms[farm.id] = farm;
    _lastFarmByUid[uid] = farm.id;
    _changes.add(farm.id);
    return farm;
  }

  @override
  Future<void> acknowledgeCaution(String farmId) async {
    final farm = _farms[farmId];
    if (farm == null) return;
    _farms[farmId] = farm.copyWith(cautionAckAt: DateTime.now());
    _changes.add(farmId);
  }
}
