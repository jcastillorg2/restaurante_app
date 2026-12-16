from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    restaurante = Restaurante("Sabor Amazónico")

    producto1 = Producto("Maito de tilapia", "Plato fuerte", 6.50)
    producto2 = Producto("Ceviche de palmito", "Entrada", 4.00)
    producto3 = Producto("Jugo de guayusa", "Bebida", 1.50)

    cliente1 = Cliente("Carla Mendoza", "0990000001", 2)
    cliente2 = Cliente("Luis Andrade", "0990000002", 5)

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    producto2.marcar_agotado()
    cliente1.cambiar_mesa(4)

    print("\n===== Información actualizada =====")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
