# Inventario simple con validaciones

inventario = {}

def mostrar_menu():
    print("\n--- INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Modificar producto")
    print("3. Eliminar producto")
    print("4. Mostrar inventario")
    print("5. Salir")


def agregar_producto():
    nombre = input("Nombre del producto: ")

    if nombre in inventario:
        print("❌ El producto ya existe")
        return

    try:
        valor = float(input("Valor: "))
        cantidad = int(input("Cantidad: "))

        # Validación 1 y 4: mayor a 0
        if valor <= 0 or cantidad <= 0:
            print("❌ Valor y cantidad deben ser mayores a 0")
            return

        # Validación 3: consecutivo automático
        inventario[nombre] = {
            "valor": valor,
            "cantidad": cantidad
        }

        print("✅ Producto agregado correctamente")

    except:
        print("❌ Error en los datos")


def modificar_producto():
    nombre = input("Producto a modificar: ")

    # Validación 5: si no existe
    if nombre not in inventario:
        print("❌ Producto no existe")
        return

    producto_antiguo = inventario[nombre].copy()

    try:
        valor = float(input("Nuevo valor: "))
        cantidad = int(input("Nueva cantidad: "))

        # Validación 6
        if valor <= 0 or cantidad <= 0:
            print("❌ Valor y cantidad deben ser mayores a 0")
            return

        inventario[nombre]["valor"] = valor
        inventario[nombre]["cantidad"] = cantidad

        # Validación 7: mostrar antes y después
        print("\n🔄 Cambios realizados:")
        print("Antes:", producto_antiguo)
        print("Ahora:", inventario[nombre])

    except:
        print("❌ Error en los datos")


def eliminar_producto():
    nombre = input("Producto a eliminar: ")

    # Validación 8
    if nombre not in inventario:
        print("❌ Producto no existe")
        return

    eliminado = inventario.pop(nombre)
    print("🗑 Producto eliminado:", nombre)
    print("Datos:", eliminado)


def mostrar_inventario():
    if not inventario:
        # Validación 2
        print("⚠ No hay productos en el inventario")
    else:
        print("\n📦 Inventario:")
        for nombre, datos in inventario.items():
            print(f"{nombre} -> Valor: {datos['valor']} | Cantidad: {datos['cantidad']}")


# Programa principal
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        modificar_producto()
    elif opcion == "3":
        eliminar_producto()
    elif opcion == "4":
        mostrar_inventario()
    elif opcion == "5":
        print("Saliendo...")
        break
    else:
        print("❌ Opción inválida")
