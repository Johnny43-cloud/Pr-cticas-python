class NombreClase:    #es el molde (en CamelCase, empezando con mayúscula).
    def __init__(self, dato):    #corre solo cuando creas un objeto nuevo y guarda sus datos dentro de self (self representa a ese objeto concreto).
        self.dato = dato
      
    def accion(self):    #es un método (una función que vive dentro de la clase y usa los datos guardados en self)
        return f"dato: {self, dato}"

======================================================>

class OrdenTaller:
    def __init__(self, cliente, equipo, costo):
        self.cliente = cliente
        self.equipo = equipo 
        self.costo = costo

    def resumen(self):
        return f"cliente: {self.cliente}, {self.equipo}: {self.costo}"
    def aplicar_descuento(self, porcentaje):
        self.costo *= (100 - porcentaje) / 100
objeto1 = OrdenTaller(cliente="Juan" , equipo="ventilador" , costo=15)
objeto1.aplicar_descuento(10)
objeto2 = OrdenTaller(cliente="jose" , equipo="Playstation5" , costo=600)
print(objeto1.resumen())
print(objeto2.resumen())
  

