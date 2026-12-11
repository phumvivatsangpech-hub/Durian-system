import 'package:material_ui/material_ui.dart';

import '../theme.dart';

import '../../data/models.dart';
import '../../l10n/gen/app_localizations.dart';
import '../widgets/local_mode_banner.dart';
import 'home_screen.dart';
import 'more_screen.dart';
import 'placeholder_screen.dart';

/// Bottom bar with 5 top-level pages (design doc 3.1 "การนำทาง", Q20):
/// หน้าหลัก S2 / ปฏิทิน S20 / แผน S11 / สำรวจ S10 / เพิ่มเติม S21.
class HomeShell extends StatefulWidget {
  const HomeShell({super.key, required this.farm});

  final Farm farm;

  @override
  State<HomeShell> createState() => _HomeShellState();
}

class HomeTab {
  static const home = 0;
  static const calendar = 1;
  static const plan = 2;
  static const scout = 3;
  static const more = 4;
}

class _HomeShellState extends State<HomeShell> {
  int _index = HomeTab.home;

  void _select(int i) => setState(() => _index = i);

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    final pages = <Widget>[
      HomeScreen(farm: widget.farm, onSelectTab: _select),
      _TopLevelPlaceholder(title: l.screenCalendar),
      _TopLevelPlaceholder(title: l.screenPlan),
      _TopLevelPlaceholder(title: l.screenScout),
      MoreScreen(farm: widget.farm),
    ];
    return Scaffold(
      body: Column(
        children: [
          const SafeArea(bottom: false, child: LocalModeBanner()),
          Expanded(
            child: IndexedStack(index: _index, children: pages),
          ),
        ],
      ),
      // The bar has a fixed height; very large system text would clip the 5
      // labels, so their scaling is capped (content pages scale fully).
      bottomNavigationBar: MediaQuery.withClampedTextScaling(
        maxScaleFactor: AppTextScale.navBarMax,
        child: NavigationBar(
          selectedIndex: _index,
          onDestinationSelected: _select,
          destinations: [
            NavigationDestination(
              icon: const Icon(Icons.home_outlined),
              selectedIcon: const Icon(Icons.home),
              label: l.navHome,
            ),
            NavigationDestination(
              icon: const Icon(Icons.calendar_month_outlined),
              selectedIcon: const Icon(Icons.calendar_month),
              label: l.navCalendar,
            ),
            NavigationDestination(
              icon: const Icon(Icons.view_timeline_outlined),
              selectedIcon: const Icon(Icons.view_timeline),
              label: l.navPlan,
            ),
            NavigationDestination(
              icon: const Icon(Icons.search),
              label: l.navScout,
            ),
            NavigationDestination(
              icon: const Icon(Icons.more_horiz),
              label: l.navMore,
            ),
          ],
        ),
      ),
    );
  }
}

class _TopLevelPlaceholder extends StatelessWidget {
  const _TopLevelPlaceholder({required this.title});

  final String title;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(title),
        automaticallyImplyLeading: false,
        primary: false,
      ),
      body: const UnderConstructionBody(),
    );
  }
}
