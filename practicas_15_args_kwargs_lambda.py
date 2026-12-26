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
  
# Bloque 1: sumar_extras (*args)
# Empaqueta varios numeros sueltos en una tupla llamada args
# Suma todos los numeros de args y devuelve el total hacia afuera
# Llama a sumar_extras dentro del f-string y muestra el total en pantalla
def sumar_extras(*args):
    return sum(args)
print(f"sumar_extras: {sumar_extras(2, 30)}")
print(f"sumar_extras: {sumar_extras(13, 30, 45, 50)}")


# Bloque 2: mostrar_ficha (**kwargs)
# Empaqueta varios pares clave=valor en un diccionario llamado kwargs
# Recorre cada par (clave y valor) guardado dentro de kwargs
# Imprime cada etiqueta con su dato real en una linea
# Llama a mostrar_ficha pasando cliente, equipo y ciudad
def mostrar_fichas(**kwargs):
    for i, (clave, valor) in enumerate(kwargs.items(), start=1):
        print(f"{i}.{clave}: {valor.capitalize()}")
mostrar_fichas(cliente="juan", equipo="auriculares", ciudad="cuenca")


# Bloque 3: aplicar_descuento (lambda)
# Crea una funcion corta de una sola linea que quita el 10 % al precio
# Llama a aplicar_descuento dentro del f-string y muestra el precio final
aplicar_descuento = lambda precio: precio * 0.10
print(f"Aplicar descuento: {aplicar_descuento(100)}")
