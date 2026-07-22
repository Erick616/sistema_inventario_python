import json
import os


ARCHIVO_PRODUCTOS = "productos.json"


def cargar_productos():
    if not os.path.exists(ARCHIVO_PRODUCTOS):
        return []

    try:
        with open(ARCHIVO_PRODUCTOS, "r", encoding="utf-8") as archivo:
            return json.load(archivo)

    except (json.JSONDecodeError, OSError):
        print("No se pudieron cargar los productos guardados.")
        return []


productos = cargar_productos()


def guardar_productos():
    try:
        with open(ARCHIVO_PRODUCTOS, "w", encoding="utf-8") as archivo:
            json.dump(productos, archivo, ensure_ascii=False, indent=4)

    except OSError:
        print("No se pudieron guardar los productos.")


def mostrar_menu():
    print("\n=== SISTEMA DE INVENTARIO ===")
    print("1. Registrar producto")
    print("2. Ver inventario")
    print("3. Buscar producto")
    print("4. Actualizar existencias")
    print("5. Eliminar producto")
    print("6. Ver valor total")
    print("7. Salir")


def registrar_producto():
    nombre = input("Nombre del producto: ").strip()

    if nombre == "":
        print("El nombre no puede estar vacío.")
        return

    try:
        precio = float(input("Precio del producto: "))
        cantidad = int(input("Cantidad disponible: "))

        if precio < 0 or cantidad < 0:
            print("El precio y la cantidad no pueden ser negativos.")
            return

    except ValueError:
        print("Debes escribir números válidos.")
        return

    productos.append({
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })

    guardar_productos()
    print("Producto registrado correctamente.")


def ver_inventario():
    if not productos:
        print("No hay productos registrados.")
        return

    print("\n=== INVENTARIO ===")

    for numero, producto in enumerate(productos, start=1):
        print(
            f"{numero}. {producto['nombre']} | "
            f"Precio: ${producto['precio']:.2f} | "
            f"Cantidad: {producto['cantidad']}"
        )


def buscar_producto():
    if not productos:
        print("No hay productos registrados.")
        return

    nombre_buscar = input(
        "Nombre del producto que quieres buscar: "
    ).strip().lower()

    if nombre_buscar == "":
        print("Debes escribir un nombre.")
        return

    encontrados = []

    for producto in productos:
        if nombre_buscar in producto["nombre"].lower():
            encontrados.append(producto)

    if not encontrados:
        print("No se encontró ningún producto.")
        return

    print("\n=== PRODUCTOS ENCONTRADOS ===")

    for numero, producto in enumerate(encontrados, start=1):
        print(
            f"{numero}. {producto['nombre']} | "
            f"Precio: ${producto['precio']:.2f} | "
            f"Cantidad: {producto['cantidad']}"
        )


def actualizar_existencias():
    if not productos:
        print("No hay productos registrados.")
        return

    ver_inventario()

    try:
        numero = int(
            input("Número del producto que quieres actualizar: ")
        )
        indice = numero - 1

        if indice < 0 or indice >= len(productos):
            print("Ese número de producto no existe.")
            return

        nueva_cantidad = int(input("Nueva cantidad disponible: "))

        if nueva_cantidad < 0:
            print("La cantidad no puede ser negativa.")
            return

        productos[indice]["cantidad"] = nueva_cantidad
        guardar_productos()

        print("Existencias actualizadas correctamente.")

    except ValueError:
        print("Debes escribir un número válido.")


def eliminar_producto():
    if not productos:
        print("No hay productos para eliminar.")
        return

    ver_inventario()

    try:
        numero = int(
            input("Número del producto que quieres eliminar: ")
        )
        indice = numero - 1

        if indice < 0 or indice >= len(productos):
            print("Ese número de producto no existe.")
            return

        producto_eliminado = productos.pop(indice)
        guardar_productos()

        print(f"Producto eliminado: {producto_eliminado['nombre']}")

    except ValueError:
        print("Debes escribir un número válido.")


def ver_valor_total():
    if not productos:
        print("No hay productos registrados.")
        return

    total = 0

    for producto in productos:
        total += producto["precio"] * producto["cantidad"]

    print(f"Valor total del inventario: ${total:.2f}")


def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            ver_inventario()

        elif opcion == "3":
            buscar_producto()

        elif opcion == "4":
            actualizar_existencias()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            ver_valor_total()

        elif opcion == "7":
            print("Hasta luego.")
            break

        else:
            print("Esa opción no es válida.")


if __name__ == "__main__":
    main()