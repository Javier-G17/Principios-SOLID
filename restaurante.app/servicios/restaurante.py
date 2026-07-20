from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Administra productos y clientes.

    Principio SRP:
    Esta clase administra las colecciones
    del sistema.
    """

    def __init__(self) -> None:

        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self,producto: Producto) -> str:

        for item in self._productos:

            if item.codigo == producto.codigo:

                return (
                    f"Ya existe un producto con el código "
                    f"{producto.codigo}."
                )

        self._productos.append(producto)

        return (
            f'El producto "{producto.nombre}" '
            f'fue registrado correctamente.'
        )

    def registrar_cliente(self, cliente: Cliente) -> str:

        for item in self._clientes:

            if (item.identificacion == cliente.identificacion):

                return (
                    f"Ya existe un cliente con la identificación "
                    f"{cliente.identificacion}."
                )

        self._clientes.append(cliente)

        return (
            f'El cliente "{cliente.nombre}" '
            f'fue registrado correctamente.'
        )

    def listar_productos(self) -> list[str]:
        """
        Polimorfismo:
        Producto y Bebida utilizan el mismo método
        mostrar_informacion().
        """

        return [
            producto.mostrar_informacion()
            for producto in self._productos
        ]

    def listar_clientes(self) -> list[str]:

        return [
            cliente.mostrar_informacion()
            for cliente in self._clientes
        ]