from datetime import datetime
from pathlib import Path

estados_validos = ("pendiente" , "listo" ,  "entregado")

estado_nuevo = ["pendiente", "cancelado", "entregado"]

def sumar_extras(*extras):
    return sum(extras)
print(f"Sumar extras: {sumar_extras(4, 15, 30)}")

class Orden:
    def __init__(self, cliente, costo, estado):
        self.cliente = cliente
        self.costo = costo
        self.estado = estado
    
    def resumen(self):
        return f"cliente: {self.cliente}, costo:{self.costo}, estado: {self.estado}"

    def aplicar_descuento(self, porcentaje):
        self.costo *= (100 - porcentaje) / 100
      
ordenes = [Orden("juan", 100, "pendiente"), Orden("Ana", 50, "cancelado"), Orden("José", 75, "entregado")]
ordenes[0].aplicar_descuento(10)
validas = [o.resumen() for o in ordenes if o.estado in estados_validos]
print(validas)
print(datetime.now().strftime("%Y-%m-%d %H:%M"))
print(Path("practicas_19_mini_proyecto_integrador.py").name)






