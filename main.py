import time

from jnius import autoclass

PythonService = autoclass('org.kivy.android.PythonService')
NotificationBuilder = autoclass('android.app.Notification$Builder')
BuildVersion = autoclass('android.os.Build$VERSION')
BuildVersionCodes = autoclass('android.os.Build$VERSION_CODES')


def build_notification(service, title="Cipher Bubble", text="Overlay service is running"):
    if BuildVersion.SDK_INT >= 26:
        NotificationChannel = autoclass('android.app.NotificationChannel')
        NotificationManager = autoclass('android.app.NotificationManager')
        String = autoclass('java.lang.String')

        channel_id = String("cipherbubble_overlay_channel")
        channel_name = String("Cipher Bubble Overlay")
        importance = NotificationManager.IMPORTANCE_LOW

        notification_manager = service.getSystemService(service.NOTIFICATION_SERVICE)
        channel = NotificationChannel(channel_id, channel_name, importance)
        notification_manager.createNotificationChannel(channel)

        builder = NotificationBuilder(service, channel_id)
    else:
        builder = NotificationBuilder(service)

    builder.setContentTitle(title)
    builder.setContentText(text)
    builder.setSmallIcon(service.getApplicationInfo().icon)
    return builder.build()


service = PythonService.mService
notification = build_notification(service)

# 1 هو رقم الإشعار
service.startForeground(1, notification)

# خدمة أولية فقط — سنضيف overlay فعلي في المرحلة التالية
while True:
    time.sleep(5)