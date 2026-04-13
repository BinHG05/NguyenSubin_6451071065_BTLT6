import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class CourseDetailScreen extends StatelessWidget {
  const CourseDetailScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final title = ModalRoute.of(context)?.settings.arguments as String? ?? 'Detail';
    return Scaffold(
      appBar: StudentAppBar(title: title),
      body: PageView(
        children: const [
          Center(child: Text('Page 1: Overview', style: TextStyle(fontSize: 24))),
          Center(child: Text('Page 2: Lessons', style: TextStyle(fontSize: 24))),
          Center(child: Text('Page 3: Reviews', style: TextStyle(fontSize: 24))),
        ],
      ),
    );
  }
}
