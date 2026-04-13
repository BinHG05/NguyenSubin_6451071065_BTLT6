import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.pushNamed(context, '/page1'),
          child: const Text('Next to Page 1'),
        ),
      ),
    );
  }
}
