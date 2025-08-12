# funcion para eliminar la orden de compra ya realizada y guardarla en un archivo buscandola por 
# ID de orden generada en la funcion crear_orden_compra.py

from utilidades import cargar_ordenes, guardar_ordenes

def eliminar_orden_compra():
    """
    Elimina una orden de compra identificada por su ID.
    Solicita al usuario el ID de la orden de compra a eliminar, busca la orden en la lista de órdenes cargadas,
    la elimina si existe y guarda los cambios. Informa al usuario si la orden fue eliminada exitosamente o si no se encontró.
    Requiere que existan las funciones `cargar_ordenes()` y `guardar_ordenes(ordenes)` para la gestión de las órdenes.
    """
    id_orden = input("ID de la orden de compra a eliminar: ")
    
    # Cargar órdenes de compra
    ordenes = cargar_ordenes()
    
    # Buscar la orden por ID
    orden_encontrada = None
    for orden in ordenes:
        if orden[0] == id_orden:
            orden_encontrada = orden
            break
    
    if not orden_encontrada:
        print("❌ Orden de compra no encontrada.")
        return
    
    # Eliminar la orden
    ordenes.remove(orden_encontrada)
    
    # Guardar los cambios
    guardar_ordenes(ordenes)
    
    print("✅ Orden de compra eliminada exitosamente.")
    