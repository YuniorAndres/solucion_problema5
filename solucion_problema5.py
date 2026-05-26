CABECERAS = ["Nombre del recurso", "lunes", "martes", "miercoles", "jueves", "viernes"]
UMBRAL_HORAS = 40


def crear_matriz_recursos():
    """Crea la matriz de horas trabajadas por cada recurso durante la semana."""
    return [
        CABECERAS,
        ["Jose laurencio Gomez", 8, 8, 8, 8, 8],
        ["Maria del carmen", 8, 6, 8, 8, 10],
        ["Jose arcadio Buendia", 9, 8, 8, 8, 10],
        ["Aureliano Buendia", 5, 5, 8, 8, 7],
    ]


def validar_tabla(tabla):
    """Verifica que la tabla tenga la estructura esperada."""
    if not tabla or len(tabla[0]) != len(CABECERAS):
        raise ValueError("La matriz debe incluir cabecera y 5 columnas de datos.")

    for fila in tabla[1:]:
        if len(fila) != len(CABECERAS):
            raise ValueError(f"La fila {fila[0]} no tiene el número correcto de columnas.")
        if not all(isinstance(valor, (int, float)) for valor in fila[1:]):
            raise ValueError(f"Las horas de {fila[0]} deben ser valores numéricos.")


def clasificar_jornada(total_horas, umbral=UMBRAL_HORAS):
    """Devuelve la clasificación de jornada según el total de horas."""
    return "Sobretiempo" if total_horas > umbral else "Horario Estándar"


def calcular_horas_y_clasificacion(tabla, umbral=UMBRAL_HORAS):
    """Calcula la suma total de horas semanales por recurso y clasifica la jornada."""
    validar_tabla(tabla)
    resultados = []
    for fila in tabla[1:]:
        nombre = fila[0]
        total_horas = sum(fila[1:])
        clasificacion = clasificar_jornada(total_horas, umbral)
        resultados.append((nombre, total_horas, clasificacion))
    return resultados


def imprimir_resultados(resultados):
    """Imprime el reporte final con nombre, total de horas y clasificación."""
    print("Horas trabajadas por recurso y clasificación de jornada:\n")
    for nombre, total_horas, clasificacion in resultados:
        print(f"Recurso: {nombre}")
        print(f"  Total de horas semanales: {total_horas}")
        print(f"  Clasificación: {clasificacion}\n")


if __name__ == "__main__":
    tabla = crear_matriz_recursos()
    resultados = calcular_horas_y_clasificacion(tabla)
    imprimir_resultados(resultados)


    