import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class Page1 extends StatelessWidget {
  const Page1({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Page 1'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.pushNamed(context, '/page2'),
          child: const Text('Next to Page 2'),
        ),
      ),
    );
  }
}
