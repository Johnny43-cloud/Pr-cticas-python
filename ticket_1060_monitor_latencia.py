servidores = []

while True:
    print("\n1. Registrar ping del servidor")
    print("2. Ver estado de la red")
    print("3. Salir")
    opcion = input("Elige entre (1-3):\n").strip()

    if opcion == "1":
        nombre = input("Ingrese el nombre del servidor:\n")
        try:
            ping = int(input("ingrese el numero de su ping:\n"))
            if ping > 0:
                item = {"nombre":nombre , "ping":ping}
                estado = ping 
                servidores.append(item)
                print("se ha guardado exitosamente en el servidor")
            else:
                print("Error: el numero del ping debe ser mayor a 0")
        except ValueError:
            print("Error: Ingrese un número entero válido")

    elif opcion == "2":
        if len(servidores) == 0:
            print("No se ha registrado ningún servidor")
        else:
            print("\n --- LISTA DEL SERVIDOR ----")
            for i, item in enumerate(servidores, start=1):
                ping = item['ping']
                if ping < 80:
                    estado = "optimo"
                elif 80 <= ping <= 150:
                    estado = "lento"
                elif ping > 150:
                    estado = "critico"
                print(f"{i}. nombre : {item['nombre']} | ping: {item['ping']} | estado: {estado}")
                  
    elif opcion == "3":
        print("Saliendo del sistema. ¡Hasta luego!")
        break
    else:
        print("Opcion inválida. Elige entre 1 y 3.")
