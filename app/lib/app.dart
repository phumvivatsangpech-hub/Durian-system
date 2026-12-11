import 'package:flutter/services.dart' show rootBundle;
import 'package:material_ui/material_ui.dart';

import 'data/repositories.dart';
import 'l10n/gen/app_localizations.dart';
import 'reference/reference_data.dart';
import 'ui/app_gate.dart';
import 'ui/app_scope.dart';
import 'ui/theme.dart';

class SprayBookApp extends StatefulWidget {
  const SprayBookApp({super.key, required this.backend, this.referenceLoader});

  final Backend backend;

  /// Defaults to reading assets/reference.json; tests pass preloaded data.
  final Future<ReferenceData> Function()? referenceLoader;

  @override
  State<SprayBookApp> createState() => _SprayBookAppState();
}

class _SprayBookAppState extends State<SprayBookApp> {
  ReferenceData? _reference;
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    _loadReference();
  }

  Future<void> _loadReference() async {
    setState(() => _failed = false);
    try {
      final ref =
          await (widget.referenceLoader?.call() ??
              ReferenceData.load(rootBundle));
      if (mounted) setState(() => _reference = ref);
    } catch (e) {
      debugPrint('reference.json failed: $e');
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  Widget build(BuildContext context) {
    final ref = _reference;
    return MaterialApp(
      onGenerateTitle: (context) => AppLocalizations.of(context).appTitle,
      debugShowCheckedModeBanner: false,
      theme: buildAppTheme(),
      locale: const Locale('th'),
      supportedLocales: AppLocalizations.supportedLocales,
      localizationsDelegates: AppLocalizations.localizationsDelegates,
      // AppScope sits above the Navigator so pushed pages can reach it too.
      builder: (context, child) => ref == null
          ? child!
          : AppScope(backend: widget.backend, reference: ref, child: child!),
      home: ref != null
          ? const AppGate()
          : _failed
          ? _ReferenceError(onRetry: _loadReference)
          : const Scaffold(body: Center(child: CircularProgressIndicator())),
    );
  }
}

class _ReferenceError extends StatelessWidget {
  const _ReferenceError({required this.onRetry});

  final VoidCallback onRetry;

  @override
  Widget build(BuildContext context) {
    final l = AppLocalizations.of(context);
    return Scaffold(
      body: Center(
        child: Padding(
          padding: const EdgeInsets.all(AppSpace.lg),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text(l.errorLoadReference, textAlign: TextAlign.center),
              const SizedBox(height: AppSpace.md),
              FilledButton(onPressed: onRetry, child: Text(l.retry)),
            ],
          ),
        ),
      ),
    );
  }
}
