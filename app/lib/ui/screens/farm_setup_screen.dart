import 'package:material_ui/material_ui.dart';

import '../theme.dart';

import '../../l10n/gen/app_localizations.dart';
import '../widgets/content_width.dart';
import '../widgets/local_mode_banner.dart';

/// S1 ตั้งค่าสวน, name step only. The map pin step (S1 2/2) comes with the
/// weather phase (design doc section 5, phase 4); the farm works without it.
class FarmSetupScreen extends StatefulWidget {
  const FarmSetupScreen({
    super.key,
    required this.onCreate,
    required this.onBack,
  });

  /// Back arrow returns to S0 (signs out), as in the mockup.
  final VoidCallback onBack;

  /// Creates the farm. Returns when the farm exists locally.
  final Future<void> Function(String name) onCreate;

  @override
  State<FarmSetupScreen> createState() => _FarmSetupScreenState();
}

class _FarmSetupScreenState extends State<FarmSetupScreen> {
  TextEditingController? _name;
  bool _busy = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _name ??= TextEditingController(
      text: AppLocalizations.of(context).farmNameDefault,
    );
  }

  @override
  void dispose() {
    _name?.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    final l = AppLocalizations.of(context);
    final messenger = ScaffoldMessenger.of(context);
    final typed = _name!.text.trim();
    setState(() => _busy = true);
    try {
      await widget.onCreate(typed.isEmpty ? l.farmNameDefault : typed);
    } catch (e) {
      debugPrint('create farm failed: $e');
      messenger.showSnackBar(SnackBar(content: Text(l.saveFailed)));
      if (mounted) setState(() => _busy = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Scaffold(
      appBar: AppBar(
        title: Text(l.farmSetupTitle),
        leading: BackButton(onPressed: widget.onBack),
      ),
      body: Column(
        children: [
          const LocalModeBanner(),
          Expanded(
            child: ContentWidth(
              child: ListView(
                padding: const EdgeInsets.all(AppSpace.md),
                children: [
                  Text(l.farmNameLabel, style: AppText.sectionTitle),
                  const SizedBox(height: AppSpace.sm),
                  TextField(
                    controller: _name,
                    style: AppText.input,
                    textInputAction: TextInputAction.done,
                    onSubmitted: (_) => _busy ? null : _submit(),
                    decoration: InputDecoration(helperText: l.farmNameHint),
                  ),
                ],
              ),
            ),
          ),
          SafeArea(
            top: false,
            child: ContentWidth(
              child: Padding(
                padding: const EdgeInsets.all(AppSpace.md),
                child: FilledButton(
                  onPressed: _busy ? null : _submit,
                  child: _busy
                      ? const SizedBox(
                          width: AppSize.progress,
                          height: AppSize.progress,
                          child: CircularProgressIndicator(
                            strokeWidth: AppSize.progressStroke,
                          ),
                        )
                      : Text(l.next),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
