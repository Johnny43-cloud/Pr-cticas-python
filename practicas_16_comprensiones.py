lista_precios = [20, 50, 80 , 120]
nombres = ['ana', 'luis', 'erick']
resultado = {nombre.capitalize(): len(nombre) for nombre in nombres}
Precios_filtrados = [precio * 0.9 for precio in lista_precios if precio >= 50]
print(f"Resultado lista de nombre: {resultado}")
print(f"Precios filtrados: {Precios_filtrados}")


