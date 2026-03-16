# Registro de Personas con Notas (CLI)

## Descripción del Trabajo
Actividad de consola para ingresar datos de varias personas:
- nombre
- edad
- nota

El programa finaliza cuando el usuario ingresa una palabra de control (`finalizar` o `terminado`) en el nombre y luego muestra:
1. Listado original (orden de ingreso).
2. Listado ordenado por nota (mayor a menor).
3. Promedio general de notas.

Se solicita entrega en JavaScript y Python. Este README describe el flujo como un trabajo simple, no como un proyecto complejo.

---

##  Objetivo
Crear una aplicación en **línea de comandos** que:
- permita ingresar varias personas.
- termine por opción del usuario.
- muestre reportes completos y ordenados.
- calcule el promedio de notas.

---

##  Estructura de datos
- Lista principal tipo matriz (array de arrays).
- Cada persona: `[nombre, edad, nota]`.

---

##  Algoritmo
1. Entrada:
   - Pedir nombre. Si es `finalizar` o `terminado`, termina.
   - Pedir edad (número, validado).
   - Pedir nota (número, validado).
   - Guardar en matriz.
2. Procesamiento:
   - Generar copia original.
   - Ordenar por nota (descendente) en copia.
   - Calcular promedio de notas.
3. Salida:
   - Mostrar lista original.
   - Mostrar lista ordenada por nota.
   - Mostrar promedio con 2 decimales.

---

##  Uso en JavaScript

- Archivo sugerido: `main.js`.
- Ejecución: `node main.js`.
- Terminación: escribir `finalizar` o `terminado` en el prompt de nombre.

Mensajes sugeridos:
- `Ingresa nombre (o "finalizar" para terminar):`
- `Ingresa edad:`
- `Ingresa nota:`
- `-- LISTADO ORIGINAL --`
- `-- LISTADO ORDENADO POR NOTA (DESC) --`
- `Promedio de notas: 7.45`

---

##  Uso en Python

- Archivo sugerido: `main.py`.
- Ejecución: `python3 main.py`.
- Terminación: `finalizar` o `terminado`.

---

##  Ejemplo de salida

### Lista original
```
1. Juan, 20 años, nota 7
2. Ana, 21 años, nota 9.5
3. Luis, 19 años, nota 6
```

### Ordenado por nota (desc)
```
1. Ana, 21 años, nota 9.5
2. Juan, 20 años, nota 7
3. Luis, 19 años, nota 6
```

### Promedio
```
Promedio general de notas: 7.50
```

---


