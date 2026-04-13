import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class OrderScreen extends StatelessWidget {
  const OrderScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final args = ModalRoute.of(context)?.settings.arguments as Map<String, dynamic>?;
    final id = args?['id'] ?? 'unknown';
    final name = args?['name'] ?? 'unknown';
    
    return Scaffold(
      appBar: const StudentAppBar(title: 'Order Detail'),
      body: Center(
        child: Text('Order #$id for $name', style: const TextStyle(fontSize: 24)),
      ),
    );
  }
}
