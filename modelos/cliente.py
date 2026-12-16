class Cliente:

    def __init__(self, nombre, telefono, mesa):
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa

    def cambiar_mesa(self, nueva_mesa):
        self.mesa = nueva_mesa

    def __str__(self):
        return f"{self.nombre} - Tel. {self.telefono} - Mesa {self.mesa}"
