from utilidades import cargar_clientes, guardar_clientes

def registrar_cliente():
    """
    Registra un nuevo cliente solicitándole al usuario los detalles del cliente (ID, nombre, correo electrónico y teléfono).
    Comprueba si ya existe un cliente con el ID y el nombre proporcionados; si es así, notifica al usuario y cancela.
    Si el cliente no existe, agrega el nuevo cliente a la lista de clientes y guarda la lista actualizada.
    Indicaciones:
        - ID del cliente: El identificador único del cliente.
        - Nombre: El nombre del cliente.
        - Correo electrónico: Dirección de correo electrónico del cliente.
        - Teléfono: Número de teléfono del cliente.
    Efectos secundarios:
        - Imprime mensajes a la consola sobre el estado del registro.
        - Actualiza el almacenamiento persistente de clientes vía guardar_clientes.
    Dependencias:
        - buscar_cliente(id_cliente, nombre): Comprueba si hay un cliente existente.
        - cargar_clientes(): Carga la lista actual de clientes.
        - guardar_clientes(clientes): Guarda la lista actualizada de clientes.
    """
    id_cliente = input("ID del cliente: ")
    nombre = input("Nombre: ")
    email = input("Email: ")
    telefono = input("Teléfono: ")

    if buscar_cliente(id_cliente, nombre) is not None:
        print("❌ Ya existe un cliente con ese ID y nombre.")
        return

    clientes = cargar_clientes()
    clientes.append([id_cliente, nombre, email, telefono])
    guardar_clientes(clientes)
    print("✅ Cliente registrado.")
    
from utilidades import buscar_cliente  # Importación al final para evitar circularidad