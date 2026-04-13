import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class PickColorScreen extends StatelessWidget {
  const PickColorScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Pick Color Screen'),
      body: ListView(
        children: [
          ListTile(
            title: const Text('Red'),
            onTap: () => Navigator.pop(context, Colors.red),
          ),
          ListTile(
            title: const Text('Blue'),
            onTap: () => Navigator.pop(context, Colors.blue),
          ),
          ListTile(
            title: const Text('Green'),
            onTap: () => Navigator.pop(context, Colors.green),
          ),
        ],
      ),
    );
  }
}
