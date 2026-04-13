import 'package:flutter/material.dart';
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
