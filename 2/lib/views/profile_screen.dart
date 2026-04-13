import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class ProfileScreen extends StatelessWidget {
  const ProfileScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final username = ModalRoute.of(context)?.settings.arguments as String?;
    return Scaffold(
      appBar: const StudentAppBar(title: 'Profile'),
      body: Center(
        child: Text('Profile of: ${username ?? "Unknown"}', style: const TextStyle(fontSize: 24)),
      ),
    );
  }
}
