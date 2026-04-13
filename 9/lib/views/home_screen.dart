import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/article.dart';
import 'article_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final articles = List.generate(15, (i) => Article('Tin tuc $i', 'Noi dung chi tiet cua tin tuc $i.'));
    return Scaffold(
      appBar: const StudentAppBar(title: 'News'),
      body: ListView.builder(
        itemCount: articles.length,
        itemBuilder: (context, index) {
          final a = articles[index];
          return Card(
            child: ListTile(
              title: Text(a.title),
              subtitle: Text(a.content, maxLines: 1),
              onTap: () {
                Navigator.push(context, MaterialPageRoute(builder: (_) => ArticleScreen(article: a)));
              },
            ),
          );
        },
      ),
    );
  }
}
