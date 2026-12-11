import 'package:material_ui/material_ui.dart';

// ---------------------------------------------------------------------------
// Visual design tokens. THE ONLY PLACE for colours, fonts, text sizes, corner
// radii, spacing, sizes and shadows. Screens refer to these names and never
// hold literal values, so a new visual style is a change to this file alone.
//
// Current values: docs/mockup/v1-mockup-compact.html + design doc 3.1
// (body >= 18 sp, titles >= 22 sp, main buttons >= 56 dp, white background,
// black text, Sarabun). Temporary until the owner picks the app's style.
// Contrast on white: ink 17.2:1, muted 6.0:1, brand 7.7:1 (WCAG AA 4.5:1).
// ---------------------------------------------------------------------------

/// Colours.
class AppColors {
  static const brand = Color(0xFF2F5D34);
  static const brandSoft = Color(0xFFE8F0E6);
  static const surface = Color(0xFFFFFFFF);
  static const ink = Color(0xFF1B1B1B);
  static const muted = Color(0xFF5F6368);
  static const line = Color(0xFFE3E3E3);
  static const ok = Color(0xFF1E7B34);
  static const okBg = Color(0xFFE6F4EA);
  static const infoBg = Color(0xFFE8F0FE);
  static const warnBg = Color(0xFFFFF4E5);
}

/// Font family (asset in pubspec.yaml) and line height.
class AppFont {
  static const family = 'Sarabun';
  static const lineHeight = 1.4;
  static const headingLineHeight = 1.3;
}

/// Spacing scale 4 / 8 / 16 / 24 / 32 (skill refactoring-ui).
class AppSpace {
  static const double xs = 4;
  static const double sm = 8;
  static const double md = 16;
  static const double lg = 24;
  static const double xl = 32;
}

/// Corner radii.
class AppRadius {
  static const double md = 12;
}

/// Shadows / elevation. Flat for now (mockup uses tinted cards, no shadow).
class AppElevation {
  static const double card = 0;
}

/// Component sizes (dp). Touch targets stay >= 48.
class AppSize {
  static const double buttonMinHeight = 56;
  static const double appBarMinHeight = 72;
  static const double navBarHeight = 72;
  static const double listRowMinHeight = 64;
  static const double iconMd = 28;
  static const double iconLg = 32;
  static const double iconXl = 48;
  static const double progress = 28;
  static const double progressStroke = 3;

  /// Widest content column on large windows (skill flutter-build-responsive-layout).
  static const double maxContentWidth = 600;
}

/// Caps on the phone's font-size setting for fixed-height bars only.
/// Content text always scales fully.
class AppTextScale {
  static const double navBarMax = 1.3;
  static const double fixedButtonMax = 1.5;
}

/// Text styles used by screens.
class AppText {
  static const appName = TextStyle(
    fontSize: 32,
    fontWeight: FontWeight.w700,
    color: AppColors.brand,
    height: AppFont.headingLineHeight,
  );
  static const appBarTitle = TextStyle(
    fontFamily: AppFont.family,
    fontSize: 22,
    fontWeight: FontWeight.w700,
    color: AppColors.ink,
  );
  static const appBarSubtitle = TextStyle(
    fontSize: 16,
    fontWeight: FontWeight.w400,
    color: AppColors.muted,
  );
  static const cardHeadline = TextStyle(
    fontSize: 22,
    fontWeight: FontWeight.w700,
  );
  static const sectionTitle = TextStyle(
    fontSize: 20,
    fontWeight: FontWeight.w700,
  );
  static const sectionLabel = TextStyle(
    fontSize: 16,
    fontWeight: FontWeight.w700,
    color: AppColors.brand,
  );
  static const input = TextStyle(fontSize: 20);
  static const body = TextStyle(fontSize: 18, color: AppColors.ink);
  static const bodyMuted = TextStyle(fontSize: 18, color: AppColors.muted);
  static const caption = TextStyle(fontSize: 16, color: AppColors.muted);
  static const banner = TextStyle(fontSize: 16, color: AppColors.ink);
  static const buttonLarge = TextStyle(
    fontSize: 20,
    fontWeight: FontWeight.w700,
  );
  static const buttonMedium = TextStyle(
    fontSize: 18,
    fontWeight: FontWeight.w700,
  );
  static const navLabel = 16.0;
  static const listTitle = TextStyle(fontSize: 18, color: AppColors.ink);
  static const listSubtitle = TextStyle(fontSize: 16, color: AppColors.muted);
}

