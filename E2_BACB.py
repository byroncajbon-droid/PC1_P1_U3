# TUPLAS EN PYTHON
#Byron Bolaj

# CREAMOS UN TUPLA DE TUPLAS, CASA UNA CON NOMBRE Y PERECIO DE PRODUCTO
productos = (("Camara fotos", 12000), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120),
            ("Camara", 13000), ("Hipone", 20000), ("Telefono", 2500), ("Reloj", 1200),
             ("PS5", 65000), ("Consola", 45000))

# MOSTRAMOS TITULO DEL LISTADO
print("\nLista de productos tecnológicos disponibles. ")

# RECORREMOS LA TUPLA PRINCIPAL CON UN CICLO
for producto, precio in productos:
    # IMPRIMIMOS CADA PRODUCTO CN SU PRECIO FORMATEADO
    print(f" {producto}: Q {precio}")