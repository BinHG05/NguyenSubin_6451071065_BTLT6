import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/product.dart';

class DetailScreen extends StatelessWidget {
  final Product product;
  const DetailScreen({Key? key, required this.product}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Detail Screen'),
      body: Center(
        child: Text(
          'Name: ${product.name}\Price: ${product.price}',
          style: const TextStyle(fontSize: 24),
        ),
      ),
    );
  }
}
