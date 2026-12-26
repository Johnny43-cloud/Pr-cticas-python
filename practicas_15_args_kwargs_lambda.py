def nombre(*args):
    for item in args:
        print(item)
#nombre(1, 2, 3)

def honores(**kwargs):
    for i, (clave, valor) in enumerate(kwargs.items(), start=1):
        print(f"{i}{clave}. {valor.capitalize()}")
honores(a="responsabilidad",b="amabilidad",c="respeto")

puntos = lambda x: x * 2
print(f"puntos: {puntos(5)}")
  
