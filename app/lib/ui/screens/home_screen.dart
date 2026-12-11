import 'package:material_ui/material_ui.dart';

import '../../data/models.dart';
import '../../l10n/gen/app_localizations.dart';
import '../../util/thai_date.dart';
import '../theme.dart';
import '../widgets/content_width.dart';
import 'home_shell.dart';
import 'placeholder_screen.dart';
import 'settings_screen.dart';

/// S2 หน้าหลัก, phase 0 skeleton: header with farm name, Buddhist-Era date and
/// settings gear; the empty "next spray" card; the single main button.
/// Weather, weekly tasks, alerts and monthly cost arrive in later phases.
class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key, required this.farm, required this.onSelectTab});

  final Farm farm;
  final ValueChanged<int> onSelectTab;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    // Two text lines (title + date) grow with the phone's
    // font-size setting, so the bar grows with them instead of clipping.
    final scaler = MediaQuery.textScalerOf(context);
    final barHeight =
        scaler.scale(AppText.appBarTitle.fontSize!) * AppFont.lineHeight +
        scaler.scale(AppText.appBarSubtitle.fontSize!) * AppFont.lineHeight +
        AppSpace.md;
    return Scaffold(
      appBar: AppBar(
        primary: false,
        automaticallyImplyLeading: false,
        toolbarHeight: barHeight < AppSize.appBarMinHeight
            ? AppSize.appBarMinHeight
            : barHeight,
        title: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(farm.name),
            Text(
              formatThaiLongDate(DateTime.now()),
              style: AppText.appBarSubtitle,
            ),
          ],
        ),
        actions: [
          IconButton(
            iconSize: AppSize.iconLg,
            tooltip: l.settingsTooltip,
            icon: const Icon(Icons.settings_outlined),
            onPressed: () => Navigator.of(context).push(
              MaterialPageRoute<void>(
                builder: (_) => SettingsScreen(farm: farm),
              ),
            ),
          ),
        ],
      ),
      body: ContentWidth(
        child: ListView(
          padding: const EdgeInsets.all(AppSpace.md),
          children: [
            Card(
              color: AppColors.brandSoft,
              child: Padding(
                padding: const EdgeInsets.all(AppSpace.md),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.stretch,
                  children: [
                    Text(l.homeNextSpray, style: AppText.caption),
                    const SizedBox(height: AppSpace.xs),
                    Text(l.homeNoPlan, style: AppText.cardHeadline),
                    const SizedBox(height: AppSpace.md),
                    OutlinedButton.icon(
                      onPressed: () => onSelectTab(HomeTab.scout),
                      icon: const Icon(Icons.search),
                      label: Text(l.screenScout),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
      // Fixed bottom button: label scaling capped at 150% so it stays one
      // line and leaves room for the content above at the largest font size.
      bottomNavigationBar: MediaQuery.withClampedTextScaling(
        maxScaleFactor: AppTextScale.fixedButtonMax,
        child: ContentWidth(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(
              AppSpace.md,
              AppSpace.sm,
              AppSpace.md,
              AppSpace.md,
            ),
            child: FilledButton(
              onPressed: () => Navigator.of(context).push(
                MaterialPageRoute<void>(
                  builder: (_) => PlaceholderScreen(title: l.screenSprayLog),
                ),
              ),
              child: Text(l.homeAddSpray),
            ),
          ),
        ),
      ),
    );
  }
}
