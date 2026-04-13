import os

BASE_DIR = r"d:\lap_trinh_di_dong\nguyensubin_6451071065_BTLT6"

STUDENT_APP_BAR = """import 'package:flutter/material.dart';

class StudentAppBar extends StatelessWidget implements PreferredSizeWidget {
  final String title;
  const StudentAppBar({Key? key, required this.title}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return AppBar(
      title: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title),
          const Text(
            'NguyenSubin - 6451071065',
            style: TextStyle(fontSize: 12, fontWeight: FontWeight.normal),
          ),
        ],
      ),
    );
  }

  @override
  Size get preferredSize => const Size.fromHeight(kToolbarHeight);
}
"""

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def get_main_dart():
    return """import 'package:flutter/material.dart';
import 'apps/my_app.dart';

void main() {
  runApp(const MyApp());
}
"""

def generate_lib(bai):
    lib_path = os.path.join(BASE_DIR, str(bai), "lib")
    
    # Write common files
    write_file(os.path.join(lib_path, "main.dart"), get_main_dart())
    write_file(os.path.join(lib_path, "widgets", "student_app_bar.dart"), STUDENT_APP_BAR)
    
    apps_path = os.path.join(lib_path, "apps", "my_app.dart")
    
    if bai == 1:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/about_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 1',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/about': (context) => const AboutScreen(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.pushNamed(context, '/about');
          },
          child: const Text('Go to About'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "about_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class AboutScreen extends StatelessWidget {
  const AboutScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      appBar: StudentAppBar(title: 'About'),
      body: Center(
        child: Text('About our company', style: TextStyle(fontSize: 24)),
      ),
    );
  }
}
""")
        
    elif bai == 2:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/profile_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 2',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/profile': (context) => const ProfileScreen(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final _formKey = GlobalKey<FormState>();
  final _controller = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Form(
          key: _formKey,
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              TextFormField(
                controller: _controller,
                decoration: const InputDecoration(labelText: 'Username'),
                validator: (value) {
                  if (value == null || value.isEmpty) {
                    return 'Please enter a username';
                  }
                  return null;
                },
              ),
              const SizedBox(height: 20),
              ElevatedButton(
                onPressed: () {
                  if (_formKey.currentState!.validate()) {
                    Navigator.pushNamed(context, '/profile', arguments: _controller.text);
                  }
                },
                child: const Text('Go to Profile'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "profile_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        
    elif bai == 3:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 3',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'settings_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home'),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.push(context, MaterialPageRoute(builder: (_) => const SettingsScreen()));
          },
          child: const Text('Go to Settings'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "settings_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class SettingsScreen extends StatelessWidget {
  const SettingsScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Settings'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.pop(context),
          child: const Text('Back'),
        ),
      ),
    );
  }
}
""")
        
    elif bai == 4:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 4',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "models", "product.dart"), """class Product {
  final String name;
  final double price;
  Product(this.name, this.price);
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/product.dart';
import 'detail_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final products = List.generate(10, (i) => Product('Product $i', (i + 1) * 100.0));
    return Scaffold(
      appBar: const StudentAppBar(title: 'Products'),
      body: ListView.builder(
        itemCount: products.length,
        itemBuilder: (context, index) {
          final p = products[index];
          return Card(
            child: ListTile(
              title: Text(p.name),
              subtitle: Text('$${p.price}'),
              onTap: () {
                Navigator.push(context, MaterialPageRoute(builder: (_) => DetailScreen(product: p)));
              },
            ),
          );
        },
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "detail_screen.dart"), """import 'package:flutter/material.dart';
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
        child: Text('Name: ${product.name}\\Price: $${product.price}', style: const TextStyle(fontSize: 24)),
      ),
    );
  }
}
""")
        
    elif bai == 5:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 5',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'pick_color_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  Color _color = Colors.grey;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Container(width: 100, height: 100, color: _color),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () async {
                final result = await Navigator.push(context, MaterialPageRoute(builder: (_) => const PickColorScreen()));
                if (result != null && result is Color) {
                  setState(() {
                    _color = result;
                  });
                }
              },
              child: const Text('Pick Color'),
            ),
          ],
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "pick_color_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        
    elif bai == 6:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/page1.dart';
