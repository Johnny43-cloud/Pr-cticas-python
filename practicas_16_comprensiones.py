lista_precios = [20, 50, 80 , 120]
nombres = ['ana', 'luis', 'erick']
resultado = {nombre.capitalize(): len(nombre) for nombre in nombres}
Precios_filtrados = [precio * 0.9 for precio in lista_precios if precio >= 50]
print(f"Resultado lista de nombre: {resultado}")
print(f"Precios filtrados: {Precios_filtrados}")

=====================================================>

from datetime import datetime, timedelta  # Trae datetime (fechas/horas) y timedelta (duraciones) desde el módulo datetime.
from pathlib import Path  # Trae la clase Path (con P mayúscula) para manejar rutas y nombres de archivos.
ahora = datetime.now()  # Lee la fecha y hora actual del reloj del teléfono y la guarda en la variable ahora.
mañana = ahora + timedelta(days=1)  # Suma una duración de 1 día a ahora, cuidando cambios de mes y año.
ruta = Path("practicas_17_modulos.py")  # Convierte el texto en un objeto Path para poder inspeccionar el archivo.
print(ahora.strftime("%Y-%m-%d %H:%M"))  # Pasa ahora a texto ordenado: año (%Y), mes (%m), día (%d), hora 24h (%H) y minuto (%M).
print(mañana.strftime("%Y-%m-%d %H:%M"))  # Pasa mañana a texto con ese mismo formato y lo muestra en pantalla.
print(ruta.name)  # Muestra el nombre completo del archivo junto con su extensión (practicas_17_modulos.py).
print(ruta.suffix)  # Muestra solo la extensión del archivo (.py).
