from utilidades import buscar_cliente

def consultar_cliente():
    """
 Solicita al usuario que ingrese un ID y nombre de cliente, busca al cliente utilizando la información proporcionada,
    y muestra los detalles del cliente si se encuentran.

    La función interactúa con el usuario a través de la consola, solicitando el ID y el nombre del cliente.
    Luego llama a la función 'buscar_cliente' para buscar al cliente.
    Si se encuentra al cliente, se imprimen sus datos (DNI, nombre, correo electrónico y teléfono).
    Si no se encuentra, se muestra un mensaje que indica que no se encontró el cliente.
    """
    id_cliente = input("ID del cliente: ")
    nombre = input("Nombre del cliente: ")
    cliente = buscar_cliente(id_cliente, nombre)
    if cliente:
        print(f"✅ Cliente encontrado: ID: {cliente[0]}, Nombre: {cliente[1]}, Email: {cliente[2]}, Teléfono: {cliente[3]}")
    else:
        print("❌ Cliente no encontrado.")