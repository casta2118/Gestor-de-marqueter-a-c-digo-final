# funcion para eliminar una factura con orden de compra sin solicitr id
from utilidades import cargar_ordenes, cargar_clientes

def eliminar_factura():
    """
    Elimina una factura de la lista de órdenes de compra.
    Solicita al usuario el ID de la orden de compra asociada a la factura que se desea eliminar.
    Si la orden se encuentra, se elimina de la lista y se actualiza el archivo 'ordenes.txt'.
    Requiere las funciones auxiliares `cargar_ordenes()` y `cargar_clientes()`.
    """
    id_orden = input("Ingrese el ID de la orden de compra asociada a la factura a eliminar: ")
    
    # Cargar órdenes de compra
    ordenes = cargar_ordenes()
    
    # Buscar y eliminar la orden por ID
    for i, orden in enumerate(ordenes):
        if orden[0] == id_orden:
            del ordenes[i]
            break
    else:
        print("❌ Orden de compra no encontrada.")
        return
    
    # Guardar las órdenes actualizadas en el archivo
    with open("ordenes.txt", "w") as f:
        for orden in ordenes:
            f.write(",".join(orden) + "\n")
    
    print("✅ Factura eliminada exitosamente.")
