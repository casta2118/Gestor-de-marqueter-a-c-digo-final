# funcion paa modificar una orden de compra ya realizada y guardar los cambios en un archivo buscandola por ID de orden generada en la fruncion crear_orden_compra.py

from utilidades import cargar_ordenes, guardar_ordenes, buscar_cliente

def modificar_orden_compra():
    """
    Permite modificar los detalles de una orden de compra existente.
    El usuario debe ingresar el ID de la orden de compra que desea modificar. Si la orden existe,
    se muestran sus detalles actuales y se solicita al usuario que ingrese los nuevos valores para
    cada campo (ID del cliente, producto, cantidad y precio). Si algún campo se deja en blanco,
    ese valor no se modifica. Finalmente, los cambios se guardan y se notifica al usuario.
    Requiere las funciones auxiliares:
        - cargar_ordenes(): para obtener la lista de órdenes de compra.
        - guardar_ordenes(ordenes): para guardar la lista actualizada de órdenes.
    Entradas:
        - ID de la orden de compra a modificar (str)
        - Nuevos valores para cliente_id, producto, cantidad y precio (str, opcional)
    Salidas:
        - Mensaje indicando si la orden fue encontrada y modificada exitosamente o no.
    """
    id_orden = input("ID de la orden de compra a modificar: ")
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
    
    # Mostrar los detalles actuales de la orden
    print("\nDetalles actuales de la orden:")
    print(f"ID: {orden_encontrada[0]}")
    print(f"Cliente ID: {orden_encontrada[1]}")
    print(f"Producto: {orden_encontrada[2]}")
    print(f"Cantidad: {orden_encontrada[3]}")
    print(f"Precio: {orden_encontrada[4]}")
    
    # Modificar los detalles de la orden
    cliente_id = input("Nuevo ID del cliente (dejar en blanco para no modificar): ")
    producto = input("Nuevo producto (dejar en blanco para no modificar): ")
    cantidad = input("Nueva cantidad (dejar en blanco para no modificar): ")
    precio = input("Nuevo precio (dejar en blanco para no modificar): ")
    
    if cliente_id:
        orden_encontrada[1] = cliente_id
    if producto:
        orden_encontrada[2] = producto
    if cantidad:
        orden_encontrada[3] = cantidad
    if precio:
        orden_encontrada[4] = precio
    
    # Guardar los cambios
    guardar_ordenes(ordenes)
    
    print(" Orden de compra modificada exitosamente.")    