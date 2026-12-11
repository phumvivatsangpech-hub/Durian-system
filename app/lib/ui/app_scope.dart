import 'package:material_ui/material_ui.dart';

import '../data/repositories.dart';
import '../reference/reference_data.dart';

/// Hands the data backend and the reference data to every screen.
/// Plain InheritedWidget: no state-management package (design doc section 4).
class AppScope extends InheritedWidget {
  const AppScope({
    super.key,
    required this.backend,
    required this.reference,
    required super.child,
  });

  final Backend backend;
  final ReferenceData reference;

  static AppScope of(BuildContext context) {
    final scope = context.dependOnInheritedWidgetOfExactType<AppScope>();
    assert(scope != null, 'AppScope missing above this widget');
    return scope!;
  }

  @override
  bool updateShouldNotify(AppScope oldWidget) =>
      backend != oldWidget.backend || reference != oldWidget.reference;
}
