# utilidades.py se encarga de manejar la carga y guardado de clientes y órdenes,
# así como de realizar búsquedas y eliminaciones de clientes y órdenes.


import os

ARCHIVO = "clientes.txt"

# Cargar clientes

def cargar_clientes():
    """
 Carga los datos del cliente desde un archivo si existe.

Comprueba si el archivo especificado por la variable global ARCHIVO existe. Si no existe, imprime un mensaje indicando que no hay clientes registrados y devuelve una lista vacía.
Si el archivo existe, lee cada línea, elimina los espacios en blanco, divide la línea por comas y devuelve una lista de datos del cliente.

Devuelve:
lista: Una lista de listas, donde cada lista interna contiene los campos de datos del cliente como cadenas.
    """


    if not os.path.exists(ARCHIVO):
        print("No hay clientes registados.")
        return []
    with open(ARCHIVO, "r") as f:
        return [linea.strip().split(",") for linea in f]
    
# guardar clientes
    
def guardar_clientes(clientes):
    """
    Guarda una lista de clientes en un archivo.

    Cada cliente debe ser una secuencia de valores (por ejemplo, una lista o tupla),
    los cuales serán convertidos a una cadena separada por comas y escritos en una línea del archivo.

    Args:
        clientes (list): Lista de clientes, donde cada cliente es una secuencia de valores.

    Nota:
        La variable global ARCHIVO debe estar definida con la ruta del archivo donde se guardarán los datos.
    """
    with open(ARCHIVO, "w") as f:
        for cliente in clientes:
            f.write(",".join(cliente) + "\n")




# cargar ordenes



def cargar_ordenes():
    """
 Carga órdenes de compra desde el archivo 'ordenes.txt'.

    Comprueba si el archivo 'ordenes.txt' existe en el directorio actual. Si no existe,
    imprime un mensaje indicando que no hay órdenes de compra registradas y devuelve una lista vacía.
    Si el archivo existe, lee cada línea, elimina los espacios en blanco, divide la línea por comas y devuelve una lista
    de estas listas representan los pedidos.

    Devoluciones:
        lista: una lista de pedidos, donde cada pedido se representa como una lista de cadenas.
    """
    if not os.path.exists("ordenes.txt"):
        print("No hay órdenes de compra registradas.")
        return []
    with open("ordenes.txt", "r") as f:
        return [linea.strip().split(",") for linea in f]
    

# guardar ordenes

def guardar_ordenes(ordenes):
    """
    Guarda una lista de órdenes en un archivo de texto.

    Cada orden debe ser una secuencia de elementos (por ejemplo, una lista o tupla de strings).
    Las órdenes se escriben en el archivo 'ordenes.txt', una por línea, con los elementos separados por comas.

    Args:
        ordenes (list): Lista de órdenes, donde cada orden es una secuencia de strings.

    Raises:
        IOError: Si ocurre un error al escribir en el archivo.
    """
    with open("ordenes.txt", "w") as f:
        for orden in ordenes:
            f.write(",".join(orden) + "\n")


# Consultar clientes 

            
def buscar_cliente(id_cliente, nombre_cliente):
    """
    Busca un cliente en la lista de clientes utilizando el ID y el nombre.

    Args:
        id_cliente (str): El identificador único del cliente a buscar.
        nombre_cliente (str): El nombre del cliente a buscar.

    Returns:
        list or None: Retorna la información del cliente como una lista si se encuentra,
        de lo contrario retorna None.
    """
    clientes = cargar_clientes()
    for cliente in clientes:
        if cliente[0] == id_cliente and cliente[1] == nombre_cliente:
            return cliente
    return None


# Consultar órdenes

def buscar_orden(id_orden):
    """
    Busca una orden por su identificador en la lista de órdenes cargadas.

    Args:
        id_orden: El identificador de la orden a buscar.

    Returns:
        La orden correspondiente si se encuentra (como una lista o tupla), o None si no existe una orden con ese identificador.
    """
    ordenes = cargar_ordenes()
    for orden in ordenes:
        if orden[0] == id_orden:
            return orden
    return None



# Eliminar cliente


def eliminar_cliente(id_cliente, nombre_cliente):
    """
    Elimina un cliente de la lista de clientes utilizando su ID y nombre.
    Args:
        id_cliente (str or int): El identificador único del cliente a eliminar.
        nombre_cliente (str): El nombre del cliente a eliminar.
    Returns:
        None
 Efectos secundarios:
        - Imprime un mensaje indicando si el cliente fue eliminado exitosamente o si no fue encontrado.
        - Actualiza la lista de clientes almacenada persistentemente.
    Nota:
        Esta función depende de las funciones `cargar_clientes`, `buscar_cliente` y `guardar_clientes`.
    """
    clientes = cargar_clientes()
    cliente_encontrado = buscar_cliente(id_cliente, nombre_cliente)
    
    if not cliente_encontrado:
        print("❌ Cliente no encontrado.")
        return
    
    clientes.remove(cliente_encontrado)
    guardar_clientes(clientes)
    print("✅ Cliente eliminado exitosamente.") 