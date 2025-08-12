# funcion para crear una orden de compra con un cliente existente y registrar la orden en un archivo generando un consecutivo
# from utilidades import buscar_cliente

from utilidades import cargar_clientes, guardar_clientes

def crear_orden_compra():
    """
  Crea una orden de compra para un cliente existente.
    Solicita al usuario la identificación del cliente, el nombre del cliente, las medidas opcionales y el método de pago.
    Busca el cliente en la lista de clientes cargados. Si se encuentra el cliente, pide pedido.
    descripción y cantidad, luego guarda los detalles del pedido en 'ordenes.txt'. Si no se encuentra el cliente,
    muestra un mensaje de error y cancela la operación.
    Devoluciones:
        Ninguno
    """
    id_cliente = input("ID del cliente: ")
    nombre_cliente = input("Nombre del cliente: ")
    medidas = input("Medidas (opcional): ")
    medio_pago = input("Medio de pago: ")

    # Cargar clientes y buscar el cliente
    clientes = cargar_clientes()
    cliente_encontrado = None

    for cliente in clientes:
        if cliente[0] == id_cliente and cliente[1].lower() == nombre_cliente.lower():
            cliente_encontrado = cliente
            break

    if not cliente_encontrado:
        print("❌ Cliente no encontrado.")
        return

    # Crear la orden de compra
    orden_id = len(clientes) + 1  # Generar un ID de orden basado en el número de clientes
    descripcion = input("Descripción de la orden: ")
    cantidad = input("Cantidad: ")
    
    # Guardar la orden en un archivo (ordenes.txt)
    with open("ordenes.txt", "a") as f:
        f.write(f"{orden_id},{id_cliente},{nombre_cliente},{descripcion},{cantidad},{ medidas},{medio_pago}\n")
    
    print(f"✅ Orden de compra {orden_id} creada para {nombre_cliente}.")
