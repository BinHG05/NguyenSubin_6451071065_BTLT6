import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/product.dart';
import 'detail_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final products = List.generate(
      10,
      (i) => Product('Product $i', (i + 1) * 100.0),
    );
    return Scaffold(
      appBar: const StudentAppBar(title: 'Products'),
      body: ListView.builder(
        itemCount: products.length,
        itemBuilder: (context, index) {
          final p = products[index];
          return Card(
            child: ListTile(
              title: Text(p.name),
              subtitle: Text('${p.price}'),
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => DetailScreen(product: p)),
                );
              },
            ),
          );
        },
      ),
    );
  }
}
