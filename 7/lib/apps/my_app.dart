import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/order_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 7',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/order': (context) => const OrderScreen(),
      },
    );
  }
}
