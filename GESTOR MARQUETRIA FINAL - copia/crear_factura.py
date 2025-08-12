# funcion para crear una factura a partir de una orden de compra ya realizada y guardarla en un archivo
from utilidades import cargar_ordenes, buscar_cliente   

def crear_factura():
    """
    Crea una factura a partir de una orden de compra ya realizada.
    Solicita al usuario el ID de la orden de compra, busca la orden en la lista de órdenes cargadas,
    y si se encuentra, genera una factura con los detalles de la orden y la información del cliente asociado.
    La factura se guarda en un archivo 'facturas.txt'.
    Requiere las funciones auxiliares `cargar_ordenes()` y `buscar_cliente(id_cliente, nombre_cliente)`.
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
        print("❌ Orden de compra no encontrada.")
        return
    
    # Buscar información del cliente
    cliente = buscar_cliente(orden_encontrada[1], orden_encontrada[2])
    
    if not cliente:
        print("❌ Información del cliente no encontrada.")
        return
    
    # Crear la factura
    factura = f"Factura ID: {id_orden}\n"
    factura += f"Cliente: {cliente[1]} (ID: {cliente[0]})\n"
    factura += f"Descripción: {orden_encontrada[3]}\n"
    factura += f"Cantidad: {orden_encontrada[4]}\n"
    factura += f"Medidas: {orden_encontrada[5]}\n"
    factura += f"Medio de Pago: {orden_encontrada[6]}\n"
    
    # Guardar la factura en un archivo
    with open("facturas.txt", "a") as f:
        f.write(factura + "\n")
    
    print("✅ Factura creada exitosamente.")

    