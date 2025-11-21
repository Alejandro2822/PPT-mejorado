import time
from plyer import notification

# Esperar 15 minutos
time.sleep(15 * 60)

# Mostrar notificación
notification.notify(
    title='⏰ ¡Hora de cenar!',
    message='Levantate y andá a cenar 🥘',
    timeout=10  # en segundos
)
import time
from plyer import notification
import platform
import os

# Esperar 15 minutos
time.sleep(15 * 60)

# Mostrar notificación
notification.notify(
    title='⏰ ¡Hora de cenar!',
    message='Levantate y andá a cenar 🥘',
    timeout=10
)

# ..........................................................
# Reproducir un sonido (funciona en Windows, macOS y Linux)
# ..................................................


sistema = platform.system()

if sistema == 'Windows':
    import winsound
    winsound.Beep(1000, 1000)  # frecuencia, duración
elif sistema == 'Darwin':
    os.system('afplay /System/Library/Sounds/Glass.aiff')
else:
    os.system('paplay /usr/share/sounds/freedesktop/stereo/complete.oga')

# Fin del script
