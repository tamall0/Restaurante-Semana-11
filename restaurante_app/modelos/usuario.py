class Usuario:
    def __init__(self, id_usuario: str, nombre: str, rol: str):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.rol = rol

    @property
    def id_usuario(self) -> str:
        return self._id_usuario

    @id_usuario.setter
    def id_usuario(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        self._id_usuario = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def rol(self) -> str:
        return self._rol

    @rol.setter
    def rol(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El rol del usuario no puede estar vacío.")
        self._rol = valor.strip()

    def a_diccionario(self) -> dict:
        return {
            "id_usuario": self._id_usuario,
            "nombre": self._nombre,
            "rol": self._rol
        }

    @classmethod
    def desde_diccionario(cls, datos: dict) -> "Usuario":
        try:
            return cls(
                id_usuario=str(datos["id_usuario"]),
                nombre=datos["nombre"],
                rol=datos["rol"]
            )
        except KeyError as e:
            raise KeyError(f"Clave faltante en el registro de usuario: {e}")

    def __str__(self) -> str:
        return f"ID: {self._id_usuario} | Nombre: {self._nombre} | Rol: {self._rol}"