import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class AboutScreen extends StatelessWidget {
  const AboutScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      appBar: StudentAppBar(title: 'About'),
      body: Center(
        child: Text('About our company', style: TextStyle(fontSize: 24)),
      ),
    );
  }
}
