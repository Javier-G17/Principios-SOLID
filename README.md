# Sistema de Restaurante 

## Datos del estudiante

*Nombre:* Bonner Javier García Guanga.

---

## Descripción del sistema

El presente proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python mediante Programación Orientada a Objetos (POO). El sistema permite registrar y listar productos, bebidas y clientes utilizando un menú interactivo ejecutado desde consola.

La aplicación se encuentra organizada mediante una arquitectura modular compuesta por modelos, servicios y un archivo principal, facilitando el mantenimiento y la comprensión del código.

---

## Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py
```

### Descripción de los archivos

- *producto.py:* contiene la clase base `Producto`.
- *bebida.py:* contiene la clase `Bebida`, que hereda de `Producto`.
- *cliente.py:* contiene la clase `Cliente`.
- *restaurante.py:* contiene la clase `Restaurante`, encargada de administrar las colecciones de productos y clientes.
- *main.py:* controla la interacción con el usuario mediante un menú por consola.

---

## Aplicación del principio SRP (Responsabilidad Única)

El principio de Responsabilidad Única establece que una clase debe tener una única razón para cambiar.

En este proyecto:

- La clase `Producto` representa únicamente productos.
- La clase `Bebida` representa únicamente bebidas.
- La clase `Cliente` representa únicamente clientes.
- La clase `Restaurante` administra las colecciones y operaciones del sistema.
- El archivo `main.py` controla exclusivamente la interacción con el usuario.

Esta distribución permite mantener el proyecto organizado y facilita futuras modificaciones.

---

## Aplicación del principio OCP (Abierto/Cerrado)

El principio Abierto/Cerrado establece que una clase debe estar abierta para extensión pero cerrada para modificación.

La clase `Bebida` amplía el comportamiento de `Producto` mediante herencia, agregando información específica como la presentación de la bebida.

Gracias a esto, fue posible incorporar una nueva categoría de producto sin modificar la lógica principal de la clase `Restaurante`.

---

## Aplicación del principio LSP (Sustitución de Liskov)

El principio de Sustitución de Liskov indica que una clase hija debe poder utilizarse en lugar de su clase padre sin alterar el funcionamiento esperado del sistema.

En este proyecto, un objeto de tipo `Bebida` puede registrarse utilizando el mismo método empleado para registrar un `Producto`.

```python
bebida = Bebida(
    codigo,
    nombre,
    categoria,
    precio,
    presentacion
)

restaurante.registrar_producto(bebida)
```

La clase `Restaurante` trabaja con objetos de tipo `Producto`, por lo que también puede administrar objetos `Bebida` sin necesidad de realizar cambios adicionales.

---

## Aplicación del polimorfismo

El polimorfismo se evidencia mediante el método común `mostrar_informacion()`.

La clase `Producto` implementa dicho método y la clase `Bebida` lo sobrescribe para mostrar información adicional.

Durante el listado de productos, el sistema ejecuta el mismo método para todos los objetos registrados:

```python
return [
    producto.mostrar_informacion()
    for producto in self._productos
]
```

Cada objeto responde según su propia implementación, demostrando el comportamiento polimórfico.

---

## Menú interactivo

El sistema presenta el siguiente menú principal:

```text
========================================
       SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Registrar bebida
3. Registrar cliente
----------------------------------------
4. Listar productos
5. Listar clientes
----------------------------------------
6. Salir
```

Las opciones permiten registrar nuevos elementos y consultar la información almacenada en el sistema.

---

## Validaciones implementadas

El programa incorpora validaciones básicas para mejorar la integridad de los datos:

- No permite campos vacíos.
- Verifica que el precio sea mayor que cero.
- Valida el formato básico del correo electrónico.
- Evita registrar códigos de productos duplicados.
- Evita registrar identificaciones de clientes duplicadas.

---

## Reflexión

La aplicación de los principios de Programación Orientada a Objetos y de los principios SOLID permite desarrollar sistemas más organizados, mantenibles y escalables. La utilización de clases especializadas, herencia y polimorfismo facilita la reutilización de código y reduce la complejidad del sistema. Además, una arquitectura modular mejora la comprensión del proyecto y favorece futuras ampliaciones sin afectar el funcionamiento existente.