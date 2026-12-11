import 'package:material_ui/material_ui.dart';

import '../../l10n/gen/app_localizations.dart';
import '../app_scope.dart';
import '../theme.dart';
import '../widgets/content_width.dart';
import '../widgets/local_mode_banner.dart';

/// S0 เข้าสู่ระบบ. Signed-in state is remembered by the backend, so this
/// screen appears only on first use or after "ออกจากระบบ".
class SignInScreen extends StatefulWidget {
  const SignInScreen({super.key});

  @override
  State<SignInScreen> createState() => _SignInScreenState();
}

class _SignInScreenState extends State<SignInScreen> {
  bool _busy = false;

  Future<void> _signIn() async {
    final l = AppLocalizations.of(context);
    final messenger = ScaffoldMessenger.of(context);
    setState(() => _busy = true);
    try {
      await AppScope.of(context).backend.auth.signInWithGoogle();
    } catch (e) {
      debugPrint('sign-in failed: $e');
      messenger.showSnackBar(SnackBar(content: Text(l.signInFailed)));
    } finally {
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            const LocalModeBanner(),
            Expanded(
              // Scrolls when the phone's font size is set large, so nothing is cut off.
              child: LayoutBuilder(
                builder: (context, constraints) => SingleChildScrollView(
                  padding: const EdgeInsets.all(AppSpace.lg),
                  child: ConstrainedBox(
                    constraints: BoxConstraints(
                      minHeight: constraints.maxHeight - 48,
                    ),
                    child: ContentWidth(
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: [
                          Text(
                            '${l.appTitleLine1}\n${l.appTitleLine2}',
                            textAlign: TextAlign.center,
                            style: AppText.appName,
                          ),
                          const SizedBox(height: AppSpace.md),
                          Text(l.signInTagline, textAlign: TextAlign.center),
                          const SizedBox(height: AppSpace.xl),
                          FilledButton(
                            onPressed: _busy ? null : _signIn,
                            child: _busy
                                ? const SizedBox(
                                    width: AppSize.progress,
                                    height: AppSize.progress,
                                    child: CircularProgressIndicator(
                                      strokeWidth: AppSize.progressStroke,
                                    ),
                                  )
                                : Text(l.signInWithGoogle),
                          ),
                          const SizedBox(height: AppSpace.lg),
                          Text(
                            l.signInPrivacy,
                            textAlign: TextAlign.center,
                            style: AppText.caption,
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
