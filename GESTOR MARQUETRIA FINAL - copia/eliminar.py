from utilidades import cargar_clientes, guardar_clientes

def eliminar_cliente():
    """
Elimina un cliente de la lista de clientes según el ID y el nombre del cliente proporcionados.
    Solicita al usuario que ingrese el ID y el nombre del cliente y luego busca un cliente coincidente en la lista de clientes cargados.
    Si se encuentra una coincidencia, el cliente se elimina de la lista y se guarda la lista actualizada.
    Imprime un mensaje de confirmación si el cliente fue eliminado, o un mensaje de error si no se encontró el cliente.
    Devoluciones:
        Ninguno
    """
    id_cliente = input("ID del cliente a eliminar: ")
    nombre = input("Nombre del cliente: ")
    clientes = cargar_clientes()
    nuevos_clientes = []
    eliminado = False

    for cliente in clientes:
        if cliente[0] == id_cliente and cliente[1].lower() == nombre.lower():
            eliminado = True
        else:
            nuevos_clientes.append(cliente)

    if eliminado:
        guardar_clientes(nuevos_clientes)
        print("🗑️ Cliente eliminado.")
    else:
        print("❌ Cliente no encontrado.")
