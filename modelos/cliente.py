# Modelo Cliente: representa a una persona que consume en el restaurante.


class Cliente:

    # Constructor: define los datos iniciales de cada cliente
    def __init__(self, nombre, telefono, mesa):
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa

    # Cambia la mesa asignada al cliente
    def cambiar_mesa(self, nueva_mesa):
        self.mesa = nueva_mesa

    # Devuelve el cliente como texto para mostrarlo con print()
    def __str__(self):
        return f"{self.nombre} - Tel. {self.telefono} - Mesa {self.mesa}"
