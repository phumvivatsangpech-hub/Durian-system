import 'package:material_ui/material_ui.dart';

import '../../l10n/gen/app_localizations.dart';
import '../theme.dart';
import '../widgets/content_width.dart';
import '../widgets/local_mode_banner.dart';

/// S0x ก่อนเริ่มใช้งาน. Shown once per farm (farms.caution_ack_at).
/// Wording from docs/mockup/v1-mockup-compact.html. The 4th item about mixing
/// (design doc S0x) waits for the owner's approval of its text.
class CautionScreen extends StatelessWidget {
  const CautionScreen({
    super.key,
    required this.onAcknowledge,
    required this.onBack,
  });

  final VoidCallback onAcknowledge;

  /// Back arrow returns to S0 (signs out), as in the mockup. Exit for a user
  /// who signed in with the wrong account.
  final VoidCallback onBack;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final items = [l.cautionItem1, l.cautionItem2, l.cautionItem3];
    return Scaffold(
      appBar: AppBar(
        title: Text(l.cautionTitle),
        leading: BackButton(onPressed: onBack),
      ),
      body: Column(
        children: [
          const LocalModeBanner(),
          Expanded(
            child: ContentWidth(
              child: ListView(
                padding: const EdgeInsets.all(AppSpace.md),
                children: [
                  Container(
                    padding: const EdgeInsets.all(AppSpace.md),
                    decoration: BoxDecoration(
                      color: AppColors.infoBg,
                      borderRadius: BorderRadius.circular(AppRadius.md),
                    ),
                    child: Text(l.cautionHeading, style: AppText.sectionTitle),
                  ),
                  const SizedBox(height: AppSpace.sm),
                  for (final item in items)
                    Padding(
                      padding: const EdgeInsets.symmetric(
                        vertical: AppSpace.sm,
                      ),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Icon(
                            Icons.check_circle,
                            color: AppColors.ok,
                            size: AppSize.iconMd,
                          ),
                          const SizedBox(width: AppSpace.md),
                          Expanded(child: Text(item)),
                        ],
                      ),
                    ),
                  const SizedBox(height: AppSpace.sm),
                  Text(l.cautionShownOnce, style: AppText.caption),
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
                  onPressed: onAcknowledge,
                  child: Text(l.cautionAcknowledge),
                ),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
