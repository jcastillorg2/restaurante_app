# restaurante_app
# Sistema básico de gestión de restaurante
 
**Estudiante:** Johanna Lucia Castillo Rodríguez  
**Asignatura:** Programación Orientada a Objetos  
**Actividad:** Tarea Semana 4. Organización modular de un proyecto Python
 
## Descripción
 
Programa en Python que registra y muestra los productos y clientes de un restaurante. Aplica clases, objetos, constructores, atributos, métodos, el método especial `__str__()` e importaciones entre módulos. También permite marcar un producto como agotado y cambiar la mesa de un cliente.
 
## Estructura del proyecto
 
```
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```
 
| Archivo | Responsabilidad |
|---|---|
| `modelos/producto.py` | Clase `Producto`: nombre, categoría, precio y disponibilidad |
| `modelos/cliente.py` | Clase `Cliente`: nombre, teléfono y mesa |
| `servicios/restaurante.py` | Clase `Restaurante`: guarda y muestra los productos y clientes |
| `main.py` | Punto de arranque: crea los objetos y ejecuta los métodos |
 
## Cómo ejecutarlo
 
Se necesita Python 3. Desde la carpeta principal del repositorio:
 
```
cd restaurante_app
python main.py
```
 
## Reflexión
 
Dividir el programa en módulos facilita entenderlo y modificarlo, porque cada archivo tiene una sola responsabilidad. Los modelos describen los datos, el servicio los administra y `main.py` coordina la ejecución. Por ejemplo, para agregar un atributo a los productos se sabe que el cambio empieza en `producto.py`, sin tocar la clase `Cliente`. Esta separación ayuda a encontrar errores, reutilizar clases y hacer crecer el sistema con orden.
