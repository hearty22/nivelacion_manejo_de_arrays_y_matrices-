def ejecutar_actividad():
    # Inicialización de la matriz principal
    matriz_personas = []

    print("--- INICIO DE CARGA DE DATOS ---")
    print("(Escriba 'finalizar' o 'terminado' en el nombre para salir)")

    while True:
        nombre = input("\nIngrese nombre: ").strip()

        # Opción de finalización según consigna
        if nombre.lower() in ["finalizar", "terminado"]:
            break

        try:
            edad = int(input(f"Ingrese edad de {nombre}: "))
            nota = float(input(f"Ingrese nota de {nombre}: "))

            # Se guarda como fila de matriz: [nombre, edad, nota]
            matriz_personas.append([nombre, edad, nota])

        except ValueError:
            print(">>> ERROR: La edad y la nota deben ser valores numéricos.")

    # Verificación de datos existentes
    if not matriz_personas:
        print("\nNo se registraron datos en el sistema.")
        return

    # SALIDA 1: Lista original
    print("\n--- LISTADO COMPLETO (ORDEN DE CARGA) ---")
    for persona in matriz_personas:
        print(f"Nombre: {persona[0]} | Edad: {persona[1]} | Nota: {persona[2]}")

    # SALIDA 2: Listado ordenado por nota (Mayor a Menor)
    # Usamos la posición [2] de la sub-lista para ordenar
    lista_ordenada = sorted(matriz_personas, key=lambda x: x[2], reverse=True)

    print("\n--- LISTADO ORDENADO POR NOTA (MAYOR A MENOR) ---")
    for p in lista_ordenada:
        print(f"Nota: {p[2]} - Estudiante: {p[0]}")

    # SALIDA 3: Promedio general
    suma_notas = sum(p[2] for p in matriz_personas)
    promedio = suma_notas / len(matriz_personas)

    print("-" * 40)
    print(f"PROMEDIO GENERAL DE NOTAS: {promedio:.2f}")
    print("-" * 40)


if __name__ == "__main__":
    ejecutar_actividad()
