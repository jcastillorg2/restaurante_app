class Producto:

    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True  # Todo producto nuevo empieza disponible

    def marcar_agotado(self):
        self.disponible = False

    def __str__(self):
        if self.disponible:
            estado = "Disponible"
        else:
            estado = "Agotado"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"
