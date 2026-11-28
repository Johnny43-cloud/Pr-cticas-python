import json

ARCHIVO = "/tmp/contactos.json"

def cargar_datos():
    try:
        with open(ARCHIVO,"r", encoding="utf-8") as f:
            datos = json.load(f)
            return datos if isinstance(datos,list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_datos(contactos):
    with open(ARCHIVO,"w",encoding="utf8") as f:
        json.dump(contactos, f, indent=4, ensure_ascii=False)

def pedir_texto(mensaje):
    while True:
        texto = input(mensaje)
        if texto == "":
            print("El campo no puede estar vacío ")
        else:
            return texto

contactos = cargar_datos()

while True:
    print("\n1. Agregar contactos")
    print("2. Ver todos los contactos")
    print("3. Buscar contacto por nombre")
    print("4. Eliminar contacto")
    print("5. Salir")
    opcion = input("Elige una opcion (1-5):\n").strip()

    if opcion == "1":
        nombre = pedir_texto("Ingrese el nombre del contacto:\n")
        telefono = pedir_texto("Ingrese el número de telefono:\n")
        categoria = pedir_texto("categoria. (ej: amigo, familia , trabajo):\n")
        item = {"nombre": nombre ,"telefono":telefono ,"categoria":categoria}
        contactos.append(item)
        guardar_datos(contactos)
        print("Contactos guardados correctamente ")

    elif opcion == "2":
        if len(contactos) == 0:
            print("No hay contactos registrados")
        else:
            print("\n --- LISTA DE CONTACTOS ---")
            for i, c in enumerate(contactos, start=1):
                print(f"{i}. {c['nombre']} | Tel: {c['telefono']} | Cat: {c['categoria']}")

    elif opcion == "3":
        if len(contactos) == 0:
            print("No hay contactos registrados")
        else:
            busqueda = pedir_texto("Nombre a buscar:\n").lower()
            encontrado = False
            for c in contactos:
                if busqueda in c["nombre"].lower():
                    print(f"{i}. {c['nombre']} | Tel: {c['telefono']} | Cat: {c['categoria']}")
                    encontrado = True
                if not encontrado:
                    print("No se encontraron contactos con ese nombre")

    elif opcion == "4":
        if len(contactos) == 0:
            print("No hay contactos registrados")
        else:
            for i, c in enumerate(contactos, start=1):
                print(f"{i}. {c['nombre']} | Tel: {c['telefono']} | Cat: {c['categoria']}")
            try:
                num = int(input("Número del contacto a eliminar:\n"))
                if 1 <= num <= len(contactos):
                    eliminado = contactos.pop(num - 1)
                    guardar_datos(contactos)
                    print(f"contacto '{eliminado['nombre']}' Eliminado correctamente")
                else:
                    print("Numero fuera de rango")
            except ValueError:
                print("Error: Ingresa un número válido")

    elif opcion == "5":
        print("Saliendo del sistema. ¡Hasta luego!")
        break
    else:
        print("Opcion inválida. Elige entre 1 y 5.")
      
                
                      
                
            
                
                










              

