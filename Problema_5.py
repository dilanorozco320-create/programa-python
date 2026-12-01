UMBRAL_HORAS_SEMANALES = 40


def evaluar_jornada_semanal(horas_semanales):
    """Recibe una fila [nombre, lun, mar, mie, jue, vie] y retorna
    (total_horas, clasificacion)."""
    total_horas = sum(horas_semanales[1:])

    if total_horas > UMBRAL_HORAS_SEMANALES:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],         # 40 -> Horario estándar
        ["Carlos Ruiz", 9, 9, 8, 9, 8],       # 43 -> Sobretiempo
        ["Laura Díaz", 7, 8, 7.5, 8, 7],      # 37.5 -> Horario estándar
        ["Mateo Pérez", 8, 8.5, 9, 8, 8.5],   # 42 -> Sobretiempo
    ]

    print("=== REPORTE DE HORAS SEMANALES ===")
    for recurso in matriz_horas:
        nombre = recurso[0]
        total, clasificacion = evaluar_jornada_semanal(recurso)
        print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {clasificacion}")


if __name__ == "__main__":
    main()