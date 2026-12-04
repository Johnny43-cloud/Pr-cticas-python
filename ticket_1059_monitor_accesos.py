intentos = []

while True:
    print("\n1. Registrar intentos de acceso")
    print("2. Ver historial y alertas de bloqueo")
    print("3. salir")
    opcion = input("Elige una opcion (1-3):\n").strip()
  
    if opcion == "1":
        nombre = input("Ingrese su nombre:\n").strip()
        eleccion = input("Resultado del acceso (1.exitoso | 2. fallido):\n").strip()
        if eleccion == "1":
            resultado = "exitoso"
            item = {"nombre": nombre, "resultado": resultado}
            intentos.append(item)
            print("Intentos guardados")
        elif eleccion == "2":
            resultado = "fallido"
            item = {"nombre":nombre, "resultado": resultado}
            intentos.append(item)
            print("intento guardado")
        else:
            print("Opcion inválida. Elige entre 1 y 2")

    elif opcion == "2":
        if len(intentos) == 0:
            print("No hay intentos registrados")
        else:
            fallido = 0
            for i, item in enumerate(intentos, start=1):
               print(f"{i}. usuario: {item['nombre']} | estado: {item['resultado']}")
               if item["resultado"] == "fallido":
                   fallido += 1
            print(f"Total intentos: {len(intentos)} | fallido: {fallido}")
            if fallido >= 3:
                print("⚠️ALERTA DE SEGURIDAD: posible ataque de fuerza bruta")
    elif opcion == "3":
        print("Saliendo del sistema. ¡Hasta luego!")
        break
    else:
        print("opcion inválida. Elige entre 1 y 3")
                                                              
                
                
              
              
