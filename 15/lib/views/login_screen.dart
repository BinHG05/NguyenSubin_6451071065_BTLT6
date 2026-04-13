import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'settings_screen.dart';

class LoginScreen extends StatelessWidget {
  const LoginScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Login'),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SettingsScreen()));
          },
          child: const Text('Login'),
        ),
      ),
    );
  }
}