import '../views/page2.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 6',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/page1': (context) => const Page1(),
        '/page2': (context) => const Page2(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.pushNamed(context, '/page1'),
          child: const Text('Next to Page 1'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "page1.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class Page1 extends StatelessWidget {
  const Page1({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Page 1'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.pushNamed(context, '/page2'),
          child: const Text('Next to Page 2'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "page2.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class Page2 extends StatelessWidget {
  const Page2({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Page 2'),
      body: Center(
        child: ElevatedButton(
          onPressed: () => Navigator.popUntil(context, ModalRoute.withName('/')),
          child: const Text('Go Home'),
        ),
      ),
    );
  }
}
""")
        
    elif bai == 7:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/order_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 7',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/order': (context) => const OrderScreen(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home'),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.pushNamed(context, '/order', arguments: {'id': 101, 'name': 'Alice'});
          },
          child: const Text('View Order'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "order_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        
    elif bai == 8:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 8',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        write_file(os.path.join(lib_path, "views", "confirm_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class ConfirmScreen extends StatelessWidget {
  const ConfirmScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Confirm'),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Text('Are you sure you want to delete?', style: TextStyle(fontSize: 18)),
            const SizedBox(height: 20),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                ElevatedButton(
                  onPressed: () => Navigator.pop(context, true),
                  child: const Text('Yes'),
                ),
                const SizedBox(width: 20),
                ElevatedButton(
                  onPressed: () => Navigator.pop(context, false),
                  child: const Text('No'),
                ),
              ],
            )
          ],
        ),
      ),
    );
  }
}
""")
        
    elif bai == 9:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 9',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "models", "article.dart"), """class Article {
  final String title;
  final String content;
  Article(this.title, this.content);
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        write_file(os.path.join(lib_path, "views", "article_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/article.dart';

class ArticleScreen extends StatelessWidget {
  final Article article;
  const ArticleScreen({Key? key, required this.article}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Article Detail'),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(article.title, style: const TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
            const SizedBox(height: 20),
            Text(article.content, style: const TextStyle(fontSize: 18)),
          ],
        ),
      ),
    );
  }
}
""")
        
    elif bai == 10:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/settings_screen.dart';

class MyApp extends StatefulWidget {
  const MyApp({Key? key}) : super(key: key);

  static _MyAppState? of(BuildContext context) => context.findAncestorStateOfType<_MyAppState>();

  @override
  _MyAppState createState() => _MyAppState();
}

class _MyAppState extends State<MyApp> {
  ThemeMode _themeMode = ThemeMode.system;

  void changeTheme(ThemeMode mode) {
    setState(() {
      _themeMode = mode;
    });
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 10',
      theme: ThemeData.light(),
      darkTheme: ThemeData.dark(),
      themeMode: _themeMode,
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/settings': (context) => const SettingsScreen(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../apps/my_app.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home Screen'),
      body: Center(
        child: ElevatedButton(
          onPressed: () async {
            final ThemeMode? selectedTheme = await Navigator.pushNamed(context, '/settings') as ThemeMode?;
            if (selectedTheme != null) {
              MyApp.of(context)?.changeTheme(selectedTheme);
            }
          },
          child: const Text('Change Theme'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "settings_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class SettingsScreen extends StatelessWidget {
  const SettingsScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Settings'),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            ElevatedButton(
              onPressed: () => Navigator.pop(context, ThemeMode.light),
              child: const Text('Light'),
            ),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () => Navigator.pop(context, ThemeMode.dark),
              child: const Text('Dark'),
            ),
          ],
        ),
      ),
    );
  }
}
""")
        
    elif bai == 11:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 11',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'category_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Home - VNExpress Clone'),
      drawer: Drawer(
        child: ListView(
          children: [
            const DrawerHeader(
              decoration: BoxDecoration(color: Colors.blue),
              child: Text('Menus', style: TextStyle(color: Colors.white, fontSize: 24)),
            ),
            ListTile(
              title: const Text('Trang chủ'),
              onTap: () {
                Navigator.pop(context);
              },
            ),
            ListTile(
              title: const Text('Thể thao'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context, MaterialPageRoute(builder: (_) => const CategoryScreen(categoryName: 'Thể thao')));
              },
            ),
            ListTile(
              title: const Text('Công nghệ'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context, MaterialPageRoute(builder: (_) => const CategoryScreen(categoryName: 'Công nghệ')));
              },
            ),
          ],
        ),
      ),
      body: const Center(child: Text('Trang chủ')),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "category_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        
    elif bai == 12:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/main_nav_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 12',
      home: MainNavScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "main_nav_screen.dart"), """import 'package:flutter/material.dart';
import 'home_tab.dart';
import '../widgets/student_app_bar.dart';

class MainNavScreen extends StatefulWidget {
  const MainNavScreen({Key? key}) : super(key: key);

  @override
  _MainNavScreenState createState() => _MainNavScreenState();
}

class _MainNavScreenState extends State<MainNavScreen> {
  int _selectedIndex = 0;

  final _screens = [
    const HomeTab(),
    const Center(child: Text('Trips')),
    const Center(child: Text('Profile')),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Ride App'),
      body: _screens[_selectedIndex],
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _selectedIndex,
        onTap: (index) => setState(() => _selectedIndex = index),
        items: const [
          BottomNavigationBarItem(icon: Icon(Icons.home), label: 'Home'),
          BottomNavigationBarItem(icon: Icon(Icons.map), label: 'Trips'),
          BottomNavigationBarItem(icon: Icon(Icons.person), label: 'Profile'),
        ],
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_tab.dart"), """import 'package:flutter/material.dart';
import 'trip_detail_screen.dart';

