import math

lecturas= [45.5 , 82.0, float("inf"), -15.0, 95.3, float("nan"), 68.0]

normales = 0
errores = 0
alertas = 0

for temp in lecturas:
    if not math.isfinite(temp):
        print("Sensor dañado: lectura inválida")
        errores += 1
        
    elif temp < 0 or temp > 120:
        print(f"Alerta fisica ({temp}°C) fuera de rango")
        alertas +=1
        
    elif temp >= 80:
        print(f"Critico ({temp}°C) sobrecalentamiento")
        alertas += 1
        
    else:
        print(f"Normal ({temp}°C) operando bien")
        normales += 1
    print()
print("================================>")

print(f"lecturas normales: {normales}")
print(f"Numero de errores: {errores}")
print(f"Numero de alertas: {alertas}")
        



