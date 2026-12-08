import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:finmate/services/theme_provider.dart';

void main() {
  testWidgets('ThemeProvider and MaterialApp initialize cleanly', (WidgetTester tester) async {
    SharedPreferences.setMockInitialValues({});
    final themeProvider = ThemeProvider();
    await themeProvider.loadTheme();

    await tester.pumpWidget(
      MaterialApp(
        theme: ThemeProvider.lightTheme,
        darkTheme: ThemeProvider.darkTheme,
        themeMode: themeProvider.themeMode,
        home: const Scaffold(body: Text('FinMate')),
      ),
    );

    expect(find.byType(MaterialApp), findsOneWidget);
    expect(find.text('FinMate'), findsOneWidget);
  });
}
