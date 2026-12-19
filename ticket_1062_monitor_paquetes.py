import math

paquetes = [0.88, 70, -50 , 0 , "error", float("inf"), float("nan"), 145.2]

lecturas_invalidas = 0
valido = []

excelente = 0
estable = 0
saturado = 0

for dato in paquetes:
    if not isinstance(dato, (int,float)) or isinstance(dato, bool):
        lecturas_invalidas += 1

    elif not math.isfinite(dato) or dato <= 0:
        lecturas_invalidas += 1

    else:
        valido.append(dato)
        if dato < 50:
            excelente += 1
        elif dato <= 120:
            estable += 1
        else:
            saturado +=1
print(f" Datos excelentes: {excelente}")
print(f" Datos estables : {estable} ")
print(f" Datos saturados: {saturado}")
print(f" Total procesados: {len(paquetes)}")
print(f" Lecturas inválida: {lecturas_invalidas}")
if len(valido) > 0:
    promedio = sum(valido) / len(valido)
    print(f" Promedio valido: {promedio:.2f} ms")
else:
    print("No hubo lecturas válidas")
          
          
  
    
