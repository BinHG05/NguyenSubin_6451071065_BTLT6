import 'package:flutter/material.dart';
import '../views/login_screen.dart';
import '../views/settings_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 15',
      home: LoginScreen(),
    );
  }
}
