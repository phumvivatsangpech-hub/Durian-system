import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart';
import 'package:material_ui/material_ui.dart';

import 'app.dart';
import 'data/firebase/firebase_backend.dart';
import 'data/local/local_backend.dart';
import 'data/repositories.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(SprayBookApp(backend: await _pickBackend()));
}

/// Firebase when android/app/google-services.json was present at build time,
/// otherwise the in-memory stand-in (debug/profile only). Force the stand-in
/// with: flutter run --dart-define=LOCAL_BACKEND=true
Future<Backend> _pickBackend() async {
  const forceLocal = bool.fromEnvironment('LOCAL_BACKEND');
  if (forceLocal) return createLocalBackend();
  try {
    await Firebase.initializeApp();
    return createFirebaseBackend();
  } catch (e) {
    // A release APK must never silently keep records only in memory.
    if (kReleaseMode) rethrow;
    debugPrint('Firebase not configured, using local stand-in: $e');
    return createLocalBackend();
  }
}
