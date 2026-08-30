from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.usuario import Usuario

def menu_principal():
    archivo_servicio = ArchivoServicio()
    restaurante = Restaurante()

    # Carga inicial de datos persistentes desde JSON
    restaurante.establecer_productos(archivo_servicio.cargar_productos())
    restaurante.establecer_usuarios(archivo_servicio.cargar_usuarios())
    restaurante.establecer_ventas(archivo_servicio.cargar_ventas())

    while True:
        print("\n=== SISTEMA DE GESTIÓN RESTAURANTE APP ===")
        print("1. Registrar usuario")
        print("2. Registrar producto")
        print("3. Listar usuarios")
        print("4. Listar productos")
        print("5. Realizar venta de producto")
        print("6. Consultar ventas por usuario")
        print("7. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            try:
                id_usr = input("Ingrese identificación del usuario: ")
                nombre = input("Ingrese nombre del usuario: ")
                rol = input("Ingrese rol (ej. Cliente, Administrador): ")

                nuevo_usr = Usuario(id_usr, nombre, rol)
                if restaurante.agregar_usuario(nuevo_usr):
                    if archivo_servicio.guardar_usuarios(restaurante.obtener_usuarios()):
                        print("¡Usuario registrado y guardado exitosamente!")
            except ValueError as e:
                print(f"Error al registrar usuario: {e}")

        elif opcion == "2":
            try:
                id_prod = int(input("Ingrese ID del producto: "))
                nombre = input("Ingrese nombre del producto: ")
                precio = float(input("Ingrese precio del producto: "))
                categoria = input("Ingrese categoría: ")
                stock = int(input("Ingrese cantidad inicial de stock: "))

                nuevo_prod = Producto(id_prod, nombre, precio, categoria, stock)
                if restaurante.agregar_producto(nuevo_prod):
                    if archivo_servicio.guardar_productos(restaurante.obtener_productos()):
                        print("¡Producto registrado y guardado exitosamente!")
            except ValueError as e:
                print(f"Error al registrar producto: {e}")

        elif opcion == "3":
            usuarios = restaurante.obtener_usuarios()
            if not usuarios:
                print("No hay usuarios registrados en el sistema.")
            else:
                print("\n--- LISTA DE USUARIOS ---")
                for u in usuarios:
                    print(u)

        elif opcion == "4":
            productos = restaurante.obtener_productos()
            if not productos:
                print("No hay productos registrados en el sistema.")
            else:
                print("\n--- LISTA DE PRODUCTOS ---")
                for p in productos:
                    print(p)

        elif opcion == "5":
            try:
                id_usr = input("Ingrese identificación del usuario comprador: ")
                id_prod = int(input("Ingrese ID del producto a comprar: "))
                cantidad = int(input("Ingrese cantidad a vender: "))

                if restaurante.vender_producto(id_prod, id_usr, cantidad):
                    # Actualizar persisencia de ambas colecciones afectadas
                    guardado_prod = archivo_servicio.guardar_productos(restaurante.obtener_productos())
                    guardado_vent = archivo_servicio.guardar_ventas(restaurante.obtener_ventas())

                    if guardado_prod and guardado_vent:
                        print("¡Venta completada y registrada en JSON correctamente!")
            except ValueError:
                print("Error: Ingrese números enteros válidos para la ID de producto y la cantidad.")

        elif opcion == "6":
            id_usr = input("Ingrese identificación del usuario a consultar: ").strip()
            usuario = restaurante.buscar_usuario(id_usr)

            if usuario is None:
                print("El usuario solicitado no existe.")
            else:
                ventas = restaurante.consultar_ventas_usuario(id_usr)
                print(f"\n--- VENTAS REGISTRADAS PARA: {usuario.nombre} ({usuario.id_usuario}) ---")
                if not ventas:
                    print("El usuario no registra ninguna compra hasta la fecha.")
                else:
                    for v in ventas:
                        prod = restaurante.buscar_producto(v.producto_codigo)
                        nombre_prod = prod.nombre if prod else f"ID Producto: {v.producto_codigo}"
                        print(f"-> Producto: {nombre_prod} | Cantidad: {v.cantidad}")

        elif opcion == "7":
            print("Cerrando la aplicación...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

if __name__ == "__main__":
    menu_principal() 