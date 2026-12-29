# notificaciones.py
import random
import tkinter as tk

MENSAJES_DIARIOS = [
    "¡Tus tropas aguardan órdenes en Calradia! Es hora de continuar tu campaña.",
    "Los mercaderes traen nuevas mercancías a las ciudades de Calradia.",
    "Los Reyes y Lores buscan comandantes audaces para nuevas misiones.",
    "Revisa tus provisiones y la moral de tu compañía en Calradia."
]

def programar_notificacion_diaria_19h():
    """Programa en Android (cuando sea APK) una notificación diaria a las 19:00."""
    try:
        from jnius import autoclass
        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        Context = autoclass("android.content.Context")
        Intent = autoclass("android.content.Intent")
        PendingIntent = autoclass("android.app.PendingIntent")
        AlarmManager = autoclass("android.app.AlarmManager")
        Calendar = autoclass("java.util.Calendar")

        activity = PythonActivity.mActivity
        cal = Calendar.getInstance()
        cal.set(Calendar.HOUR_OF_DAY, 19)
        cal.set(Calendar.MINUTE, 0)
        cal.set(Calendar.SECOND, 0)

        # Si ya pasaron las 19:00 hoy, programarla para mañana a las 19:00
        if cal.getTimeInMillis() <= System.currentTimeMillis() if hasattr(autoclass("java.lang.System"), "currentTimeMillis") else False:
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
        # En Pydroid 3 se ignora sin errores hasta que se compile el APK
        pass

def lanzar_notificacion(root, ancho, titulo, mensaje, color_borde="#c9a050"):
    try:
        from plyer import notification
        notification.notify(title=titulo, message=mensaje, app_name="Warband: Calradia", timeout=5)
    except Exception:
        pass

    banner = tk.Frame(root, bg="#1c1610", bd=2, relief="ridge", highlightbackground=color_borde, highlightthickness=2)
    banner.place(relx=0.5, y=14, anchor="n", width=int(ancho * 0.90))

    tk.Label(banner, text=f"⚔  {titulo.upper()}", bg="#1c1610", fg=color_borde, font=("NotoSerif", 9, "bold"), anchor="w").pack(fill="x", padx=10, pady=(6, 2))
    tk.Label(banner, text=mensaje, bg="#1c1610", fg="#e8dcc5", font=("NotoSerif", 8), anchor="w", justify="left", wraplength=int(ancho * 0.84)).pack(fill="x", padx=10, pady=(0, 8))

    root.after(3600, lambda: banner.destroy() if banner.winfo_exists() else None)
