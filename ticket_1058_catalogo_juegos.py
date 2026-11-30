juegos = []

def pedir_texto(mensaje):
    while True:
        texto = input(mensaje)
        if texto == "":
            print("El campo no puede estar vacío")
        else:
            return texto

def pedir_entero(mensaje,minimo,maximo):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Ingrese solo números enteros")

while True:
    print("\n1. Agregar juego")
    print("2. Ver catálogo numerado")
    print("3. Filtrar por género")
    print("4. Ver puntaje promedio")
    print("5. Salir")
    opcion = input("¿Elige una opcion (1-5):\n").strip()

    if opcion == "1":
        titulo = pedir_texto("Ingrese el titulo del juego:\n")
        genero = pedir_texto("Ingrese el genero a elegir:\n")
        puntaje = pedir_entero("Ingrese el puntaje del (1-10):\n",1 ,10)
        item = {"titulo": titulo, "genero":genero, "puntaje":puntaje}
        juegos.append(item)
        print("Se guardo correctamente el juego")

    elif opcion == "2":
        if len(juegos) == 0:
            print("No hay juegos agregados todavia")
        else:
            print("\n --- LISTA DE JUEGOS ---")
            for i, j in enumerate(juegos, start=1):
                print(f"{i}. {j['titulo']} | {j['genero']} | {j['puntaje']}/10")

    elif opcion == "3":
        if len(juegos) == 0:
            print("No hay juegos agregados todavia")
        else:
            busqueda = pedir_texto("Nombre a buscar:\n").lower()
            encontrado = False
            for j in juegos:
                if busqueda in j["titulo"].lower():
                    print(f"- {j["titulo"]} | {j["genero"]} | {j["puntaje"]}/10")
                    encontrado = True
                if not encontrado:
                    print("No se encontraron juegos con ese titulo")

    elif opcion == "4":
        if not juegos:
            print("No hay juegos agregados todavia")
        else:
            promedio = sum(j["puntaje"]for j in juegos)
            print(f"Promedio general del catálogo: {promedio:.1f}/10")

    elif opcion == "5":
        print("Saliendo del sistema. ¡Hasta luego!")
        break
    else:
        print("Opcion inválida. Elige entre 1 y 5.")
      












              
                
