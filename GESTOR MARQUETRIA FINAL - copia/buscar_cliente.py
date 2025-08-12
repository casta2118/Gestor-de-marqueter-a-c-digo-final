# funcion para busvar cliente por id o nombre
#         Actualiza el archivo 'clientes.txt' eliminando la entrada del cliente especificado.
from utilidades import cargar_clientes

def buscar_cliente(id_cliente, nombre_cliente):
    """
    Busca un cliente en la lista de clientes utilizando el ID y el nombre,
    ignorando mayúsculas, minúsculas y espacios adicionales en el nombre.

    Args:
        id_cliente (str): El identificador único del cliente a buscar.
        nombre_cliente (str): El nombre del cliente a buscar.

    Returns:
        list or None: Retorna la información del cliente como una lista si se encuentra,
        de lo contrario retorna None.
    """
    clientes = cargar_clientes()
    nombre_cliente = nombre_cliente.strip().lower()  # Limpiar espacios y convertir a minúsculas

    for cliente in clientes:
        if cliente[0] == id_cliente and cliente[1].strip().lower() == nombre_cliente:
            return cliente
    return None