class HomeTab extends StatefulWidget {
  const HomeTab({Key? key}) : super(key: key);

  @override
  _HomeTabState createState() => _HomeTabState();
}

class _HomeTabState extends State<HomeTab> {
  final PageController _pageController = PageController();

  @override
  Widget build(BuildContext context) {
    return PageView(
      controller: _pageController,
      physics: const NeverScrollableScrollPhysics(),
      children: [
        _buildPage1(),
        _buildPage2(),
        _buildPage3(),
      ],
    );
  }

  Widget _buildPage1() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Text('Chọn điểm đón', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: () => _pageController.nextPage(duration: const Duration(milliseconds: 300), curve: Curves.easeIn),
            child: const Text('Tiếp tục'),
          ),
        ],
      ),
    );
  }

  Widget _buildPage2() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Text('Chọn điểm đến', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: () => _pageController.nextPage(duration: const Duration(milliseconds: 300), curve: Curves.easeIn),
            child: const Text('Tiếp tục'),
          ),
          ElevatedButton(
            onPressed: () => _pageController.previousPage(duration: const Duration(milliseconds: 300), curve: Curves.easeOut),
            child: const Text('Quay lại'),
          ),
        ],
      ),
    );
  }

  Widget _buildPage3() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Text('Xác nhận', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 20),
          ElevatedButton(
            onPressed: () {
              Navigator.push(context, MaterialPageRoute(builder: (_) => const TripDetailScreen()));
            },
            child: const Text('Confirm'),
          ),
          ElevatedButton(
            onPressed: () => _pageController.previousPage(duration: const Duration(milliseconds: 300), curve: Curves.easeOut),
            child: const Text('Quay lại'),
          ),
        ],
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "trip_detail_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class TripDetailScreen extends StatelessWidget {
  const TripDetailScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Trip Detail'),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Text('Your trip is confirmed!', style: TextStyle(fontSize: 22)),
            const SizedBox(height: 20),
            ElevatedButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Go back to Home'),
            ),
          ],
        ),
      ),
    );
  }
}
""")
        
    elif bai == 13:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 13',
      home: HomeScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "models", "product.dart"), """class Product {
  final String name;
  Product(this.name);
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import '../models/product.dart';
import 'cart_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  _HomeScreenState createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final List<Product> _products = List.generate(10, (i) => Product('Product $i'));
  final List<Product> _cart = [];

  void _showAddDialog(Product p) {
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Xác nhận'),
        content: const Text('Bạn có chắc muốn thêm?'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: const Text('No')),
          TextButton(onPressed: () => Navigator.pop(ctx, true), child: const Text('Yes')),
        ],
      )
    ).then((val) {
      if (val == true) {
        setState(() {
          _cart.add(p);
        });
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('${p.name} added to cart')));
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Shop'),
      drawer: Drawer(
        child: ListView(
          children: [
            const DrawerHeader(
              decoration: BoxDecoration(color: Colors.green),
              child: Text('Menu'),
            ),
            ListTile(
              title: const Text('Products'),
              onTap: () => Navigator.pop(context),
            ),
            ListTile(
              title: const Text('Cart'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(context, MaterialPageRoute(builder: (_) => CartScreen(cart: _cart)));
              },
            ),
          ],
        ),
      ),
      body: ListView.builder(
        itemCount: _products.length,
        itemBuilder: (context, index) {
          final p = _products[index];
          return ListTile(
            title: Text(p.name),
            trailing: ElevatedButton(
              onPressed: () => _showAddDialog(p),
              child: const Text('Add to Cart'),
            ),
          );
        },
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "cart_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        
    elif bai == 14:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/home_screen.dart';
import '../views/course_detail_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Bai 14',
      initialRoute: '/',
      routes: {
        '/': (context) => const HomeScreen(),
        '/course_detail': (context) => const CourseDetailScreen(),
      },
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "home_screen.dart"), """import 'package:flutter/material.dart';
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
""")
        write_file(os.path.join(lib_path, "views", "course_detail_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';

class CourseDetailScreen extends StatelessWidget {
  const CourseDetailScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final title = ModalRoute.of(context)?.settings.arguments as String? ?? 'Detail';
    return Scaffold(
      appBar: StudentAppBar(title: title),
      body: PageView(
        children: const [
          Center(child: Text('Page 1: Overview', style: TextStyle(fontSize: 24))),
          Center(child: Text('Page 2: Lessons', style: TextStyle(fontSize: 24))),
          Center(child: Text('Page 3: Reviews', style: TextStyle(fontSize: 24))),
        ],
      ),
    );
  }
}
""")
        
    elif bai == 15:
        write_file(apps_path, """import 'package:flutter/material.dart';
import '../views/login_screen.dart';
import '../views/settings_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'Bai 15',
      home: LoginScreen(),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "login_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'settings_screen.dart';

class LoginScreen extends StatelessWidget {
  const LoginScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Login'),
      body: Center(
        child: ElevatedButton(
          onPressed: () {
            Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SettingsScreen()));
          },
          child: const Text('Login'),
        ),
      ),
    );
  }
}
""")
        write_file(os.path.join(lib_path, "views", "settings_screen.dart"), """import 'package:flutter/material.dart';
