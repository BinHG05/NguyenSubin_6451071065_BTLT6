import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class CategoryScreen extends StatelessWidget {
  final String categoryName;
  const CategoryScreen({Key? key, required this.categoryName}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return DefaultTabController(
      length: 2,
      child: Scaffold(
        appBar: AppBar(
          title: Text(categoryName),
          bottom: const TabBar(
            tabs: [
              Tab(text: 'Tin mới'),
              Tab(text: 'Tin hot'),
            ],
          ),
        ),
        body: TabBarView(
          children: [
            _buildArticleList(context, 'Tin mới'),
            _buildArticleList(context, 'Tin hot'),
          ],
        ),
      ),
    );
  }

  Widget _buildArticleList(BuildContext context, String tabType) {
    return ListView.builder(
      itemCount: 10,
      itemBuilder: (context, index) {
        return Card(
          child: ListTile(
            title: Text('$categoryName - $tabType - Bai $index'),
            onTap: () {
              Navigator.push(
                context, 
                MaterialPageRoute(builder: (_) => Scaffold(
                  appBar: const StudentAppBar(title: 'Chi tiet'),
                  body: Center(child: Text('Noi dung chi tiet bai $index')),
                ))
              );
            },
          ),
        );
      },
    );
  }
}
