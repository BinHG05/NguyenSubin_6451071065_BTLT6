import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/page1.dart';
import '../views/page2.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 6',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/page1': (context) => const Page1(),
        '/page2': (context) => const Page2(),
      },
    );
  }
}
