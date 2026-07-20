from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    """
    Muestra las opciones disponibles.
    """

    print("\n========================================")
    print("       SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def solicitar_texto(mensaje: str) -> str:
    """
    Solicita un texto obligatorio.
    """
    while True:

        valor = input(mensaje).strip()

        if valor:
            return valor

        print("Este campo es obligatorio.")

def solicitar_precio() -> float:
    """
    Solicita un precio válido.
    """

    while True:

        try:

            precio = float(input("Precio: ").strip())

            if precio > 0:
                return precio

            print("El precio debe ser mayor que cero.")

        except ValueError:

            print("Ingrese un valor numérico válido.")


def solicitar_correo() -> str:
    """
    Solicita un correo válido.
    """

    while True:

        correo = input("Correo: ").strip()

        if not correo:

            print("El correo es obligatorio.")

            continue

        if "@" not in correo or "." not in correo:

            print("Ingrese un correo válido.")

            continue

        return correo


def registrar_producto(restaurante: Restaurante,) -> None:

    print("\n--- REGISTRO DE PRODUCTO ---")

    codigo = solicitar_texto("Código: ")
    nombre = solicitar_texto("Nombre: ")
    categoria = solicitar_texto("Categoría: ")
    precio = solicitar_precio()

    producto = Producto(codigo, nombre, categoria, precio)

    resultado = restaurante.registrar_producto(producto)

    print(resultado)


def registrar_bebida(restaurante: Restaurante) -> None:

    print("\n--- REGISTRO DE BEBIDA ---")

    codigo = solicitar_texto("Código: ")
    nombre = solicitar_texto("Nombre: ")
    categoria = solicitar_texto("Categoría: ")
    precio = solicitar_precio()

    presentacion = solicitar_texto("Presentación: ")

    bebida = Bebida(codigo, nombre, categoria, precio, presentacion)

    resultado = restaurante.registrar_producto(bebida)

    print(resultado)


def registrar_cliente(restaurante: Restaurante) -> None:

    print("\n--- REGISTRO DE CLIENTE ---")

    identificacion = solicitar_texto("Identificación: ")

    nombre = solicitar_texto("Nombre: ")

    correo = solicitar_correo()

    cliente = Cliente(identificacion, nombre, correo)

    resultado = restaurante.registrar_cliente(cliente)

    print(resultado)


def listar_productos(restaurante: Restaurante) -> None:

    productos = restaurante.listar_productos()

    if not productos:

        print("\nNo existen productos registrados.")

        return

    print("\n=== PRODUCTOS REGISTRADOS ===")

    for producto in productos:

        print(producto)


def listar_clientes(restaurante: Restaurante) -> None:

    clientes = restaurante.listar_clientes()

    if not clientes:

        print("\nNo existen clientes registrados.")

        return

    print("\n=== CLIENTES REGISTRADOS ===")

    for cliente in clientes:

        print(cliente)


def main() -> None:
    """
    Punto de entrada de la aplicación.
    """

    restaurante = Restaurante()

    while True:

        mostrar_menu()

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":

            registrar_producto(restaurante)

        elif opcion == "2":

            registrar_bebida(restaurante)

        elif opcion == "3":

            registrar_cliente(restaurante)

        elif opcion == "4":

            listar_productos(restaurante)

        elif opcion == "5":

            listar_clientes(restaurante)

        elif opcion == "6":

            print("\nPrograma finalizado.")

            break

        else:

            print("\nSeleccione una opción válida.")


if __name__ == "__main__":
    main()