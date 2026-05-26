# ----------------------------------------
# Programa: Control de Horas Semanales
# Autor: Lina Baño
# Curso: Fundamentos de Programación
# Descripción:
# Este programa calcula las horas
# trabajadas semanalmente por un equipo
# de trabajo y clasifica su jornada.
# ----------------------------------------


# Matriz de recursos y horas trabajadas
equipo = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Pedro", 9, 9, 8, 9, 8],
    ["Luisa", 7, 8, 8, 7, 8],
    ["Carlos", 10, 9, 9, 8, 9]
]


# Función para calcular horas
def calcular_horas(recurso):

    nombre = recurso[0]

    horas = recurso[1:]

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


# Mostrar resultados
print("REPORTE DE HORAS SEMANALES")
print("-" * 40)

for empleado in equipo:

    nombre, total, clasificacion = calcular_horas(empleado)

    print(f"Recurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("-" * 40)