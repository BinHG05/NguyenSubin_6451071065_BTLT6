import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../apps/my_app.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Center(
        child: ElevatedButton(
          onPressed: () async {
            final ThemeMode? selectedTheme = await Navigator.pushNamed(context, '/settings') as ThemeMode?;
            if (selectedTheme != null) {
              MyApp.of(context)?.changeTheme(selectedTheme);
            }
          },
          child: const Text('Change Theme'),
        ),
      ),
    );
  }
}
