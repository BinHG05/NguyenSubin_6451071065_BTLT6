import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/course_detail_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 14',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/course_detail': (context) => const CourseDetailScreen(),
      },
    );
  }
}
