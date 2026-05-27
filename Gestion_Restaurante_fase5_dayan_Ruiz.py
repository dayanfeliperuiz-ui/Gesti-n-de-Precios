# Dayan Felipe Ruiz Arias
# Grupo:2130
# Ingenieria De Sistemas
# Codigo Fuente: Autoria Propia
# GESTIÓN DE MENÚ DE RESTAURANTE

# CONSTANTE (PUEDE VARIAR)
DESCUENTO = 0.15   # 15%

# MATRIZ: Crear una matriz con productos de diversas categorías
# [Nombre del Producto, Categoría, Precio Base]
menu = [
    ["Limonada de Coco",    "Bebida",     7500],
    ["Patacones con Hogao", "Entrada",   12000],
    ["Bandeja Paisa",       "Principal", 28000],
    ["Ajiaco Bogotano",     "Principal", 22000],
    ["Arroz con Leche",     "Postre",     9000],
    ["Jugo de Lulo",        "Bebida",     6500],
    ["Empanadas (x3)",      "Entrada",   10500],
    ["Churrasco 300g",      "Principal", 35000],
]

#  MÓDULO / FUNCIÓN: Calcula el precio final de producto
#  Aplica 15% de descuento si cumple categoría Y supera umbral
#  Devuelve precio base si no se cumplen las condiciones.

def calcular_precio_final(categoria, precio_base, cat_objetivo, umbral):
    """
    Calcula el precio final de un producto según la promoción.

    Parámetros:
        categoria   (str)   : Categoría del producto
        precio_base (float) : Precio base del producto
        cat_objetivo(str)   : Categoría que aplica el descuento
        umbral      (float) : Precio mínimo para activar el descuento

    Retorna:
        tuple(float, bool)  : (precio_final, tiene_descuento)
    """
    cumple_categoria = categoria == cat_objetivo
    cumple_umbral    = precio_base > umbral

    if cumple_categoria and cumple_umbral:
        precio_final = precio_base * (1 - DESCUENTO)
        return precio_final, True

    return precio_base, False

#  FUNCIÓN: Muestra la matriz completa del menú

def mostrar_matriz():
    print("\n" + "═" * 62)
    print("  MATRIZ DEL MENÚ — [Nombre | Categoría | Precio Base]")
    print("═" * 62)
    print(f"  {'#':<4} {'Producto':<24} {'Categoría':<12} {'Precio Base':>10}")
    print("  " + "─" * 58)

    # CICLO REPETITIVO: recorre cada fila de la matriz
    for i in range(len(menu)):
        nombre, categoria, precio_base = menu[i]   # desestructura la fila
        print(f"  {i+1:<4} {nombre:<24} {categoria:<12} {f'${precio_base:,.0f}':>10}")

    print("═" * 62)

#  FUNCIÓN: Aplica la promoción y muestra resultados

def aplicar_promocion(cat_objetivo, umbral):
    print("\n" + "═" * 72)
    print(f"  PROMOCIÓN: Categoría '{cat_objetivo}' | Umbral > ${umbral:,.0f} | Descuento 15%")
    print("═" * 72)
    print(f"  {'Producto':<24} {'Categoría':<12} {'Precio Base':>12} {'Precio Final':>13} {'Estado'}")
    print("  " + "─" * 68)

    total_base  = 0
    total_final = 0
    promo_count = 0

    # CICLO REPETITIVO: recorre cada fila de la matriz
    for i in range(len(menu)):
        nombre, categoria, precio_base = menu[i]

        # Llama al módulo de cálculo
        precio_final, tiene_descuento = calcular_precio_final(
            categoria, precio_base, cat_objetivo, umbral
        )

        total_base  += precio_base
        total_final += precio_final
        if tiene_descuento:
            promo_count += 1

        estado = "✓ −15%" if tiene_descuento else "  —"
        mark   = "*" if tiene_descuento else " "

        print(f" {mark} {nombre:<24} {categoria:<12} "
              f"{f'${precio_base:,.0f}':>12} {f'${precio_final:,.0f}':>13}  {estado}")

    ahorro = total_base - total_final

    print("  " + "─" * 68)
    print(f"  {'TOTALES':<24} {'':12} {f'${total_base:,.0f}':>12} {f'${total_final:,.0f}':>13}")
    print("═" * 72)
    print(f"  Productos con descuento : {promo_count}")
    print(f"  Ahorro total generado   : ${ahorro:,.0f}")
    print("═" * 72)

#  FUNCIÓN: Muestra el menú de opciones en consola

def mostrar_menu_opciones():
    print("\n╔══════════════════════════════╗")
    print("║   SISTEMA DE GESTIÓN MENÚ    ║")
    print("╠══════════════════════════════╣")
    print("║  1. Ver Matriz del Menú      ║")
    print("║  2. Aplicar Promoción        ║")
    print("║  3. Salir                    ║")
    print("╚══════════════════════════════╝")
    print(" Elige una opción: ", end="")

#  FUNCIÓN: Solicita y valida la configuración de la promoción

def pedir_config_promocion():
    categorias = ["Bebida", "Entrada", "Principal", "Postre"]

    print("\n  Categorías disponibles:")
    # CICLO REPETITIVO: muestra lista de categorías
    for i, cat in enumerate(categorias, 1):
        print(f"    {i}. {cat}")

    # Validación de categoría
    while True:
        try:
            opc = int(input("  Selecciona categoría (1-4): "))
            if 1 <= opc <= 4:
                cat_objetivo = categorias[opc - 1]
                break
            print("  ⚠ Opción inválida, intenta de nuevo.")
        except ValueError:
            print("  ⚠ Ingresa un número válido.")

    # Validación de umbral
    while True:
        try:
            umbral = float(input("  Ingresa el umbral de precio ($): "))
            if umbral >= 0:
                break
            print("  ⚠ El umbral debe ser mayor o igual a 0.")
        except ValueError:
            print("  ⚠ Ingresa un número válido.")

    return cat_objetivo, umbral

#  PROGRAMA PRINCIPAL — CICLO PRINCIPAL DEL MENÚ

def main():
    print("\n" + "=" * 72)
    print("       RESTAURANTE · Sistema de Gestión de Precios con Promociones")
    print("=" * 72)

    # CICLO REPETITIVO: menú principal — se repite hasta que el usuario salga
    while True:
        mostrar_menu_opciones()

        opcion = input().strip()

        if opcion == "1":
            mostrar_matriz()

        elif opcion == "2":
            cat_objetivo, umbral = pedir_config_promocion()
            aplicar_promocion(cat_objetivo, umbral)

        elif opcion == "3":
            print("\n  ¡Hasta pronto!\n")
            break

        else:
            print("\n  ⚠ Opción no válida. Elige entre 1 y 3.\n")

# Punto de entrada 
if __name__ == "__main__":
    main()
