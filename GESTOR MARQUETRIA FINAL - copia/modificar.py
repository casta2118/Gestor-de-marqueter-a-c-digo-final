from utilidades import cargar_clientes, guardar_clientes, buscar_cliente

def modificar_cliente():
    """
   Modifica la información de un cliente existente en la lista de clientes.
    Solicita al usuario que ingrese el ID y el nombre del cliente para identificar el cliente que desea modificar.
    Si se encuentra al cliente, solicita un nuevo nombre, correo electrónico y número de teléfono, actualiza la información del cliente,
    y guarda los cambios. Si no se encuentra el cliente, notifica al usuario.
    Requiere:
        - Las funciones `cargar_clientes()` y `guardar_clientes(clientes)` a definirse en otro lugar.
        - Se supone que los datos del cliente son una lista de listas, donde cada cliente se representa como
          [id_cliente, nombre, email, telefono].
    Entrada del usuario:
        - id_cliente (str): El ID del cliente a modificar.
        - nombre (str): El nombre del cliente a modificar.
        - nuevo_nombre (str): El nuevo nombre del cliente.
        - nuevo_email (str): El nuevo correo electrónico del cliente.
        - nuevo_telefono (str): El nuevo número de teléfono del cliente.
    Efectos secundarios:
        - Actualiza el almacenamiento de datos del cliente con la información del cliente modificada.
        - Imprime mensajes de estado a la consola.
    """
    id_cliente = input("ID del cliente a modificar: ")
    nombre = input("Nombre del cliente: ")
    clientes = cargar_clientes()
    modificado = False

    for i, cliente in enumerate(clientes):
        if cliente[0] == id_cliente and cliente[1].lower() == nombre.lower():
            print(" Cliente encontrado. Ingresa nuevos datos.")
            nuevo_nombre = input("Nuevo nombre: ")
            nuevo_email = input("Nuevo email: ")
            nuevo_telefono = input("Nuevo teléfono: ")
            clientes[i] = [id_cliente, nuevo_nombre, nuevo_email, nuevo_telefono]
            modificado = True
            break

    if modificado:
        guardar_clientes(clientes)
        print(" Cliente modificado.")
    else:
        print(" Cliente no encontrado.")