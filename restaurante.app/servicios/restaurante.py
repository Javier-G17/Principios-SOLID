from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Servicio encargado de administrar productos y clientes.

    Principio SRP:
    Su única responsabilidad es gestionarlas colecciones del sistema.
    """

    def _init_(self) -> None:

        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    def registrar_producto(self, producto: Producto) -> str:

        if self._buscar_producto(producto.codigo):

            return (f"Ya existe un producto con " f"el código {producto.codigo}.")

        self._productos.append(producto)

        return (f'El producto "{producto.nombre}" ' f"fue registrado correctamente.")

    def registrar_cliente(self, cliente: Cliente) -> str:

        if self._buscar_cliente(cliente.identificacion):

            return ("Ya existe un cliente con " f"la identificación " f"{cliente.identificacion}.")

        self._clientes.append(cliente)

        return (f'El cliente "{cliente.nombre}" ' f"fue registrado correctamente.")

    def listar_productos(self) -> list[str]:
        """
        Polimorfismo:
        Producto y Bebida utilizan el mismo
        método mostrar_informacion().
        """

        return [producto.mostrar_informacion() for producto in self._productos]

    def listar_clientes(self) -> list[str]:

        return [cliente.mostrar_informacion() for cliente in self._clientes]

    def _buscar_producto(self, codigo: str,) -> Producto | None:

        for producto in self._productos:

            if producto.codigo == codigo:
                return producto

        return None

    def _buscar_cliente(self, identificacion: str) -> Cliente | None:

        for cliente in self._clientes:

            if (cliente.identificacion == identificacion):
                return cliente

        return None