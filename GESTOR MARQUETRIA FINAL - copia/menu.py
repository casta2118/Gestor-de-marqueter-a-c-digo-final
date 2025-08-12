
'''menu.py
menu.py
Este módulo proporciona un menú interactivo de línea de comandos para la gestión de clientes y órdenes de compra.
Permite al usuario realizar las siguientes operaciones:
- Registrar, consultar, modificar y eliminar clientes.
- Crear, leer, modificar y eliminar órdenes de compra.
Funciones principales:
- eliminar_orden_compra: Función para eliminar una orden de compra.
Este módulo proporciona un menú interactivo para la gestión de clientes y órdenes de compra.
Permite al usuario registrar, consultar, modificar y eliminar clientes, así como crear, leer,
modificar y eliminar órdenes de compra a través de una interfaz de línea de comandos.
Funciones:
- mostrar_menu(): Muestra las opciones disponibles en el menú principal.
- Bucle principal: Solicita al usuario una opción y ejecuta la función correspondiente según la selección.
Importa:
- registrar_cliente: Función para registrar un nuevo cliente.
- consultar_cliente: Función para consultar información de un cliente.
- modificar_cliente: Función para modificar los datos de un cliente.
- eliminar_cliente: Función para eliminar un cliente.
- crear_orden_compra: Función para crear una nueva orden de compra.
- leer_orden_compra: Función para consultar una orden de compra existente.
- modificar_orden_compra: Función para modificar una orden de compra.
- eliminar_orden_compra: Función para eliminar una orden de compra.'''
from registrar import registrar_cliente
from consultar import consultar_cliente
from modificar import modificar_cliente
from eliminar import eliminar_cliente
from orden_crear import crear_orden_compra
from leer_orden  import leer_orden_compra
from modificar_orden import modificar_orden_compra
from eliminar_orden import eliminar_orden_compra
from crear_factura import crear_factura
from utilidades import cargar_clientes, cargar_ordenes
from eliminar_factura import eliminar_factura
from buscar_cliente import buscar_cliente 


# menu para gestionar clientes y órdenes de compra
# menu.py


def mostrar_menu():
    """
   Muestra las opciones del menú principal para el usuario.

    Esta función imprime una lista de opciones numeradas relacionadas con la gestión de clientes y órdenes de compra,
    incluyendo registro, consulta, modificación y eliminación de clientes y pedidos, así como una opción de salida.
    """
    print("\n--- MENÚ ---")
    print("1. Registrar cliente")
    print("2. Consultar cliente")
    print("3. Modificar cliente")
    print("4. Eliminar cliente")
    print("5. Crear orden de compra")
    print("6. Leer orden de compra")
    print("7. Modificar orden de compra")
    print("8. Eliminar orden de compra")   
    print("9. Crear factura") 
    print ("10. eliminar factura")
    print("11. Salir")

while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")
    if opcion == "1":
        registrar_cliente()
    elif opcion == "2":
        consultar_cliente()
    elif opcion == "3":
        modificar_cliente()
    elif opcion == "4":
        eliminar_cliente()
    elif opcion == "5":
        crear_orden_compra()
    elif opcion == "6":
        leer_orden_compra()
    elif opcion == "7":
        modificar_orden_compra()
    elif opcion == "8":
        eliminar_orden_compra()
    elif opcion == "9":
        crear_factura()
    elif opcion == "10":
        eliminar_factura()    
    elif opcion == "11":
        print(" Saliendo del programa...")

        
        break
    else:
        print("  Opción inválida, por favor elige una opción válida.")
    print()  # Línea en blanco para mejor legibilidad entre iteraciones del bucle