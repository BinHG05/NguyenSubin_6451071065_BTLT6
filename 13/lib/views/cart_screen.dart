import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/product.dart';

class CartScreen extends StatelessWidget {
  final List<Product> cart;
  const CartScreen({Key? key, required this.cart}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Cart'),
      body: cart.isEmpty 
        ? const Center(child: Text('Cart is empty'))
        : ListView.builder(
            itemCount: cart.length,
            itemBuilder: (context, index) => ListTile(title: Text(cart[index].name)),
          ),
    );
  }
}
