from typing import List, Optional
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta

class Restaurante:
    def __init__(self):
        self._productos: List[Producto] = []
        self._usuarios: List[Usuario] = []
        self._ventas: List[Venta] = []

    # --- Métodos de Inicialización ---
    def establecer_productos(self, productos: List[Producto]) -> None:
        self._productos = productos

    def establecer_usuarios(self, usuarios: List[Usuario]) -> None:
        self._usuarios = usuarios

    def establecer_ventas(self, ventas: List[Venta]) -> None:
        self._ventas = ventas

    # --- Consultas Generales ---
    def obtener_productos(self) -> List[Producto]:
        return self._productos

    def obtener_usuarios(self) -> List[Usuario]:
        return self._usuarios

    def obtener_ventas(self) -> List[Venta]:
        return self._ventas

    # --- Búsquedas por ID ---
    def buscar_producto(self, id_producto: int) -> Optional[Producto]:
        for p in self._productos:
            if p.id_producto == id_producto:
                return p
        return None

    def buscar_usuario(self, id_usuario: str) -> Optional[Usuario]:
        for u in self._usuarios:
            if u.id_usuario == id_usuario:
                return u
        return None

    # --- Gestión de Productos y Usuarios ---
    def agregar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.id_producto) is not None:
            print(f"Error: Ya existe un producto registrado con el ID {producto.id_producto}.")
            return False
        self._productos.append(producto)
        return True

    def agregar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.id_usuario) is not None:
            print(f"Error: Ya existe un usuario registrado con el ID {usuario.id_usuario}.")
            return False
        self._usuarios.append(usuario)
        return True

    # --- Operación Principal: Venta ---
    def vender_producto(self, codigo_producto: int, identificacion_usuario: str, cantidad: int) -> bool:
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None:
            print(f"Error de Venta: El usuario con ID '{identificacion_usuario}' no existe.")
            return False

        if producto is None:
            print(f"Error de Venta: El producto con ID {codigo_producto} no existe.")
            return False

        if cantidad <= 0:
            print("Error de Venta: La cantidad solicitada debe ser mayor a cero.")
            return False

        if producto.stock < cantidad:
            print(f"Error de Venta: Stock insuficiente del producto '{producto.nombre}'. Disponible: {producto.stock}, Solicitado: {cantidad}.")
            return False

        try:
            # Descontar stock del producto
            producto.vender(cantidad)
            # Registrar transacción
            nueva_venta = Venta(usuario.id_usuario, producto.id_producto, cantidad)
            self._ventas.append(nueva_venta)
            return True
        except ValueError as e:
            print(f"Error al realizar la venta: {e}")
            return False

    # --- Consultas Específicas ---
    def consultar_ventas_usuario(self, identificacion_usuario: str) -> List[Venta]:
        """Filtra y devuelve únicamente las ventas pertenecientes al usuario consultado."""
        ventas_usuario: List[Venta] = []
        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)
        return ventas_usuario