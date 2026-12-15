# Programación I — Repositorio de Trabajos Prácticos

**Facultad de Ingeniería Informática**

Repositorio con los ejercicios prácticos de la materia **Programación I** y el
**Trabajo Práctico (TPO – SPRINT)** del grupo. Reúne los programas de las distintas
unidades (pilas y colas, listas por comprensión y slicing, matrices, módulos/lambda/
typehints, JSON y bibliotecas especiales) y la aplicación de gestión de una
concesionaria.

> Este documento cumple dos funciones: (1) describir el repositorio y servir de
> índice de los ejercicios, y (2) conservar las **consignas originales** de cada
> trabajo al final del archivo.

---

## Contenido

- [Descripcion general](#descripcion-general)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Indice de ejercicios](#indice-de-ejercicios)
- [Requisitos tecnicos](#requisitos-tecnicos)
- [Como ejecutar](#como-ejecutar)
- [Trabajo Practico: Concesionaria](#trabajo-practico-concesionaria)
- [Consignas (Guia de Trabajos Practicos)](#consignas-guia-de-trabajos-practicos)
- [Observaciones](#observaciones)
- [Licencia](#licencia)

---

## Descripcion general

El repositorio contiene dos bloques principales:

1. **`Exercises-G1/`** — Los ejercicios prácticos de clase, organizados por unidad
   temática. Cada archivo `PROG_NN.py` corresponde a un enunciado de la guía.
2. **`TP - semester-two-group-one/`** — El **Trabajo Práctico** integrador: una
   aplicación de consola para administrar una **concesionaria de autos** (catálogo
   + alquileres), con persistencia en archivos JSON.

El lenguaje utilizado es **Python 3**. La mayoría de los ejercicios usan únicamente
la biblioteca estándar (`random`, `json`, `os`, etc.). Los ejercicios de la Unidad 5
(NumPy, Pandas, Matplotlib) están pensados para ejecutarse en un **notebook de
Google Colab**.

---

## Estructura del repositorio

```
semester-two-group-one/
├── README.md                  # Este archivo
├── LICENSE                    # Licencia MIT
├── autos.json                 # Archivo de datos generado/suelto (ver Observaciones)
├── Exercises-G1/              # Ejercicios de clase organizados por unidad
│   ├── Pilas y Colas/                     # PROG_10 ... PROG_19
│   ├── Listas por comprensión y Slicing/  # PROG_20 ... PROG_30
│   ├── Matrices/                          # PROG_00 ... PROG_03
│   ├── Modulos, Lambda & Typehints/       # PROG_31 y PROG_33.py (módulos)
│   ├── json/                              # PROG_41.py (CRUD sobre JSON)
│   ├── Ejercicios - Octavio Da Silva/     # Nivel_1.py (ejercicios varios)
│   ├── Unidad 5 - Modulos Especiales (Colab)/   # Colab_Ej10.py, Colab_Ej12.py (NumPy, Matplotlib)
│   ├── Unidad 6 - Archivos y Excepciones/       # PROG_34, 36, 37, 38, 40 y USO_EXCEPCIONES.py
│   ├── Unidad 7 - CRUD JSON/                    # PROG_41.py, PROG_43.py
│   ├── Unidad 8 - Recursividad/                 # PROG_44, 46, 47 y PROG_49.py
│   └── TP - semester-two-group-one/       # Versión anterior del TP (legado)
└── TP - semester-two-group-one/           # Trabajo Práctico integrador
    ├── menu.py                # Menú principal (usuario / empresa)
    ├── crud.py                # CRUD del catálogo de autos
    ├── usuarios.py            # Ingreso y registro de usuarios
    ├── informe.py             # Constantes, rutas y precarga de datos
    ├── pruebas.py             # Archivo vacío (placeholder)
    ├── autos.json             # Datos del catálogo (se genera al ejecutar)
    ├── usuarios.json          # Usuarios y sus alquileres (se genera al ejecutar)
    └── documentacion/         # Documentación técnica y manual de usuario
        ├── README.md
        ├── DOCUMENTACION_TECNICA.md
        ├── MANUAL_DE_USUARIO.md
        └── presentacion_rentar.html
```

> `autos.json` y `usuarios.json` los genera el programa en tiempo de ejecución (con
> `python informe.py`) y no se versionan. Los alquileres de cada usuario se guardan
> dentro de `usuarios.json`; ya no existe un `rentados.json` aparte.

---

## Indice de ejercicios

Cada enlace lleva al archivo con la resolución del ejercicio.

### Pilas y Colas

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_10 | Verificar si una palabra es palíndromo usando una pila. | [PROG_10.PY](<Exercises-G1/Pilas y Colas/PROG_10.PY>) |
| PROG_11 | Separar una pila de enteros en dos pilas: pares e impares. | [PROG_11.PY](<Exercises-G1/Pilas y Colas/PROG_11.PY>) |
| PROG_12 | Ordenar una pila desordenada usando pilas auxiliares. | [PROG_12.py](<Exercises-G1/Pilas y Colas/PROG_12.py>) |
| PROG_13 | Bodega de avión: valijas apiladas en dos pilas (A y B). | [PROG_13.py](<Exercises-G1/Pilas y Colas/PROG_13.py>) |
| PROG_14 | Centro de logística: separar productos óptimos y defectuosos. | [PROG_14.py](<Exercises-G1/Pilas y Colas/PROG_14.py>) |
| PROG_15 | Tren de mercancías: vagones como pilas con capacidad máxima. | [PROG_15.py](<Exercises-G1/Pilas y Colas/PROG_15.py>) |
| PROG_16 | Centro de salud: gestión de turnos de pacientes (cola). | [PROG_16.py](<Exercises-G1/Pilas y Colas/PROG_16.py>) |
| PROG_17 | Atención rápida para pacientes prioritarios (cola con prioridad). | [PROG_17.py](<Exercises-G1/Pilas y Colas/PROG_17.py>) |
| PROG_18 | Estación de peaje con 3 cabinas (colas). | [PROG_18.py](<Exercises-G1/Pilas y Colas/PROG_18.py>) |
| PROG_19 | Minimarket: administración de la heladera de lácteos. | [PROG_19.py](<Exercises-G1/Pilas y Colas/PROG_19.py>) |

### Listas por comprension y Slicing

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_20 | Generación de un mapa/matriz aleatoria con listas por comprensión. | [PROG_20.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_20.py>) |
| PROG_21 | Submuestreo y binarización de una imagen (slicing `::2`). | [PROG_21.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_21.py>) |
| PROG_22 | Encriptado/desencriptado de un mensaje con slicing y comprensión. | [PROG_22.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_22.py>) |
| PROG_23 | Conjuntos de números pares e impares. | [PROG_23.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_23.py>) |
| PROG_24 | Variante del ejercicio anterior usando conjuntos. | [PROG_24.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_24.py>) |
| PROG_25 | Ubicar oficinas mediante un conjunto de tuplas. | [PROG_25.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_25.py>) |
| PROG_26 | Generar todas las fichas de un dominó (listas, tuplas y conjuntos). | [PROG_26.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_26.py>) |
| PROG_27 | Sistema de gestión de perfumería con diccionarios paralelos. | [PROG_27.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_27.py>) |
| PROG_28 | Simulación de lotería con diccionarios, conjuntos y `random`. | [PROG_28.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_28.py>) |
| PROG_29 | Cálculo de ganancias a partir de precios y ventas (diccionarios). | [PROG_29.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_29.py>) |
| PROG_30 | AGIP: conteo de parcelas y recaudación ABL sobre una matriz 5x5. | [PROG_30.py](<Exercises-G1/Listas por comprensión y Slicing/PROG_30.py>) |

### Matrices

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_00 (JRG) | Cuadrado mágico: verificación de sumas de filas, columnas y diagonales. | [PROG_00_JRG.py](<Exercises-G1/Matrices/PROG_00_JRG.py>) |
| PROG_00 (Juan/Benja) | Creación de una matriz a partir de un tamaño ingresado. | [PROG_00_JUAN_BENJA.py](<Exercises-G1/Matrices/PROG_00_JUAN_BENJA.py>) |
| PROG_00 (crear matriz) | Crear una matriz del tamaño indicado por el usuario. | [PROG_00_crarmatriz.py](<Exercises-G1/Matrices/PROG_00_crarmatriz.py>) |
| PROG_00 (matriz mágica) | Construcción/validación de una matriz mágica. | [PROG_00_matrizmagica.py](<Exercises-G1/Matrices/PROG_00_matrizmagica.py>) |
| PROG_01 | Juego "mapa del tesoro" sobre una matriz, con pistas limitadas. | [PROG_01.py](<Exercises-G1/Matrices/PROG_01.py>) |
| PROG_02 | Menú de funciones de matrices (marco, equis, etc.). | [PROG_02.py](<Exercises-G1/Matrices/PROG_02.py>) |
| PROG_02.1 | Matriz con marco. | [PROG_02_01.PY](<Exercises-G1/Matrices/PROG_02_01.PY>) |
| PROG_02.2 | Matriz en forma de equis. | [PROG_02_02.PY](<Exercises-G1/Matrices/PROG_02_02.PY>) |
| PROG_02.3 | Triángulo superior izquierdo. | [PROG_02_03.PY](<Exercises-G1/Matrices/PROG_02_03.PY>) |
| PROG_02.4 | Matriz "serpiente". | [PROG_02_4.py](<Exercises-G1/Matrices/PROG_02_4.py>) |
| PROG_02.5 | Matriz "tablero". | [PROG_02_5.py](<Exercises-G1/Matrices/PROG_02_5.py>) |
| PROG_02.6 | Matriz de diagonales. | [PROG_02_6.py](<Exercises-G1/Matrices/PROG_02_6.py>) |
| PROG_03 | Ejercicio con código prearmado (no modificar). | [PROG_03.py](<Exercises-G1/Matrices/PROG_03.py>) |

### Modulos, Lambda y Typehints

| Ejercicio | Descripcion | Archivos |
|-----------|-------------|----------|
| PROG_31 | Simulador de cosecha de manzanas: módulo + programa principal con typehints. | [manzanas.py](<Exercises-G1/Modulos, Lambda & Typehints/PROG_31/manzanas.py>), [main.py](<Exercises-G1/Modulos, Lambda & Typehints/PROG_31/main.py>) |
| PROG_33 | Gestión de vivero: catálogo de plantas y filtros con `filter`/`map`/`sorted`. | [Vivero.py](<Exercises-G1/Modulos, Lambda & Typehints/PROG_33.py/Vivero.py>), [Funciones.py](<Exercises-G1/Modulos, Lambda & Typehints/PROG_33.py/Funciones.py>) |

### Archivos JSON

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_41 | CRUD sobre `cosecha.json` (crear, leer, editar y eliminar registros). | [PROG_41.py](<Exercises-G1/json/PROG_41.py>) |

### Otros ejercicios

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| Nivel_1 | Ejercicios varios (por ejemplo, factorial de n). | [Nivel_1.py](<Exercises-G1/Ejercicios - Octavio Da Silva/Nivel_1.py>) |

### Unidad 5: Modulos Especiales (Colab)

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| Colab_Ej10 | Álgebra matricial con NumPy: matriz 2×2, determinante, autovalores, inversa e identidad. | [Colab_Ej10.py](<Exercises-G1/Unidad 5 - Modulos Especiales (Colab)/Colab_Ej10.py>) |
| Colab_Ej12 | Visualización con Matplotlib: barras, torta y dispersión (scatter) de datos. | [Colab_Ej12.py](<Exercises-G1/Unidad 5 - Modulos Especiales (Colab)/Colab_Ej12.py>) |

### Unidad 6: Archivos y Excepciones

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_34 | Leer llegaron.txt y salieron.txt para generar abandonaron.txt (conjuntos). | [PROG_34.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/PROG_34.py>) |
| PROG_36 | Robot 10×10: mover en matriz y lanzar IndexError si choca con los bordes. | [PROG_36.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/PROG_36.py>) |
| PROG_37 | Guardar insumos en insumos.txt, contar en diccionario y validar precios con ValueError. | [PROG_37.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/PROG_37.py>) |
| PROG_38 | Leer cosecha.csv, armar matriz {id_arbol: {mes: peso}} y hallar manzanas más pesadas. | [PROG_38.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/PROG_38.py>) |
| PROG_40 | Leer vivero.csv, agregar plantas en modo append y filtrar por urgencia de riego. | [PROG_40.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/PROG_40.py>) |
| USO_EXCEPCIONES | Refactorizar programas con try-except (palíndromo, pares/impares, suma recursiva). | [USO_EXCEPCIONES.py](<Exercises-G1/Unidad 6 - Archivos y Excepciones/USO_EXCEPCIONES.py>) |

### Unidad 7: CRUD JSON

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_41 | CRUD sobre cosecha.json (crear, leer, editar y eliminar registros). | [PROG_41.py](<Exercises-G1/Unidad 7 - CRUD JSON/PROG_41.py>) |
| PROG_43 | CRUD Vivero sobre vivero.json (crear, leer, resetear riego y eliminar plantas). | [PROG_43.py](<Exercises-G1/Unidad 7 - CRUD JSON/PROG_43.py>) |

### Unidad 8: Recursividad

| Ejercicio | Descripcion | Archivo |
|-----------|-------------|---------|
| PROG_44 | Función recursiva cuenta_regresiva(n) hasta "¡Despegue!". | [PROG_44.py](<Exercises-G1/Unidad 8 - Recursividad/PROG_44.py>) |
| PROG_46 | Función recursiva potencia(base, exponente) sin ** ni math.pow(). | [PROG_46.py](<Exercises-G1/Unidad 8 - Recursividad/PROG_46.py>) |
| PROG_47 | Función recursiva suma_lista(lista). | [PROG_47.py](<Exercises-G1/Unidad 8 - Recursividad/PROG_47.py>) |
| PROG_49 | Función recursiva contar_caracter(texto, c). | [PROG_49.py](<Exercises-G1/Unidad 8 - Recursividad/PROG_49.py>) |

---

## Requisitos tecnicos

- **Lenguaje:** Python 3 (se recomienda **3.10+**; algunos archivos usan anotaciones
  de tipo como `list[dict]` / `dict[dict]`, que requieren 3.9+).
- **Biblioteca estándar:** `random`, `json`, `os`, entre otros. La mayoría de los
  ejercicios no requiere instalar nada.
- **Dependencia del TP:** el Trabajo Práctico (concesionaria) usa **`pandas`** para
  las tablas de los informes (`pip install pandas`).
- **Dependencias opcionales (Unidad 5 — para Colab):**
  - `numpy` (álgebra matricial),
  - `pandas` (DataFrames),
  - `matplotlib` (gráficos).
- **Editor sugerido:** VS Code o cualquier editor de texto.

---

## Como ejecutar

Cada ejercicio es un script independiente. Abrí una terminal en la raíz del
repositorio y ejecutá el archivo con Python.

```bash
# Ejemplo: un ejercicio de pilas y colas
python "Exercises-G1/Pilas y Colas/PROG_10.PY"

# Ejemplo: un ejercicio de listas por comprensión
python "Exercises-G1/Listas por comprensión y Slicing/PROG_20.py"
```

Para los ejercicios con **módulos** (varios archivos), ejecutá el `main.py` desde su
propia carpeta:

```bash
cd "Exercises-G1/Modulos, Lambda & Typehints/PROG_31"
python main.py
```

> Los ejercicios de la **Unidad 5** (NumPy / Pandas / Matplotlib) se resuelven en un
> notebook de Google Colab, no como script local.

---

## Trabajo Practico: Concesionaria

El TP integrador está en la carpeta **`TP - semester-two-group-one/`** y consiste en
una aplicación de consola para administrar una **concesionaria**: catálogo de autos
con CRUD y registro de alquileres, con persistencia en archivos JSON.

| Módulo | Rol |
|--------|-----|
| `menu.py` | Menú principal: submenú de usuario (ingreso/alquileres) y de empresa (informes). |
| `crud.py` | Alta, baja, modificación y consulta del catálogo de autos. |
| `usuarios.py` | Ingreso (login) y registro de usuarios. |
| `informe.py` | Constantes compartidas, rutas y precarga de autos/usuarios. |
| `autos.json` | Persistencia del catálogo (diccionario de diccionarios; se genera al ejecutar). |
| `usuarios.json` | Persistencia de usuarios y sus alquileres (se genera al ejecutar). |

**Ejecución:**

```bash
cd "TP - semester-two-group-one"
pip install pandas   # dependencia para las tablas de los informes
python informe.py    # genera autos.json y usuarios.json (si no existen)
python menu.py       # Aplicación principal (usuario / empresa)
python crud.py       # Administración del catálogo (CRUD)
```

La documentación completa del TP está en la carpeta
[`documentacion/`](<TP - semester-two-group-one/documentacion/README.md>):

- [Documentación técnica](<TP - semester-two-group-one/documentacion/DOCUMENTACION_TECNICA.md>)
- [Manual de usuario](<TP - semester-two-group-one/documentacion/MANUAL_DE_USUARIO.md>)

---

## Consignas (Guia de Trabajos Practicos)

**Facultad de Ingeniería Informática**

---

## Unidad 2: Algoritmos y Transformación de Datos

### PROG_21

Un satélite en órbita necesita enviar fotos a la Tierra, pero la velocidad de conexión es extremadamente lenta. Para solucionar esto, el equipo de ingeniería diseñó un algoritmo de dos pasos para reducir el peso de las imágenes antes de enviarlas:

1. **Submuestreo:** Reduce el tamaño de la imagen a la mitad recortando píxeles.
2. **Binarización:** Simplifica los colores a solo dos tonos (Blanco y Negro) usando un umbral de brillo. Las imágenes se representan como matrices de enteros entre 0 (Negro) y 9 (Blanco).

**Consignas:**

1. **La Imagen Original:** Crear una matriz de $8 \times 8$ que represente una foto en escala de grises. (Podemos usar IA para trabajar con una imagen prefijada con una forma reconocible, como una carita o un corazón, o generarla con `random.randint(0, 9)`).
2. **Paso 1 - Reducción de Tamaño (Slicing):** Crear una nueva matriz `imagen_reducida` de $4 \times 4$ tomando solo 1 de cada 2 píxeles (las filas y columnas pares).
* **Requisito:** Utilizar slicing con paso 2 (`::2`) dentro de una lista por comprensión:
```python
imagen_reducida = [fila[::2] for fila in imagen_original[::2]]

```




3. **Paso 2 - Simplificación de Color (Listas por Comprensión con condición):** Generar una matriz `imagen_binaria` a partir de la reducida. Si el valor del píxel es mayor o igual a 5, se convierte en 1 (Luz), de lo contrario en 0 (Sombra).
* **Requisito:** Utilizar una lista por comprensión con expresión `if-else`.


4. **Visualización en Pantalla (Bonus Visual):** Muestra la imagen original y la comprimida en la consola reemplazando los números 0 y 1 por caracteres visuales (por ejemplo `"  "` para 0 y `"██"` para 1).

**Código de ayuda:**

```python
# ==========================================
# 4. Renderizado Visual (ASCII / Emojis)
# ==========================================
print("--- RESULTADO VISUAL EN CONSOLA ---")
for fila in imagen_binaria:
    # Convertimos 1 a cuadro blanco y 0 a cuadro negro
    linea_visual = "".join([" " if pixel == 1 else " " for pixel in fila])
    print(linea_visual)

```

---

### PROG_22

El departamento de ciberseguridad necesita enviar mensajes encriptados a los agentes en campo. Tu tarea será construir el algoritmo de encriptado utilizando herramientas nativas de Python y luego utilizar Inteligencia Artificial (ChatGPT, Gemini, etc.) como asistente para desarrollar el desencriptador, documentando todo el proceso.

#### Parte 1: El Encriptador (Programación en Python)

Escriban un script en Python que tome el siguiente mensaje base:

* **Mensaje:** `"Hola James Bond, deberás ir a Cabildo y Juramento. Fin del Mensaje"`
* **Resultado:** `"101j97sn101m l101d n105f .111tn101m97r117j y 111dl105b97c 97 r105 sár101b101d ,dn111b s101m97j 97l111h"`

**Pasos de transformación:**

1. **Inversión y Normalización:** Invierte el texto completo y conviértelo a minúsculas. Es obligatorio utilizar slicing.
2. **Sustitución por ASCII:** Genera el mensaje cifrado final reemplazando cada vocal (`a, e, i, o, u`) por su correspondiente código ASCII (convertido a texto). Es obligatorio utilizar una Lista por Comprensión y `.join()`.
3. Muestra por pantalla el mensaje encriptado resultante.

#### Parte 2: El Desafío de Desencriptación con IA

Una vez que tengan el mensaje encriptado:

1. Utilizar una herramienta de Inteligencia Artificial para solicitarle que cree una función en Python capaz de desencriptar el texto y recuperar la frase original.
2. Ejecutar el código proporcionado por la IA y verificar si recupera el texto exactamente como era al principio.
3. Documentar el resultado final:
* ¿Cómo resolvió la IA el problema de devolver los códigos ASCII (como `'101'` o `'97'`) a sus vocales originales?
* ¿En qué parte del código de la IA se utilizó slicing para volver a dar vuelta la cadena?



---

## Unidad 3.1: Conjuntos

## Unidad 3.2: Diccionarios

### PROG_27

Una perfumería necesita un sistema básico para gestionar sus productos sin usar estructuras complejas. Para ello, se utilizarán tres diccionarios paralelos sincronizados mediante el código de producto (string de 6 caracteres):

* `nombres`: relaciona el código con la descripción del producto.
* `precios`: relaciona el código con el precio unitario (float).
* `stock`: relaciona el código con la cantidad disponible (int).

Escribir un programa con un menú interactivo que permita:

1. **Consultar catálogo:** Mostrar código, nombre, precio y stock de todos los productos.
2. **Agregar producto:** Pedir datos e insertarlos en los tres diccionarios (validar que el código no exista previa ni posteriormente).
3. **Eliminar producto:** Eliminar la clave indicada de los tres diccionarios.
4. **Modificar precio:** Actualizar el valor en el diccionario de precios.
5. **Registrar Compra / Venta (Modificar Stock):** Sumar stock si es compra o restar si es venta (validando que no quede stock negativo).
6. **Salir.**

**Código Base:**

```python
nombres = {
    "SHAM01": "Shampoo Neutro 500ml",
    "ENJU01": "Acondicionador Brillo",
    "JABO01": "Jabón de Glicerina",
    "DESO01": "Desodorante Roll-On"
}
precios = {
    "SHAM01": 4500.50,
    "ENJU01": 4800.00,
    "JABO01": 1200.00,
    "DESO01": 3100.25
}
stock = {
    "SHAM01": 15,
    "ENJU01": 10,
    "JABO01": 40,
    "DESO01": 25
}

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE PERFUMERÍA ---")
    print("1. Consultar catálogo y stock")
    print("2. Agregar nuevo producto")
    print("3. Eliminar producto")
    print("4. Modificar precio")
    print("5. Actualizar stock (Compra/Venta)")
    print("6. Salir")

opcion = ""
while opcion != "6":
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        # TODO: Recorrer uno de los diccionarios y mostrar la información combinada
        pass
    elif opcion == "2":
        # TODO: Pedir codigo, nombre, precio y stock.
        # Verificar que el código NO exista antes de agregar.
        pass
    elif opcion == "3":
        # TODO: Pedir código a eliminar y quitarlo de los 3 diccionarios.
        pass
    elif opcion == "4":
        # TODO: Pedir código y nuevo precio. Actualizar el diccionario correspondiente.
        pass
    elif opcion == "5":
        # TODO: Pedir código, tipo de operación (C: compra / V: venta) y cantidad.
        # Ajustar el stock validando que haya unidades suficientes si es venta.
        pass
    elif opcion == "6":
        print("Saliendo del sistema...")
    else:
        print("Opción inválida. Intente nuevamente.")

```
### PROG_30

La Agencia de Administración Gubernamental de Ingresos Públicos (AGIP) nos solicita procesar parcelas representadas en una matriz de $5 \times 5$ píxeles. Cada celda de la imagen representa un tipo de terreno o edificación:

* `'CH'`: Hogares con techo de chapa (ABL mensual: $2.000)
* `'TE'`: Hogares con techo de tejas (ABL mensual: $2.500)
* `'LO'`: Hogares con techo de losa/cemento (ABL mensual: $3.500)
* `'AV'`: Vía pública / Avenidas (No paga impuesto)

A partir del mapa satelital provisto:

1. Recorrer la imagen e ir contabilizando en un diccionario `conteo_hogares` la cantidad de parcelas pertenecientes a cada categoría de construcción.
2. Calcular el subtotal acumulado a cobrar en un diccionario `recaudacion_subtotal` multiplicando el conteo por el impuesto correspondiente.
3. Calcular e imprimir el Total General Recaudado por mes en dicha zona.

*Tip:* predefinir las tarifas en un diccionario base de consulta:
`tarifas = {'CH': 2000, 'TE': 2500, 'LO': 3500}`

**Código Base:**

```python
# Mapa satelital de 5x5 parcelas
mapa_satelital = [
    ['TE', 'TE', 'AV', 'LO', 'LO'],
    ['LO', 'TE', 'AV', 'TE', 'CH'],
    ['AV', 'AV', 'AV', 'AV', 'AV'],
    ['TE', 'LO', 'AV', 'LO', 'TE'],
    ['TE', 'LO', 'AV', 'TE', 'LO']
]

# Diccionario de tarifas ABL por tipo de edificación
tarifas_abl = {
    'CH': 2000,
    'TE': 2500,
    'LO': 3500
}

# Diccionario para contar los tipos de parcelas
conteo_hogares = {
    'CH': 0,
    'TE': 0,
    'LO': 0,
    'AV': 0
}

# TODO 1: Recorrer la matriz mapa_satelital (bucle anidado para filas y celdas)
# e ir incrementando los contadores en conteo_hogares.

# TODO 2: Crear el diccionario recaudacion_subtotal calculando (conteo * tarifa)
# para las categorías imponibles ('CH', 'TE', 'LO').

# TODO 3: Mostrar el reporte final:
# - Cantidad de construcciones por tipo
# - Subtotal a cobrar por cada tipo
# - Suma total general recaudada por la zona

```

---

## Unidad 4: Módulos, Lambda & Typehints

### PROG_31

Una empresa frutícola nos solicita crear un simulador de cosecha de manzanas en memoria. Debemos construir un módulo llamado `manzanas.py` que contenga la lógica de generación de datos y cálculo de métricas, y un programa principal `main.py` que lo invoque y muestre un informe por pantalla.

**Requerimientos del módulo `manzanas.py`:**

1. `obtener_dias_mes(mes: int) -> int`: Función auxiliar que retorne la cantidad máxima de días de un mes (Febrero = 28; Abril, Junio, Septiembre, Noviembre = 30; el resto = 31).
2. `generar_cosecha(cantidad_registros: int) -> list[dict]`: Genera una lista de diccionarios que simulan manzanas cosechadas. Cada diccionario tendrá la estructura:
* `peso`: Entero aleatorio entre 100 y 600 gramos.
* `id_arbol`: Entero aleatorio de 1 a 100 (representa los 100 árboles del campo).
* `mes`: Entero aleatorio entre 1 y 12.
* `dia`: Entero aleatorio entre 1 y la cantidad máxima de días de ese mes.


3. `calcular_totales(cosecha: list[dict]) -> dict`: Retorna un diccionario con el peso total en kg cosechados y la cantidad total de registros procesados.

#### Plantilla Base - `manzanas.py`

```python
import random

def obtener_dias_mes(mes: int) -> int:
    """Retorna la cantidad máxima de días correspondientes a un mes (1 a 12)."""
    # TODO: Implementar la lógica para retornar 28, 30 o 31 según el mes.
    pass

def generar_cosecha(cantidad_registros: int = 10000) -> list[dict]:
    """Genera una lista de diccionarios con datos aleatorios de cosecha."""
    cosecha = []
    for _ in range(cantidad_registros):
        mes_rand = random.randint(1, 12)
        dias_max = obtener_dias_mes(mes_rand)
        registro = {
            "peso": 0,      # TODO: Valor aleatorio entre 100 y 600
            "id_arbol": 0,  # TODO: Valor aleatorio entre 1 y 100
            "mes": mes_rand,
            "dia": 0        # TODO: Valor aleatorio entre 1 y dias_max
        }
        cosecha.append(registro)
    return cosecha

def calcular_totales(cosecha: list[dict]) -> dict:
    """Calcula el peso total en kilogramos y el total de registros de la cosecha."""
    # TODO: Recorrer la lista, sumar los pesos en gramos y convertir a kg
    return {
        "total_registros": 0,
        "peso_total_kg": 0.0
    }

```

#### Plantilla Base - `main.py`

```python
# TODO: Importar el módulo manzanas adecuadamente

def main() -> None:
    print("=== SIMULADOR DE COSECHA DE MANZANAS ===")
    # 1. Generar la cosecha
    CANTIDAD = 10000
    print(f"Generando {CANTIDAD} registros de cosecha...")
    registros = manzanas.generar_cosecha(CANTIDAD)
    
    # 2. Calcular y mostrar totales
    totales = manzanas.calcular_totales(registros)
    print(f"\nRegistros generados: {totales['total_registros']}")
    print(f"Peso total cosechado: {totales['peso_total_kg']:.2f} kg")

if __name__ == "__main__":
    main()

```

---

### PROG_32

Un tambo automatizado requiere un módulo para registrar las sesiones de ordeñe diarias y monitorear la cadena de frío de la leche en los tanques de recolección.

1. `simular_ordeñe(cantidad_vacas: int, turno: str) -> list[dict]`: Genera una lista de eventos de ordeñe. Cada registro contiene:
* `vaca_id`: Identificador único (1 a cantidad_vacas).
* `litros`: Número aleatorio entre 8.0 y 25.0 litros.
* `temperatura_tanque`: Float aleatorio entre 3.0 °C y 7.0 °C.
* `turno`: Cadena indicando 'Mañana' o 'Tarde'.


2. `filtrar_alertas_cadena_frio(ordeñes: list[dict], temp_limite: float = 4.5) -> list[dict]`: Retorna una lista con únicamente los eventos de ordeñe donde la temperatura del tanque superó el límite de seguridad de conservación.
3. `calcular_promedio_litros(ordeñes: list[dict]) -> float`: Calcula la producción promedio de leche por vaca en el ordeñe.

#### Plantilla Base - `tambo.py`

```python
import random

def simular_ordeñe(cantidad_vacas: int, turno: str) -> list[dict]:
    """Genera registros de ordeñe para un lote de vacas en un turno dado."""
    eventos = []
    for vaca_id in range(1, cantidad_vacas + 1):
        evento = {
            "vaca_id": vaca_id,
            "litros": 0.0,              # TODO: aleatorio entre 8.0 y 25.0
            "temperatura_tanque": 0.0,  # TODO: aleatorio entre 3.0 y 6.5
            "turno": turno
        }
        eventos.append(evento)
    return eventos

def filtrar_alertas_cadena_frio(ordeñes: list[dict], temp_limite: float = 4.5) -> list[dict]:
    """Filtra y retorna aquellos ordeñes cuya temperatura supere la máxima permitida."""
    # TODO: Retornar sublista con eventos cuya temperatura sea mayor a temp_limite
    pass

def calcular_promedio_litros(ordeñes: list[dict]) -> float:
    """Calcula la media de litros recolectados por evento de ordeñe."""
    # TODO: Calcular y retornar el promedio de litros
    pass

```

#### Plantilla Base - `main.py`

```python
import tambo

def main() -> None:
    print("=== SISTEMA DE MONITOREO DE TAMBO ===")
    VACAS = 50
    print(f"Simulando ordeñe de la mañana para {VACAS} vacas...")
    ordeñe_manana = tambo.simular_ordeñe(VACAS, "Mañana")
    
    # Promedio de litros
    promedio = tambo.calcular_promedio_litros(ordeñe_manana)
    print(f"Producción promedio por vaca: {promedio:.2f} litros")
    
    # Control de calidad de temperatura
    alertas = tambo.filtrar_alertas_cadena_frio(ordeñe_manana, temp_limite=4.5)
    print(f"\n[ALERTA DE SEGURIDAD] Se detectaron {len(alertas)} ordeñes fuera de temperatura (< 4.5°C).")

if __name__ == "__main__":
    main()

```

---

### PROG_33

Un vivero necesita un sistema para administrar el catálogo de sus plantas aromáticas y ornamentales, permitiendo actualizar precios por inflación y detectar qué especies requieren riego inmediato.

1. `obtener_catalogo_inicial() -> list[dict]`: Devuelve una lista base con al menos 5 plantas. Cada planta se representa como:
* `id`: Entero identificador.
* `nombre`: Cadena (ej. "Albahaca", "Menta", "Lavanda").
* `precio`: Float.
* `dias_sin_regar`: Entero.
* `frecuencia_riego_dias`: Entero (cada cuántos días debe regarse).


2. `aplicar_aumento_precios(catalogo: list[dict], porcentaje: float) -> list[dict]`: Modifica o genera un catálogo actualizado donde el precio de cada planta se incrementa según el porcentaje indicado.
3. `obtener_plantas_para_regar(catalogo: list[dict]) -> list[dict]`: Filtra y retorna las plantas cuyo `dias_sin_regar` sea igual o mayor a su `frecuencia_riego_dias`.

#### Plantilla Base - `vivero.py`

```python
def obtener_catalogo_inicial() -> list[dict]:
    """Retorna el catálogo por defecto de plantas en el vivero."""
    return [
        {"id": 1, "nombre": "Albahaca", "precio": 1200.0, "dias_sin_regar": 3, "frecuencia_riego_dias": 2},
        {"id": 2, "nombre": "Menta", "precio": 1500.0, "dias_sin_regar": 1, "frecuencia_riego_dias": 2},
        {"id": 3, "nombre": "Lavanda", "precio": 2800.0, "dias_sin_regar": 5, "frecuencia_riego_dias": 4},
        {"id": 4, "nombre": "Romero", "precio": 2100.0, "dias_sin_regar": 2, "frecuencia_riego_dias": 5},
        {"id": 5, "nombre": "Manzanilla", "precio": 1100.0, "dias_sin_regar": 4, "frecuencia_riego_dias": 3},
    ]

def aplicar_aumento_precios(catalogo: list[dict], porcentaje: float) -> list[dict]:
    """Aplica un incremento porcentual al precio de cada planta."""
    # TODO: Recorrer el catálogo y actualizar el campo 'precio' aumentando un 'porcentaje' %
    pass

def obtener_plantas_para_regar(catalogo: list[dict]) -> list[dict]:
    """Retorna aquellas plantas que superaron o igualaron sus días de riego límite."""
    # TODO: Filtrar las plantas donde dias_sin_regar >= frecuencia_riego_dias
    pass

```

#### Plantilla Base - `main.py`

```python
import vivero

def main() -> None:
    print("=== SISTEMA DE GESTIÓN DE VIVERO ===")
    catalogo = vivero.obtener_catalogo_inicial()
    
    # 1. Revisar plantas con necesidad de riego
    a_regar = vivero.obtener_plantas_para_regar(catalogo)
    print("\nPlantas que requieren riego urgente:")
    for p in a_regar:
        print(f" - {p['nombre']}: Lleva {p['dias_sin_regar']} días sin agua (Max: {p['frecuencia_riego_dias']})")
        
    # 2. Actualizar precios
    AUMENTO = 15.0 # 15%
    print(f"\nAplicando aumento del {AUMENTO}% por inflación...")
    vivero.aplicar_aumento_precios(catalogo, AUMENTO)
    print("\nPrecios actualizados:")
    for p in catalogo:
        print(f" - {p['nombre']}: ${p['precio']:.2f}")

if __name__ == "__main__":
    main()

```

---

### USO_DE_TYPEHINTS

Elige tres programas de tu preferencia que implementen funciones que retornen elementos y se declaren variables. Realiza la refactorización utilizando Typehints. Una vez termines, pídele a una IA de tu preferencia que realice la misma tarea. ¿Qué diferencias identificas? Guarda los programas como `PROG_NN_V2` (donde `NN` sea el número original del ejercicio).

---

### PROG_31_v2

A partir de la lista de diccionarios de manzanas obtenida mediante `manzanas.generar_cosecha(10000)`, resolver las siguientes consignas en `main.py` utilizando `filter()`, `map()` y `lambda`:

* **Filtrado de Manzanas de Calidad Premium (`filter`):** Filtrar la cosecha para conservar únicamente las manzanas cuyo peso sea igual o superior a 450 gramos.
```python
premium = list(filter(lambda diccionario: diccionario["peso"] >= 450, cosecha))

```


* **Conversión de Unidades de Peso (`map`):** A partir de la lista filtrada de manzanas premium, utilizar `map()` con una función lambda para generar una lista de floats que contenga el peso de cada manzana convertido a kilogramos ($\text{kg} = \text{g} / 1000$).
```python
pesos_kg = list(map(lambda diccionario: round(diccionario["peso"] / 1000, 3), premium))

```


* **Clasificación por Temporada (`map` con condicional):** Utilizar `map()` y una lambda con operador ternario (`if/else`) para crear una lista de cadenas que clasifique cada registro según el mes: "Primer Semestre" si el mes es de 1 a 6, "Segundo Semestre" si el mes es de 7 a 12.
```python
semestres = list(map(lambda diccionario: "Primer Semestre" if diccionario["mes"] <= 6 else "Segundo Semestre", cosecha))

```



---

### PROG_32_v2

A partir de la lista de eventos de ordeñe obtenida mediante `tambo.simular_ordeñe(100, "Mañana")`, resolver:

* **Hallar el Top 5 Vacas Más Productivas (`sorted` desc):** Ordenar la lista de ordeñes de mayor a menor según la cantidad de litros producidos. Obtener las primeras 5 posiciones (Top 5) e imprimir un reporte con su `vaca_id` y `litros`.
```python
top_5_vacas = sorted(ordeñes, key=lambda o: o["litros"], reverse=True)[:5]

```



---

### PROG_33_v2

A partir del catálogo obtenido mediante `vivero.obtener_catalogo_inicial()`, resolver las siguientes consignas combinando las 3 funciones de orden superior (`filter`, `map`, `sorted`):

* **Ranking por Urgencia de Riego (`sorted`):** Ordenar el catálogo de mayor a menor según la diferencia entre los `dias_sin_regar` y su `frecuencia_riego_dias`.
* *Pista:* `lambda p: p["dias_sin_regar"] - p["frecuencia_riego_dias"]`


* **Simulación de Promoción / Descuento (`map`):** Generar una nueva lista con los precios de las plantas aplicando un 20% de descuento solo a aquellas plantas cuyo precio original sea mayor a $2000.0.
* *Pista:* `lambda p: round(p["precio"] * 0.8, 2) if p["precio"] > 2000 else p["precio"]`


* **Filtrado Complejo de Especies (`filter`):** Filtrar el catálogo para obtener solo las plantas que cumplan dos condiciones simultáneas: que su nombre comience con la letra 'M' o 'L' y que su precio sea menor a $2000.0.
```python
plantas_seleccionadas = list(filter(lambda p: (p["nombre"].startswith("M") or p["nombre"].startswith("L")) and p["precio"] < 2000, catalogo))

```



---

## Unidad 5: Módulos Especiales

*Nota:* Este bloque se realizará íntegramente en un Notebook de Google Colab.

### Álgebra Matricial con NumPy

En computación, el manejo de matrices es la base de los gráficos 3D y la Inteligencia Artificial. Vamos a realizar operaciones fundamentales y comprobar sus propiedades.

**Documentación rápida:**

* `np.array([[a, b], [c, d]])`: Crea una matriz manual.
* `np.linalg.det(A)`: Calcula el determinante.
* `np.linalg.inv(A)`: Calcula la matriz inversa.
* `np.linalg.eigvals(A)`: Obtiene los autovalores (eigenvalues).
* `A @ B` o `np.matmul(A, B)`: Multiplicación de matrices.

**Consigna:**

1. Crea una matriz $A$ de $2 \times 2$ con los valores:

$$\begin{pmatrix} 4 & 7 \\ 2 & 6 \end{pmatrix}$$


2. Calcula su Determinante.
3. Calcula sus Autovalores.
4. Calcula su Matriz Inversa ($A^{-1}$).
5. **Demostración:** Multiplica $A$ por $A^{-1}$ y verifica que el resultado sea la Matriz Identidad $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ (puedes usar `np.round()` para limpiar decimales ínfimos).

---

### De Diccionarios a DataFrames con Pandas

Pandas nos permite trabajar con datos como si fueran planillas de Excel, pero con la potencia de Python.

**Guía de pasos sugerida:**

1. **Definir los datos:** Crear un diccionario donde las claves sean los nombres de las columnas (ej: `"Producto"`, `"Ventas"`) y los valores sean listas con los datos.
2. **Crear el DataFrame:** Usar `pd.DataFrame(mi_diccionario)`.
3. **Analizar:** Usa el método `.describe()` para obtener estadísticas rápidas. Podemos ver los datos de cabecera con `.head()`.

**Consigna:**
Registramos la producción de 4 variedades de manzanas. Crear un DataFrame con los siguientes datos:

```python
datos = {
    "Variedad": ["Red Delicious", "Gala", "Granny Smith", "Fuji"],
    "Toneladas": [45, 38, 20, 32],
    "Precio_USD": [1200, 1500, 1300, 1600]
}

```

* **Variedad:** "Red Delicious", "Gala", "Granny Smith", "Fuji".
* **Toneladas:** 45, 38, 20, 32.
* **Precio:** 1200, 1500, 1300, 1600.

**Informe solicitado:**

* Mostrar las primeras 2 filas del DataFrame.
* Calcular el promedio de toneladas cosechadas.
* Agregar una nueva columna llamada `"Total_Ingresos"` que sea el resultado de multiplicar `Toneladas * Precio_USD`.
```python
df["Total_Ingresos"] = df["Toneladas"] * df["Precio_USD"]

```



---

### Visualización de Resultados con Matplotlib

Vamos a graficar los datos del ejercicio anterior.

**Consigna:**
Utilizando el DataFrame de las manzanas, generar los siguientes gráficos:

1. **Gráfico de Barras (Comparativo):**
* **Eje X:** Variedad.
* **Eje Y:** Toneladas.
* **Objetivo:** Ver qué variedad produjo más cantidad.


2. **Gráfico de Torta (Proporcional):**
* **Datos:** `"Total_Ingresos"`.
* **Etiquetas:** Variedad.
* **Objetivo:** Ver qué variedad aportó más dinero al total.


3. **Gráfico X-Y / Dispersión (Relacional):**
* **Eje X:** Toneladas.
* **Eje Y:** Precio.
* **Objetivo:** Analizar si a mayor producción, el precio tiende a subir o bajar.



#### Plantilla Base (Colab)

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- EJERCICIO: NUMPY ---
print("--- NumPy: Matriz 2x2 ---")
A = np.array([[4, 7], [2, 6]])
# TODO: Calcular Det, Inv y multiplicar

# --- EJERCICIO: PANDAS ---
print("\n--- Pandas: Diccionario a DataFrame ---")
datos = {
    "Variedad": ["Red Delicious", "Gala", "Granny Smith", "Fuji"],
    "Toneladas": [45, 38, 20, 32],
    "Precio_USD": [1200, 1500, 1300, 1600]
}
df = pd.DataFrame(datos)
# TODO: Realizar cálculos e informes

# --- EJERCICIO: MATPLOTLIB ---
print("\n--- Matplotlib: Gráficos ---")
# Ejemplo Barras:
plt.figure(figsize=(8, 4))
plt.bar(df["Variedad"], df["Toneladas"], color='#0077C1')
plt.title("Producción por Variedad")
plt.xlabel("Variedad")
plt.ylabel("Toneladas")
plt.show()

# TODO: Realizar gráfico de torta y X-Y

```

#### Guía de Referencia Matplotlib

##### Gráfico de Torta:

```python
import matplotlib.pyplot as plt

# 1. Definimos si queremos "despegar" alguna porción (0 = pegada, 0.1 = separada)
desfase = (0.1, 0, 0, 0)
plt.figure(figsize=(6, 6))

# 2. Generamos el gráfico de torta
plt.pie(
    df["Total_Ingresos"],                                 # Los valores numéricos
    labels=df["Variedad"],                                # Las etiquetas
    autopct='%1.1f%%',                                    # Formato porcentaje
    explode=desfase,                                      # Despega la porción
    startangle=140,                                       # Ángulo inicial
    colors=['#0077C1', '#0070C0', '#48dbfb', '#10ac84']   # Colores
)
plt.title("Proporción de Ingresos Totales por Variedad", fontsize=14)
plt.show()

```

##### Gráfico X-Y (Scatter):

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(7, 5))

# 1. Creamos el gráfico de dispersión (X = Toneladas, Y = Precio_USD)
plt.scatter(
    df["Toneladas"],
    df["Precio_USD"],
    color='#C00000',
    s=120,
    alpha=0.8
)

# 2. Agregamos etiquetas a cada punto
for i in range(len(df)):
    plt.annotate(
        df["Variedad"][i],
        (df["Toneladas"][i] + 0.5, df["Precio_USD"][i] + 10)
    )

# 3. Títulos y ejes
plt.title("Relación entre Producción (Toneladas) y Precio (USD)", fontsize=14)
plt.xlabel("Toneladas Cosechadas")
plt.ylabel("Precio por Tonelada (USD)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

```

##### Resumen de Funciones:

| Tipo de Gráfico | Función | ¿Cuándo usarlo? |
| --- | --- | --- |
| **Barras** | `plt.bar(x, y)` | Para comparar cantidades absolutas entre categorías. |
| **Torta** | `plt.pie(valores, labels=...)` | Para ver la participación porcentual sobre un total ($100\%$). |
| **Scatter (X-Y)** | `plt.scatter(x, y)` | Para ver si dos variables numéricas están correlacionadas. |

---

## Observaciones

- **Carpeta de TP duplicada:** `Exercises-G1/TP - semester-two-group-one/` es una
  **versión anterior** del Trabajo Práctico (legado). La versión vigente es la de
  la raíz, `TP - semester-two-group-one/`.
- **`autos.json` en la raíz:** es un archivo de datos generado por el programa
  (suelto, fuera del TP). Los datos que usa la aplicación son los de la carpeta del
  TP (`TP - semester-two-group-one/`), que se generan con `python informe.py` y no se
  versionan.
- **Archivos `__pycache__`:** son archivos compilados que genera Python
  automáticamente; no forman parte del código fuente.
- **Estado de los ejercicios:** algunos archivos pueden estar **incompletos o en
  revisión** (por ejemplo, `PROG_21.py`). Se recomienda revisarlos y actualizarlos.
- **Convención de nombres:** los enunciados se identifican como `PROG_NN`; algunos
  ejercicios avanzados tienen variantes `_v2` (por ejemplo, `PROG_31_v2`) que piden
  resolver la consigna con `filter()`, `map()`, `sorted()` y `lambda`.

---

## Licencia

Este proyecto está bajo la **Licencia MIT**. Consultá el archivo
[LICENSE](LICENSE) para más detalles.