# Modelo Producto: representa un plato o bebida del restaurante.


class Producto:

    # Constructor: define los datos iniciales de cada producto
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True  # Todo producto nuevo empieza disponible

    # Marca el producto como agotado
    def marcar_agotado(self):
        self.disponible = False

    # Devuelve el producto como texto para mostrarlo con print()
    def __str__(self):
        if self.disponible:
            estado = "Disponible"
        else:
            estado = "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"
