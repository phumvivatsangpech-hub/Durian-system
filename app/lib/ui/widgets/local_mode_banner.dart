import 'package:material_ui/material_ui.dart';

import '../../l10n/gen/app_localizations.dart';
import '../app_scope.dart';
import '../theme.dart';

/// Visible on every screen while the local stand-in backend is in use, so
/// test data is never mistaken for saved records.
class LocalModeBanner extends StatelessWidget {
  const LocalModeBanner({super.key});

  @override
  Widget build(BuildContext context) {
    if (!AppScope.of(context).backend.isLocalStandIn) {
      return const SizedBox.shrink();
    }
    // Developer-only banner: text kept at normal size so it never pushes the
    // real content off a small screen when the phone uses large fonts.
    return MediaQuery.withNoTextScaling(
      child: Container(
        width: double.infinity,
        color: AppColors.warnBg,
        padding: const EdgeInsets.symmetric(
          horizontal: AppSpace.md,
          vertical: AppSpace.sm,
        ),
        child: Row(
          children: [
            const Icon(Icons.science_outlined, color: AppColors.ink),
            const SizedBox(width: AppSpace.sm),
            Expanded(
              child: Text(
                AppLocalizations.of(context).localModeBanner,
                style: AppText.banner,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
