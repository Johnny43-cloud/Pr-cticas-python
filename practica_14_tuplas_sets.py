estados_validos = ("pendiente", "en_proceso", "entregado")

tecnicos_ayer = ["Johan", "Luis", "Johan", "Ana"]
tecnicos_hoy = ["Ana", "Carlos", "Luis", "Carlos"]

unicos_ayer = set(tecnicos_ayer)
unicos_hoy = set(tecnicos_hoy)

print("Estados permitidos:", estados_validos)
print("Sin repetir hoy:", unicos_hoy)
print("Vinieron ambos días:", unicos_ayer & unicos_hoy)
print("Solo vinieron hoy:", unicos_hoy - unicos_ayer)
print("Total distintos entre los dos días:", len(unicos_ayer | unicos_hoy))

nuevo_estado = "cancelado"
if nuevo_estado in estados_validos:
  print("Estado aceptado:", nuevo_estado)
else:
  print("Estado rechazado:", nuevo_estado)
