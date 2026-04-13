import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return DefaultTabController(
      length: 2,
      child: Scaffold(
        appBar: AppBar(
          title: const Text('Learning App'),
          bottom: const TabBar(
            tabs: [
              Tab(text: 'Courses'),
              Tab(text: 'My Learning'),
            ],
          ),
        ),
        body: TabBarView(
          children: [
            ListView.builder(
              itemCount: 10,
              itemBuilder: (ctx, idx) => ListTile(
                title: Text('Course $idx'),
                onTap: () {
                  Navigator.pushNamed(context, '/course_detail', arguments: 'Course $idx');
                },
              ),
            ),
            const Center(child: Text('My Learning Courses here')),
          ],
        ),
      ),
    );
  }
}
