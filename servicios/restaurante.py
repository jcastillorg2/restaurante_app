class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\n--- Productos del menú ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("\n--- Clientes registrados ---")
        for cliente in self.clientes:
            print(cliente)

    def __str__(self):
        return (
            f"Restaurante {self.nombre}: {len(self.productos)} productos "
            f"y {len(self.clientes)} clientes registrados"
        )
