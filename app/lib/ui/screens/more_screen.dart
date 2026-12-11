import 'package:material_ui/material_ui.dart';

import '../theme.dart';

import '../../data/models.dart';
import '../../l10n/gen/app_localizations.dart';
import '../widgets/content_width.dart';
import 'placeholder_screen.dart';
import 'settings_screen.dart';

/// S21 เพิ่มเติม: 8 rows, order from docs/mockup/v1-mockup-compact.html.
class MoreScreen extends StatelessWidget {
  const MoreScreen({super.key, required this.farm});

  final Farm farm;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    Widget placeholder(String title) => PlaceholderScreen(title: title);
    final rows = <(String, IconData, WidgetBuilder)>[
      (
        l.screenOverview,
        Icons.insights_outlined,
        (_) => placeholder(l.screenOverview),
      ),
      (l.screenCost, Icons.payments_outlined, (_) => placeholder(l.screenCost)),
      (
        l.screenMyProducts,
        Icons.inventory_2_outlined,
        (_) => placeholder(l.screenMyProducts),
      ),
      (
        l.screenGroupAdvice,
        Icons.swap_horiz,
        (_) => placeholder(l.screenGroupAdvice),
      ),
      (
        l.screenMoaGroups,
        Icons.menu_book_outlined,
        (_) => placeholder(l.screenMoaGroupsTitle),
      ),
      (
        l.screenPestGallery,
        Icons.photo_library_outlined,
        (_) => placeholder(l.screenPestGallery),
      ),
      (
        l.screenSettings,
        Icons.settings_outlined,
        (_) => SettingsScreen(farm: farm),
      ),
      (
        l.screenFeedback,
        Icons.feedback_outlined,
        (_) => placeholder(l.screenFeedback),
      ),
    ];
    return Scaffold(
      appBar: AppBar(
        title: Text(l.screenMore),
        automaticallyImplyLeading: false,
        primary: false,
      ),
      body: ContentWidth(
        child: ListView.separated(
          itemCount: rows.length,
          separatorBuilder: (_, _) => const Divider(height: 1),
          itemBuilder: (context, i) {
            final (title, icon, builder) = rows[i];
            return ListTile(
              leading: Icon(icon, size: AppSize.iconMd),
              title: Text(title),
              trailing: const Icon(Icons.chevron_right, size: AppSize.iconMd),
              onTap: () =>
                  Navigator.of(context)
                      .push(MaterialPageRoute<void>(builder: builder)),
            );
          },
        ),
      ),
    );
  }
}
