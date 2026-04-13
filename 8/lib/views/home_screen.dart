import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'confirm_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Center(
        child: ElevatedButton(
          onPressed: () async {
            final bool? result = await Navigator.push(context, MaterialPageRoute(builder: (_) => const ConfirmScreen()));
            if (result != null) {
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(content: Text(result ? 'Item deleted' : 'Deletion cancelled')),
              );
            }
          },
          child: const Text('Delete Item'),
        ),
      ),
    );
  }
}