import '../widgets/student_app_bar.dart';
import 'login_screen.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({Key? key}) : super(key: key);

  @override
  _SettingsScreenState createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  String _lang = "English";

  void _changeLang() {
    showDialog(
      context: context,
      builder: (ctx) => SimpleDialog(
        title: const Text('Change Language'),
        children: [
          SimpleDialogOption(
            onPressed: () => Navigator.pop(ctx, 'English'),
            child: const Text('English'),
          ),
          SimpleDialogOption(
            onPressed: () => Navigator.pop(ctx, 'Vietnamese'),
            child: const Text('Vietnamese'),
          ),
        ],
      )
    ).then((val) {
      if(val != null) {
        setState(() => _lang = val);
      }
    });
  }

  void _logout() {
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Logout'),
        content: const Text('Bạn có chắc muốn đăng xuất?'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: const Text('No')),
          TextButton(onPressed: () => Navigator.pop(ctx, true), child: const Text('Yes')),
        ],
      )
    ).then((val) {
      if(val == true) {
        Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const LoginScreen()));
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: const StudentAppBar(title: 'Settings'),
      body: ListView(
        children: [
          ListTile(
            title: const Text('Change Language'),
            subtitle: Text('Current: $_lang'),
            trailing: const Icon(Icons.language),
            onTap: _changeLang,
          ),
          ListTile(
            title: const Text('Logout'),
            trailing: const Icon(Icons.exit_to_app),
            onTap: _logout,
          ),
        ],
      ),
    );
  }
}
""")

if __name__ == "__main__":
    for i in range(1, 16):
        generate_lib(i)
        print(f"Generated lib for Bai {i}")
