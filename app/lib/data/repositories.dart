import 'models.dart';

/// Sign-in. Implemented by Firebase Auth (lib/data/firebase/) and by a local
/// stand-in (lib/data/local/) used until google-services.json is in place.
abstract class AuthRepository {
  /// Emits the current user immediately, then on every sign-in / sign-out.
  Stream<AppUser?> userChanges();

  AppUser? get currentUser;

  Future<AppUser> signInWithGoogle();

  Future<void> signOut();
}

/// Farm documents (`farms/{farmId}` and `users/{uid}.last_farm_id`).
abstract class FarmRepository {
  /// The farm this user belongs to, or null when the account has no farm yet.
  Future<Farm?> findFarmForUser(String uid);

  /// Live updates of one farm (name changes, S0x acknowledgement).
  Stream<Farm?> watchFarm(String farmId);

  /// Creates a farm with [uid] as its only member (version 1: one user, one farm).
  Future<Farm> createFarm({
    required String uid,
    required String name,
    DateTime? cautionAckAt,
  });

  Future<void> acknowledgeCaution(String farmId);
}

/// Everything the UI needs from the data layer, picked once at start-up.
class Backend {
  const Backend({
    required this.auth,
    required this.farms,
    required this.isLocalStandIn,
  });

  final AuthRepository auth;
  final FarmRepository farms;

  /// true = local stand-in (no Firebase). The UI shows a banner so test data
  /// is never mistaken for real records.
  final bool isLocalStandIn;
}
