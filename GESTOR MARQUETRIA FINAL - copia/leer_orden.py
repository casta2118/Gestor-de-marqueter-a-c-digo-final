# funcion para leer orden de compra ya realizada y mostrarla en pantalla


from utilidades import cargar_ordenes, buscar_cliente

# Función para leer una orden de compra ya realizada y mostrarla en pantalla

# Leer orden de compra
def leer_orden_compra():    
    """
    Solicita al usuario el ID de una orden de compra, busca y muestra los detalles de la orden y la información del cliente asociado.
    El flujo de la función es el siguiente:
    1. Solicita al usuario el ID de la orden de compra.
    2. Carga todas las órdenes de compra disponibles.
    3. Busca la orden correspondiente al ID ingresado.
    4. Si la orden existe, muestra sus detalles.
    5. Busca y muestra la información del cliente asociado a la orden.
    6. Si la orden o el cliente no se encuentran, muestra un mensaje de error.
    Requiere que existan las funciones auxiliares `cargar_ordenes()` y `buscar_cliente(id_cliente, nombre_cliente)`.
    """
    id_orden = input("ID de la orden de compra: ")
    
    # Cargar órdenes de compra
    ordenes = cargar_ordenes()
    
    # Buscar la orden por ID
    orden_encontrada = None
    for orden in ordenes:
        if orden[0] == id_orden:
            orden_encontrada = orden
            break
    
    if not orden_encontrada:
        print(" Orden de compra no encontrada.")
        return
    
    # Mostrar detalles de la orden
    print("\n--- Detalles de la Orden de Compra ---")
    print(f"ID de la Orden: {orden_encontrada[0]}")
    print(f"ID del Cliente: {orden_encontrada[1]}")
    print(f"Nombre del Cliente: {orden_encontrada[2]}")
    print(f"Descripción: {orden_encontrada[3]}")
    print(f"Cantidad: {orden_encontrada[4]}")
    print(f"Medidas: {orden_encontrada[5]}")
    print(f"Medio de Pago: {orden_encontrada[6]}")
    
    # Buscar y mostrar información del cliente
    cliente = buscar_cliente(orden_encontrada[1], orden_encontrada[2])
    
    if cliente:
        print("\n--- Información del Cliente ---")
        print(f"ID del Cliente: {cliente[0]}")
        print(f"Nombre: {cliente[1]}")
        print(f"Email: {cliente[2]}")
        print(f"Teléfono: {cliente[3]}")
    else:
        print(" Información del cliente no encontrada.")