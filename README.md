# Restaurante App - Semana 11

Mi nombre es Tayana Maldonado y en este apartado README muestro la evolución del sistema de gestión de restaurante con registro de **ventas**, actualización de **stock** e integración de persistencia completa de tres entidades en formato JSON.

## Estructura del Proyecto

```text
restaurante_app/
│
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Relaciones y Reglas de Negocio

* **Relación Usuario - Producto -> Venta**: Una venta vincula un `Usuario` existente y un `Producto` existente junto con la `cantidad` adquirida.
* **Control de Stock**: Antes de procesar una venta, se valida que el usuario y el producto existan, que la cantidad solicitada sea mayor a cero y que el producto disponga de stock suficiente. Si la venta es exitosa, disminuye el stock del producto y se crea un registro en la colección de ventas.
* **Sincronización Dual**: Al realizar una venta, se actualizan inmediatamente los archivos `productos.json` (debido al nuevo stock) y `ventas.json`.

## Manejo de Excepciones

* **`FileNotFoundError`**: Capturado durante el inicio si alguno de los archivos JSON no existe, permitiendo arrancar con listas vacías.
* **`json.JSONDecodeError`**: Controlado para evitar fallos si los datos en disco contienen sintaxis corrupta.
* **`PermissionError`**: Capturado al presentarse denegaciones de acceso al sistema de archivos.
* **`KeyError` / `ValueError`**: Aplicados en constructores, getters/setters y deserializadores para validar datos (precios positivos, stock no negativo, IDs válidas).
