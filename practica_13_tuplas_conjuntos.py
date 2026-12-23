
estados_fijos = ("pendiente", "en_proceso", "entregados")
print("Primer estado:", estados_fijos[0])


clientes_hoy = ["Johnny", "ana", "martha", "luis", "luisa"]
clientes_unicos = set(clientes_hoy)
print("Sin repetidos:", clientes_unicos)
print("total unicos:", len(clientes_unicos))


equipos_ayer = {"laptop", "impresora", "router"}
equipos_hoy = {"laptop", "monitor"}
print("En ambos dias:", equipos_ayer & equipos_hoy)