ThemeData buildAppTheme() {
  final scheme = ColorScheme.fromSeed(
    seedColor: AppColors.brand,
    primary: AppColors.brand,
    surface: AppColors.surface,
    onSurface: AppColors.ink,
  );
  const minButton = Size.fromHeight(AppSize.buttonMinHeight);
  const buttonPadding = EdgeInsets.symmetric(
    horizontal: AppSpace.md,
    vertical: AppSpace.sm,
  );
  final buttonShape = RoundedRectangleBorder(
    borderRadius: BorderRadius.circular(AppRadius.md),
  );
  final base = ThemeData(
    colorScheme: scheme,
    useMaterial3: true,
    fontFamily: AppFont.family,
  );
  final t = base.textTheme;
  final text = t
      .apply(bodyColor: AppColors.ink, displayColor: AppColors.ink)
      .copyWith(
        bodyLarge: t.bodyLarge
            ?.merge(AppText.body)
            .copyWith(height: AppFont.lineHeight),
        bodyMedium: t.bodyMedium
            ?.merge(AppText.body)
            .copyWith(height: AppFont.lineHeight),
        bodySmall: t.bodySmall?.merge(AppText.caption),
        titleLarge: t.titleLarge?.merge(AppText.cardHeadline),
        titleMedium: t.titleMedium?.merge(AppText.sectionTitle),
        labelLarge: t.labelLarge?.merge(AppText.buttonMedium),
      );
  return base.copyWith(
    scaffoldBackgroundColor: AppColors.surface,
    textTheme: text,
    appBarTheme: const AppBarTheme(
      backgroundColor: AppColors.surface,
      foregroundColor: AppColors.ink,
      surfaceTintColor: AppColors.surface,
      titleTextStyle: AppText.appBarTitle,
    ),
    cardTheme: CardThemeData(
      elevation: AppElevation.card,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppRadius.md),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        minimumSize: minButton,
        padding: buttonPadding,
        textStyle: AppText.buttonLarge,
        shape: buttonShape,
      ),
    ),
    outlinedButtonTheme: OutlinedButtonThemeData(
      style: OutlinedButton.styleFrom(
        minimumSize: minButton,
        padding: buttonPadding,
        textStyle: AppText.buttonMedium,
        shape: buttonShape,
      ),
    ),
    inputDecorationTheme: const InputDecorationTheme(
      border: OutlineInputBorder(),
      contentPadding: EdgeInsets.symmetric(
        horizontal: AppSpace.md,
        vertical: AppSpace.md,
      ),
    ),
    navigationBarTheme: NavigationBarThemeData(
      height: AppSize.navBarHeight,
      backgroundColor: AppColors.surface,
      indicatorColor: AppColors.brandSoft,
      labelTextStyle: WidgetStateProperty.resolveWith(
        (states) => TextStyle(
          fontSize: AppText.navLabel,
          fontWeight: states.contains(WidgetState.selected)
              ? FontWeight.w700
              : FontWeight.w400,
          color: states.contains(WidgetState.selected)
              ? AppColors.brand
              : AppColors.muted,
        ),
      ),
      iconTheme: WidgetStateProperty.resolveWith(
        (states) => IconThemeData(
          size: AppSize.iconMd,
          color: states.contains(WidgetState.selected)
              ? AppColors.brand
              : AppColors.muted,
        ),
      ),
    ),
    listTileTheme: const ListTileThemeData(
      minVerticalPadding: AppSpace.md,
      minTileHeight: AppSize.listRowMinHeight,
      iconColor: AppColors.ink,
      titleTextStyle: AppText.listTitle,
      subtitleTextStyle: AppText.listSubtitle,
    ),
    dividerTheme: const DividerThemeData(color: AppColors.line),
  );
}
