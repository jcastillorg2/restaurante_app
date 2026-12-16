# Servicio Restaurante: administra los productos y clientes registrados.


class Restaurante:

    # Constructor: el restaurante empieza con las listas vacías
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    # Guarda un objeto Producto en la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Guarda un objeto Cliente en la lista
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Muestra los productos; print() usa el método __str__() de Producto
    def mostrar_productos(self):
        print("\n--- Productos del menú ---")
        for producto in self.productos:
            print(producto)

    # Muestra los clientes; print() usa el método __str__() de Cliente
    def mostrar_clientes(self):
        print("\n--- Clientes registrados ---")
        for cliente in self.clientes:
            print(cliente)

    # Devuelve un resumen del restaurante como texto
    def __str__(self):
        return (
            f"Restaurante {self.nombre}: {len(self.productos)} productos "
            f"y {len(self.clientes)} clientes registrados"
        )
