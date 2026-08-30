import json
import os
from typing import List, TypeVar, Callable, Any
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta

T = TypeVar('T')

class ArchivoServicio:
    def __init__(self, 
                 ruta_productos: str = "datos/productos.json", 
                 ruta_usuarios: str = "datos/usuarios.json", 
                 ruta_ventas: str = "datos/ventas.json"):
        self.ruta_productos = ruta_productos
        self.ruta_usuarios = ruta_usuarios
        self.ruta_ventas = ruta_ventas

    def _cargar_coleccion(self, ruta: str, transformador: Callable[[dict], T]) -> List[T]:
        """Método auxiliar genérico para leer archivos JSON y convertir a objetos del dominio."""
        if not os.path.exists(ruta):
            return []

        try:
            with open(ruta, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
                if not isinstance(datos, list):
                    print(f"Error: El archivo {ruta} no contiene una lista válida.")
                    return []

                objetos = []
                for item in datos:
                    try:
                        obj = transformador(item)
                        objetos.append(obj)
                    except (KeyError, ValueError) as e:
                        print(f"Advertencia: Se omitió un registro corrupto en {ruta} ({e}).")
                return objetos

        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print(f"Error: El archivo {ruta} no contiene un formato JSON válido.")
            return []
        except PermissionError:
            print(f"Error: No se tienen permisos para acceder al archivo {ruta}.")
            return []

    def _guardar_coleccion(self, ruta: str, coleccion: List[Any]) -> bool:
        """Método auxiliar genérico para serializar y guardar objetos en un archivo JSON."""
        try:
            directorio = os.path.dirname(ruta)
            if directorio and not os.path.exists(directorio):
                os.makedirs(directorio)

            lista_diccionarios = [item.a_diccionario() for item in coleccion]

            with open(ruta, "w", encoding="utf-8") as archivo:
                json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)
            return True

        except PermissionError:
            print(f"Error: Permiso denegado para escribir en {ruta}.")
            return False
        except Exception as e:
            print(f"Error inesperado al guardar {ruta}: {e}")
            return False

    def cargar_productos(self) -> List[Producto]:
        return self._cargar_coleccion(self.ruta_productos, Producto.desde_diccionario)

    def guardar_productos(self, productos: List[Producto]) -> bool:
        return self._guardar_coleccion(self.ruta_productos, productos)

    def cargar_usuarios(self) -> List[Usuario]:
        return self._cargar_coleccion(self.ruta_usuarios, Usuario.desde_diccionario)

    def guardar_usuarios(self, usuarios: List[Usuario]) -> bool:
        return self._guardar_coleccion(self.ruta_usuarios, usuarios)

    def cargar_ventas(self) -> List[Venta]:
        return self._cargar_coleccion(self.ruta_ventas, Venta.desde_diccionario)

    def guardar_ventas(self, ventas: List[Venta]) -> bool:
        return self._guardar_coleccion(self.ruta_ventas, ventas)