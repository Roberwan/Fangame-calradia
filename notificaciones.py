# notificaciones.py
import random

MENSAJES_DIARIOS = [
    "¡Tus tropas aguardan órdenes en Calradia! Es hora de continuar tu campaña.",
    "Los mercaderes traen nuevas mercancías a las ciudades de Calradia.",
    "Los Reyes y Lores buscan comandantes audaces para nuevas misiones.",
    "Revisa tus provisiones y la moral de tu compañía en Calradia."
]

def programar_notificacion_diaria_19h():
    try:
        from jnius import autoclass
        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        Context = autoclass("android.content.Context")
        Intent = autoclass("android.content.Intent")
        PendingIntent = autoclass("android.app.PendingIntent")
        AlarmManager = autoclass("android.app.AlarmManager")
        Calendar = autoclass("java.util.Calendar")
        System = autoclass("java.lang.System")

        activity = PythonActivity.mActivity
        cal = Calendar.getInstance()
        cal.set(Calendar.HOUR_OF_DAY, 19)
        cal.set(Calendar.MINUTE, 0)
        cal.set(Calendar.SECOND, 0)

        if cal.getTimeInMillis() <= System.currentTimeMillis():
            cal.add(Calendar.DAY_OF_YEAR, 1)

        intent = Intent(activity, PythonActivity)
        pending = PendingIntent.getActivity(activity, 1900, intent, PendingIntent.FLAG_IMMUTABLE)
        alarm = activity.getSystemService(Context.ALARM_SERVICE)
        alarm.setInexactRepeating(
            AlarmManager.RTC_WAKEUP,
            cal.getTimeInMillis(),
            AlarmManager.INTERVAL_DAY,
            pending
        )
    except Exception:
        pass
