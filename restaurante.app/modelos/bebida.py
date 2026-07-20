from modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida del restaurante.

    Principio OCP:
    Amplía el sistema mediante herencia sin modificar
    la lógica principal del servicio.
    """

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, presentacion: str) -> None:

        super().__init__(codigo, nombre, categoria,precio)

        self._presentacion = presentacion

    @property
    def presentacion(self) -> str:
        return self._presentacion

    def mostrar_informacion(self) -> str:
        """
        Sobrescribe el método de la clase Producto.
        """

        return (
            f"[Bebida] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Presentación: {self.presentacion}"
        )