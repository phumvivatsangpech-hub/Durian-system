import 'package:material_ui/material_ui.dart';

import '../../data/models.dart';
import '../../l10n/gen/app_localizations.dart';
import '../app_scope.dart';
import '../theme.dart';
import '../widgets/content_width.dart';

/// S17 การตั้งค่า, phase 0 subset: farm name, reference data version, sign out.
class SettingsScreen extends StatelessWidget {
  const SettingsScreen({super.key, required this.farm});

  final Farm farm;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final scope = AppScope.of(context);
    Widget section(String text) => Padding(
      padding: const EdgeInsets.fromLTRB(
        AppSpace.md,
        AppSpace.lg,
        AppSpace.md,
        AppSpace.sm,
      ),
      child: Text(text, style: AppText.sectionLabel),
    );
    return Scaffold(
      appBar: AppBar(title: Text(l.screenSettings)),
      body: ContentWidth(
        child: ListView(
          children: [
            section(l.settingsSectionFarm),
            ListTile(
              title: Text(l.settingsFarmName),
              subtitle: Text(farm.name),
            ),
            section(l.settingsSectionData),
            ListTile(
              title: Text(l.settingsRefVersion),
              subtitle: Text(scope.reference.meta.refVersion),
            ),
            const Divider(height: 32),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: AppSpace.md),
              child: OutlinedButton.icon(
                icon: const Icon(Icons.logout),
                label: Text(l.signOut),
                onPressed: () async {
                  Navigator.of(context).popUntil((r) => r.isFirst);
                  await scope.backend.auth.signOut();
                },
              ),
            ),
            const SizedBox(height: AppSpace.lg),
          ],
        ),
      ),
    );
  }
}
