import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';

import '../models.dart';
import '../repositories.dart';

/// Real backend. Used only when Firebase.initializeApp() succeeded, i.e. the
/// owner has placed android/app/google-services.json (see lib/main.dart).
///
/// NOT YET RUN against a real Firebase project (no google-services.json on
/// 11 Dec 2569). Compiles and passes analysis only.
Backend createFirebaseBackend() {
  final db = FirebaseFirestore.instance;
  // Offline cache: every write lands on the phone first, Firestore uploads it
  // when signal returns (design doc 1.1 item 2). Unlimited so nothing is evicted.
  db.settings = const Settings(
    persistenceEnabled: true,
    cacheSizeBytes: Settings.CACHE_SIZE_UNLIMITED,
  );
  return Backend(
    auth: FirebaseAuthRepository(FirebaseAuth.instance),
    farms: FirestoreFarmRepository(db),
    isLocalStandIn: false,
  );
}

class FirebaseAuthRepository implements AuthRepository {
  FirebaseAuthRepository(this._auth);

  final FirebaseAuth _auth;

  static AppUser? _map(User? u) => u == null
      ? null
      : AppUser(uid: u.uid, displayName: u.displayName, email: u.email);

  @override
  AppUser? get currentUser => _map(_auth.currentUser);

  @override
  Stream<AppUser?> userChanges() => _auth.authStateChanges().map(_map);

  @override
  Future<AppUser> signInWithGoogle() async {
    // Design doc section 4: signInWithProvider first; google_sign_in only if
    // this path has problems on the real phone.
    final cred = await _auth.signInWithProvider(GoogleAuthProvider());
    return _map(cred.user)!;
  }

  @override
  Future<void> signOut() => _auth.signOut();
}

class FirestoreFarmRepository implements FarmRepository {
  FirestoreFarmRepository(this._db);

  final FirebaseFirestore _db;

  CollectionReference<Map<String, dynamic>> get _farms =>
      _db.collection('farms');
  DocumentReference<Map<String, dynamic>> _user(String uid) =>
      _db.collection('users').doc(uid);

  static Farm _fromDoc(DocumentSnapshot<Map<String, dynamic>> doc) {
    final d = doc.data()!;
    return Farm(
      id: doc.id,
      name: (d['name'] as String?) ?? '',
      memberUids: List<String>.from((d['member_uids'] as List?) ?? const []),
      cautionAckAt: (d['caution_ack_at'] as Timestamp?)?.toDate(),
      createdAt: (d['created_at'] as Timestamp?)?.toDate(),
    );
  }

  @override
  Future<Farm?> findFarmForUser(String uid) async {
    final userDoc = await _user(uid).get();
    final lastFarmId = userDoc.data()?['last_farm_id'] as String?;
    if (lastFarmId != null) {
      final farmDoc = await _farms.doc(lastFarmId).get();
      if (farmDoc.exists) return _fromDoc(farmDoc);
    }
    // The rules only allow reading farms where uid is a member, so the query
    // must carry the same condition.
    final q = await _farms
        .where('member_uids', arrayContains: uid)
        .limit(1)
        .get();
    if (q.docs.isEmpty) return null;
    return _fromDoc(q.docs.first);
  }

  @override
  Stream<Farm?> watchFarm(String farmId) =>
      _farms.doc(farmId).snapshots().map((s) => s.exists ? _fromDoc(s) : null);

  @override
  Future<Farm> createFarm({
    required String uid,
    required String name,
    DateTime? cautionAckAt,
  }) async {
    final ref = _farms.doc();
    final now = FieldValue.serverTimestamp();
    final batch = _db.batch()
      ..set(ref, {
        'name': name,
        'member_uids': [uid],
        'roles': {uid: 'owner'},
        'location': null,
        'location_confirmed_at': null,
        'caution_ack_at': cautionAckAt == null
            ? null
            : Timestamp.fromDate(cautionAckAt),
        'created_at': now,
        'updated_at': now,
      })
      ..set(_user(uid), {
        'last_farm_id': ref.id,
        'created_at': now,
      }, SetOptions(merge: true));
    // Do not await the server: offline, the write is queued locally and the
    // future would only complete once signal returns.
    batch.commit().ignore();
    return Farm(
      id: ref.id,
      name: name,
      memberUids: [uid],
      cautionAckAt: cautionAckAt,
      createdAt: DateTime.now(),
    );
  }

  @override
  Future<void> acknowledgeCaution(String farmId) async {
    _farms.doc(farmId).update({
      'caution_ack_at': FieldValue.serverTimestamp(),
      'updated_at': FieldValue.serverTimestamp(),
    }).ignore();
  }
}
