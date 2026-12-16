# Punto de arranque del programa: crea los objetos y coordina la ejecución.

# Importaciones de las clases ubicadas en los otros módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Crear el servicio principal
    restaurante = Restaurante("Sabor Amazónico")

    # Crear los productos
    producto1 = Producto("Maito de tilapia", "Plato fuerte", 6.50)
    producto2 = Producto("Ceviche de palmito", "Entrada", 4.00)
    producto3 = Producto("Jugo de guayusa", "Bebida", 1.50)

    # Crear los clientes
    cliente1 = Cliente("Carla Mendoza", "0990000001", 2)
    cliente2 = Cliente("Luis Andrade", "0990000002", 5)

    # Agregar los objetos al servicio
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    # Mostrar la información registrada
    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    # Modificar objetos mediante sus propios métodos
    producto2.marcar_agotado()
    cliente1.cambiar_mesa(4)

    # Mostrar la información actualizada
    print("\n===== Información actualizada =====")
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


# Ejecuta main() solo cuando este archivo se inicia directamente
if __name__ == "__main__":
    main()
