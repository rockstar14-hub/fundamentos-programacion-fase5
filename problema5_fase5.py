# Curso: Fundamentos de Programación - 213022
# Actividad: Fase 5 - Evaluación Final POA
# Estudiante: Jose Luis Rodriguez Clavijo
# Problema 5: Cálculo de horas semanales y clasificación de jornada laboral


def calcular_horas_y_clasificar(registro_recurso):
    """
    Calcula la suma total de horas semanales de un recurso (columnas 1 a 5)
    y clasifica su jornada como 'Sobretiempo' (> 40h) o 'Horario estándar' (<= 40h).
    """
    total_horas = 0

    # Estructura repetitiva para recorrer las horas de Lunes a Viernes (índices 1 al 5)
    for indice in range(1, len(registro_recurso)):
        total_horas += registro_recurso[indice]

    # Estructura de control condicional para clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    # Matriz con 4 recursos: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Carlos Gómez", 8, 9, 8, 9, 10],     # Total: 44 -> Sobretiempo
        ["Laura Martínez", 8, 8, 8, 8, 8],    # Total: 40 -> Horario estándar
        ["Andrés Rojas", 7, 8, 7, 8, 6],      # Total: 36 -> Horario estándar
        ["Sofía Herrera", 9, 9, 10, 8, 9]     # Total: 45 -> Sobretiempo
    ]

    print("=" * 65)
    print("INFORME SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso':<20} | {'Total Horas':<12} | {'Clasificación'}")
    print("-" * 65)

    # Estructura repetitiva para procesar cada fila (recurso) de la matriz
    for fila in matriz_horas:
        nombre = fila[0]
        total, estado = calcular_horas_y_clasificar(fila)
        print(f"{nombre:<20} | {total:<12} | {estado}")

    print("=" * 65)


if __name__ == "__main__":
    main()
