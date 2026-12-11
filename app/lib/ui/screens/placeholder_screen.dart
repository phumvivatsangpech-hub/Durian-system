import 'package:material_ui/material_ui.dart';

import '../../l10n/gen/app_localizations.dart';
import '../theme.dart';

/// Body for screens that later phases fill in. Keeps navigation testable now.
class UnderConstructionBody extends StatelessWidget {
  const UnderConstructionBody({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(AppSpace.lg),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Icon(
              Icons.construction_outlined,
              size: AppSize.iconXl,
              color: AppColors.muted,
            ),
            const SizedBox(height: AppSpace.md),
            Text(
              AppLocalizations.of(context).underConstruction,
              textAlign: TextAlign.center,
              style: AppText.bodyMuted,
            ),
          ],
        ),
      ),
    );
  }
}

/// A pushed page (has a back button) whose content comes in a later phase.
class PlaceholderScreen extends StatelessWidget {
  const PlaceholderScreen({super.key, required this.title});

  final String title;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(title)),
      body: const UnderConstructionBody(),
    );
  }
}
