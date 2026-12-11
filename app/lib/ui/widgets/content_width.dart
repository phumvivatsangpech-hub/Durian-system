import 'package:material_ui/material_ui.dart';

import '../theme.dart';

/// Keeps content at a readable width when the app window is wide (tablet,
/// landscape, foldable, split screen) and fills the width on phones.
/// Decision is based on the space given by the parent, not on device type
/// or orientation (skill flutter-build-responsive-layout).
class ContentWidth extends StatelessWidget {
  const ContentWidth({super.key, required this.child});

  static const double maxContentWidth = AppSize.maxContentWidth;

  final Widget child;

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        if (constraints.maxWidth <= maxContentWidth) return child;
        // heightFactor 1: take only the child's height, so this also works in
        // slots with loose height such as Scaffold.bottomNavigationBar.
        return Align(
          alignment: Alignment.topCenter,
          heightFactor: 1,
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: maxContentWidth),
            child: child,
          ),
        );
      },
    );
  }
}
