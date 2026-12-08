import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:timezone/data/latest_all.dart' as tz;
import 'package:timezone/timezone.dart' as tz;

class NotificationService {
  NotificationService._();
  static final NotificationService instance = NotificationService._();

  final FlutterLocalNotificationsPlugin _plugin = FlutterLocalNotificationsPlugin();
  bool _initialized = false;

  Future<bool> init() async {
    if (_initialized) return true;
    tz.initializeTimeZones();

    const androidSettings = AndroidInitializationSettings('@mipmap/ic_launcher');
    const settings = InitializationSettings(android: androidSettings);
    await _plugin.initialize(settings);
    _initialized = true;
    return true;
  }

  static Future<bool> initialize() => instance.init();

  static Future<bool> requestPermissions() async {
    await instance.init();
    final android = instance._plugin.resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>();
    return (await android?.requestNotificationsPermission()) ?? true;
  }

  static Future<bool> isDailyNotificationsEnabled() async => true;

  static Future<void> enableDailyNotifications() async {
    await instance.init();
  }

  static Future<void> disableDailyNotifications() async {
    await instance._plugin.cancelAll();
  }

  static Future<void> ensurePermissionThenTest() async {
    await requestPermissions();
    await instance.scheduleReminder(
      id: 9999,
      title: 'FinMate Reminder',
      body: 'Notifications are active and working.',
      scheduledAt: DateTime.now().add(const Duration(seconds: 5)),
    );
  }

  static Future<void> showTestNotification() => ensurePermissionThenTest();

  Future<void> scheduleReminder({
    required int id,
    required String title,
    required String body,
    required DateTime scheduledAt,
  }) async {
    await init();
    final tzDate = tz.TZDateTime.from(scheduledAt, tz.local);

    const androidDetails = AndroidNotificationDetails(
      'finmate_reminders',
      'Financial Reminders',
      channelDescription: 'Scheduled bill and budget reminders',
      importance: Importance.high,
      priority: Priority.high,
    );

    await _plugin.zonedSchedule(
      id,
      title,
      body,
      tzDate,
      const NotificationDetails(android: androidDetails),
      androidScheduleMode: AndroidScheduleMode.exactAllowWhileIdle,
    );
  }

  Future<void> cancelReminder(int id) async {
    await _plugin.cancel(id);
  }
}
