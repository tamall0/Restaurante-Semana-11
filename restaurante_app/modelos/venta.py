class Venta:
    def __init__(self, usuario_id: str, producto_codigo: int, cantidad: int):
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.cantidad = cantidad

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @usuario_id.setter
    def usuario_id(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El ID del usuario en la venta no puede estar vacío.")
        self._usuario_id = valor.strip()

    @property
    def producto_codigo(self) -> int:
        return self._producto_codigo

    @producto_codigo.setter
    def producto_codigo(self, valor: int) -> None:
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("El código del producto debe ser un entero positivo.")
        self._producto_codigo = valor

    @property
    def cantidad(self) -> int:
        return self._cantidad

    @cantidad.setter
    def cantidad(self, valor: int) -> None:
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("La cantidad vendida debe ser mayor a cero.")
        self._cantidad = valor

    def a_diccionario(self) -> dict:
        return {
            "usuario_id": self._usuario_id,
            "producto_codigo": self._producto_codigo,
            "cantidad": self._cantidad
        }

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Venta":
        try:
            return cls(
                usuario_id=str(datos["usuario_id"]),
                producto_codigo=int(datos["producto_codigo"]),
                cantidad=int(datos["cantidad"])
            )
        except (KeyError, ValueError) as e:
            raise KeyError(f"Datos inválidos o incompletos al reconstruir la Venta: {e}")

    def __str__(self) -> str:
        return f"Usuario ID: {self._usuario_id} | Producto ID: {self._producto_codigo} | Cantidad: {self._cantidad}"