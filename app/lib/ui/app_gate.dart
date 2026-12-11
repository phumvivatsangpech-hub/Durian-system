import 'dart:async';

import 'package:material_ui/material_ui.dart';

import '../data/models.dart';
import 'app_scope.dart';
import 'screens/caution_screen.dart';
import 'screens/farm_setup_screen.dart';
import 'screens/home_shell.dart';
import 'screens/sign_in_screen.dart';

/// Decides the first screen: S0 sign-in → S0x caution (once) → S1 farm name →
/// home. An account that already has an acknowledged farm goes straight home.
class AppGate extends StatelessWidget {
  const AppGate({super.key});

  @override
  Widget build(BuildContext context) {
    final auth = AppScope.of(context).backend.auth;
    return StreamBuilder<AppUser?>(
      stream: auth.userChanges(),
      initialData: auth.currentUser,
      builder: (context, snap) {
        final user = snap.data;
        if (user == null) return const SignInScreen();
        return _FarmGate(key: ValueKey(user.uid), user: user);
      },
    );
  }
}

class _FarmGate extends StatefulWidget {
  const _FarmGate({super.key, required this.user});

  final AppUser user;

  @override
  State<_FarmGate> createState() => _FarmGateState();
}

class _FarmGateState extends State<_FarmGate> {
  bool _loading = true;
  Farm? _farm;
  StreamSubscription<Farm?>? _sub;

  /// S0x pressed before the farm exists; saved into the new farm document.
  DateTime? _ackBeforeFarm;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_loading && _sub == null) _load();
  }

  Future<void> _load() async {
    final farms = AppScope.of(context).backend.farms;
    Farm? farm;
    try {
      farm = await farms.findFarmForUser(widget.user.uid);
    } catch (e) {
      debugPrint('findFarmForUser failed: $e');
    }
    if (!mounted) return;
    setState(() {
      _loading = false;
      _farm = farm;
    });
    if (farm != null) _watch(farm.id);
  }

  void _watch(String farmId) {
    _sub?.cancel();
    _sub = AppScope.of(context).backend.farms.watchFarm(farmId).listen((f) {
      if (f != null && mounted) setState(() => _farm = f);
    });
  }

  Future<void> _createFarm(String name) async {
    final farms = AppScope.of(context).backend.farms;
    final farm = await farms.createFarm(
      uid: widget.user.uid,
      name: name,
      cautionAckAt: _ackBeforeFarm ?? DateTime.now(),
    );
    if (!mounted) return;
    setState(() => _farm = farm);
    _watch(farm.id);
  }

  void _signOut() => AppScope.of(context).backend.auth.signOut();

  @override
  void dispose() {
    _sub?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    if (_loading) {
      return const Scaffold(body: Center(child: CircularProgressIndicator()));
    }
    final farm = _farm;
    if (farm == null) {
      if (_ackBeforeFarm == null) {
        return CautionScreen(
          onAcknowledge: () => setState(() => _ackBeforeFarm = DateTime.now()),
          onBack: _signOut,
        );
      }
      return FarmSetupScreen(onCreate: _createFarm, onBack: _signOut);
    }
    if (farm.cautionAckAt == null) {
      return CautionScreen(
        onBack: _signOut,
        onAcknowledge: () {
          AppScope.of(context).backend.farms.acknowledgeCaution(farm.id);
          setState(() => _farm = farm.copyWith(cautionAckAt: DateTime.now()));
        },
      );
    }
    return HomeShell(farm: farm);
  }
}
