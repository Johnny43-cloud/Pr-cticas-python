notas = []
def pedir_texto(mensaje):
    while True:
        texto = input(mensaje)
        if texto == "":
            print("El campo no puede estar vacío")
        else:
            return texto
while True:
    print("\n1. Agregar nota")
    print("2. Ver todas las notas")
    print("3. Buscar nota por título")
    print("4. Salir")
    opcion = input("Elige una opcion (1-4):\n")

    if opcion == "1":
        titulo = pedir_texto("Ingrese el titulo de la nota:\n")
        contenido = pedir_texto("Ingrese el contenido a elegir:\n")
        item = {"titulo":titulo, "contenido":contenido}
        notas.append(item)
        print("Notas guardadas correctamente ")

    elif opcion == "2":
        if len(notas) == 0:
            print("No hay notas registradas")
        else:
            print("\n --- LISTA DE NOTAS")
            for i, n in enumerate(notas, start=1):
                print(f"{i}. {n["titulo"]} | {n["contenido"]}")

    elif opcion == "3":
        if len(notas) == 0:
            print("No hay notas registradas")
        else:
            busqueda = pedir_texto("Nombre a buscar:\n").lower()
            encontrado = False
            for n in notas:
                if busqueda in n["titulo"].lower():
                    print(f"- {n["titulo"]} | {n["contenido"]}")
                    encontrado = True
                if not encontrado:
                    print("No se encontraron notas con ese titulo")

    elif opcion == "4":
        print("Saliendo del sistema. ¡Hasta luego! ")
        break
    else:
        print("Opcion inválida. Elige entre 1 y 4.")
                


























