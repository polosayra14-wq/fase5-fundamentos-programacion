"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital

Estudiante: Sayra Sofía Polo Ayala
Grupo: 213022_46
Programa: Ingeniería de Sistemas - Centro: Sahagún
"""

# ----------------------------------------------------------------------
# Constantes con los umbrales de la lógica de negocio
# ----------------------------------------------------------------------
DURACION_ALTA = 180   # segundos (Alto: duración > 180)
CLICS_ALTOS = 8       # clics    (Alto: clics > 8)
DURACION_BAJA = 60    # segundos (Bajo: duración < 60)
CLICS_BAJOS = 3       # clics    (Bajo: clics < 3)


def clasificar_compromiso(duracion, clics):
    """
    Clasifica el compromiso de una sesión a partir de su duración
    (en segundos) y su número de clics.

    Retorna: "Alto", "Bajo" o "Medio".
    """
    # Alto: ambas condiciones deben cumplirse (operador and)
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    # Bajo: basta con que se cumpla una de las dos (operador or)
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    # Cualquier otro caso
    else:
        return "Medio"


def generar_informe(sesiones):
    """
    Recorre la matriz de sesiones, clasifica cada una y muestra el
    informe con el ID del cliente y su clasificación final.
    Retorna un diccionario con el conteo por categoría.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print("=" * 52)
    print("   INFORME DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 52)
    print(f"{'ID Cliente':<12}{'Duración (s)':<15}{'Clics':<8}{'Compromiso':<10}")
    print("-" * 52)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        nivel = clasificar_compromiso(duracion, clics)
        conteo[nivel] += 1

        print(f"{id_cliente:<12}{duracion:<15}{clics:<8}{nivel:<10}")

    print("-" * 52)
    return conteo


def mostrar_resumen(conteo, total):
    """Muestra cuántas sesiones hay en cada nivel de compromiso."""
    print("RESUMEN")
    for nivel in ("Alto", "Medio", "Bajo"):
        print(f"  Compromiso {nivel:<6}: {conteo[nivel]} sesión(es)")
    print(f"  Total sesiones     : {total}")
    print("=" * 52)


def main():
    # Matriz de sesiones: [ID del Cliente, Duración (s), Número de clics]
    sesiones = [
        ["C001", 250, 12],   # Alto
        ["C002", 45, 10],    # Bajo  (duración < 60)
        ["C003", 120, 5],    # Medio
        ["C004", 200, 2],    # Bajo  (clics < 3)
        ["C005", 300, 6],    # Medio (duración alta pero clics no > 8)
        ["C006", 180, 9],    # Medio (duración no es > 180: caso límite)
        ["C007", 90, 3],     # Medio (clics = 3: caso límite)
        ["C008", 60, 8],     # Medio (duración = 60: caso límite)
    ]

    conteo = generar_informe(sesiones)
    mostrar_resumen(conteo, len(sesiones))


if __name__ == "__main__":
    main()
