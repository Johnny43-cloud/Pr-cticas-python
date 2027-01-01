from datetime import datetime, timedelta

formato = "%Y-%m-%d %H:%M"
inicio = datetime.strptime("2026-12-30 12:00", formato)
desplazada = inicio + timedelta(hours=13)
fin = datetime.strptime("2027-01-01  16:00", formato)
diferencia = fin - inicio
print(f"{desplazada}")
print(f"{diferencia}")
print(diferencia.days)
print(fin > inicio)
print(fin < inicio)
print(inicio.year, inicio.month, inicio.day, inicio.weekday())
