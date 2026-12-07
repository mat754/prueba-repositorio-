# Conecta 4 — Proyecto Integrador

**Carrera:** Ingeniería en Inteligencia Artificial · Primer semestre
**Asignaturas del proyecto integrador:** Lógica de Programación · Fundamentos de Algoritmos y Estructuras de Datos · Álgebra Lineal Aplicada · Ingeniería y Pensamiento Humano · Comunicación Efectiva
**Equipo:** Equipo nro. 8
**Integrantes:** Martin Recalde · Matias Campaña · Mateo Taez
**Profesor/a:** [completar aquí]

El proyecto combina dos módulos que se comunican mediante un archivo CSV:

| Módulo | Lenguaje | Qué hace |
|---|---|---|
| `python_juego/` | Python (Tkinter) | Lógica del juego, interfaz gráfica y registro de cada partida en `historial.csv` |
| `cpp_datos/` | C++ | Lee `historial.csv`, arma una lista enlazada con los jugadores y genera el ranking ordenado con burbuja |

```
Python (juego)  ──escribe──▶  historial.csv  ◀──lee──  C++ (ranking)
```

---

## Estructura del proyecto

```
ProyectoJuego/
├── python_juego/
│   ├── juego.py             # archivo principal: inicia el programa
│   ├── interfaz.py          # ventanas de Tkinter: menú, nombres, tablero, reglas, ranking y ventana final
│   ├── logica.py            # lógica: matriz 6x7, jugadas, quién ganó, pila, cola y guardado en historial.csv
│   └── historial.csv        # registro de partidas (lo comparten Python y C++)
├── cpp_datos/
│   ├── main.cpp             # programa principal de C++
│   ├── ranking.cpp          # lectura del historial, lista enlazada y ordenamiento burbuja
│   └── nodo.h               # struct de los nodos y declaración de funciones
├── LICENSE
└── README.md
```

---

## Cómo ejecutarlo

### Requisitos

- **Python 3.8 o superior.** Solo usamos `tkinter`, que ya viene con la instalación normal de Python. No hay que instalar nada con `pip`.
- **Un compilador de C++**, por ejemplo `g++` (MinGW en Windows).

### 1. El juego (Python)

```
cd python_juego
python juego.py
```

Se abre el menú. Se elige **Jugar**, cada jugador escribe su nombre y empieza la partida. Al terminar, se agrega una fila nueva a `historial.csv`.

### 2. El ranking (C++)

Primero hay que haber jugado al menos una partida para que `historial.csv` tenga datos. Luego, desde la carpeta `cpp_datos/`:

```
cd cpp_datos
g++ main.cpp ranking.cpp -o ranking
./ranking
```

En Windows el último comando es `ranking.exe`. El programa busca el historial con una **ruta relativa** hacia `python_juego/historial.csv`, por eso hay que ejecutarlo desde la carpeta `cpp_datos/` y no mover los archivos de lugar.

---

## Cómo se comunican los dos módulos

Python y C++ comparten el archivo `historial.csv`, con seis columnas:

```
fecha_hora,jugador1,jugador2,resultado,ganador,total_jugadas
```

- `resultado` solo puede ser `gana_1`, `gana_2` o `empate`.
- `ganador` es el nombre del jugador que ganó, o `ninguno` si fue empate.
- Python escribe en el archivo en modo *append* (agrega al final). C++ **solo lee**, nunca modifica el archivo.
- Antes de guardar, Python limpia los nombres: quita espacios sobrantes y pone la primera letra de cada palabra en mayúscula.
- Si un jugador no escribe su nombre, se guarda como `Jugador 1` o `Jugador 2`. Esas partidas quedan en el historial, pero **no cuentan para el ranking**.

### Ranking

- **En C++:** se ordena a los jugadores con el método de burbuja: primero el que tiene más victorias, luego el que tiene menos derrotas y, si siguen iguales, el que tiene más partidas.
- **En la interfaz (Python):** la pantalla de Ranking muestra el **top 10**, de mayor a menor según las partidas **ganadas**, con las columnas **GANADAS, EMPATES y PERDIDAS**. Se actualiza cada vez que se vuelve a abrir. Los jugadores que quedan fuera del top 10 no se borran del historial, solo no aparecen en esa pantalla.

### Privacidad

El historial solo guarda la fecha, los nombres o apodos que escriben los jugadores, el resultado y el número de jugadas. No se guardan correos, contraseñas ni datos personales.

---

## Estructuras de datos y algoritmos

| Elemento | Dónde | Detalle |
|---|---|---|
| Matriz 6x7 | `logica.py` | Lista de listas: `tablero[fila][columna]`. Cada casilla vale 0 (vacía), 1 (jugador 1) o 2 (jugador 2) |
| Validación de jugada | `logica.py` | Revisa que la columna exista y que no esté llena antes de poner la ficha |
| Verificación de victoria | `logica.py` | Revisa las 4 direcciones del conjunto D = {(0,1), (1,0), (1,1), (-1,1)}: horizontal, vertical y las dos diagonales. Cada dirección se revisa por separado |
| Pila (LIFO) | `logica.py` | Nodos enlazados que guardan (fila, columna) de cada jugada. La última queda en el tope y sirve para deshacer |
| Cola (FIFO) | `logica.py` | Nodos enlazados que manejan el orden de los turnos |
| Lista enlazada | `nodo.h` y `ranking.cpp` | Un nodo por cada jugador leído desde `historial.csv` |
| Lectura segura del CSV | `ranking.cpp` | Usa `std::stringstream` y `std::getline` separando por coma |
| Ordenamiento burbuja | `ranking.cpp` | Ordena el ranking por victorias, derrotas y partidas |
| Top 10 del ranking | `interfaz.py` | Usa `sorted` y `[:10]` |

---

## Pruebas realizadas (Fase 5)

| Prueba | Qué se verificó |
|---|---|
| Lógica del juego | Que las fichas caigan en la fila correcta y que los turnos se alternen |
| Entradas inválidas | Columna llena, nombres vacíos o con espacios de más |
| Generación del historial | Que cada partida agregue una línea correcta en `historial.csv` |
| Ranking | Que el orden sea el correcto y que `Jugador 1` / `Jugador 2` no aparezcan |
| Pila y cola | Que deshacer quite la última jugada y que los turnos salgan en orden |
| Modelo matemático | Que las victorias horizontales, verticales y diagonales se detecten bien en la matriz |

---

## Declaración de Autoría

Los integrantes del equipo declaramos que este proyecto integrador fue desarrollado para las asignaturas Lógica de Programación y Fundamentos de Algoritmos y Estructuras de Datos, y que:

- La estructura del menú y del juego la hicimos nosotros.
- Usamos herramientas de inteligencia artificial como apoyo. Cuáles y para qué se detalla en la sección de Créditos. Revisamos y probamos lo que nos entregaron para poder explicarlo y defenderlo.
- [completar aquí: si copiamos o adaptamos código de otra fuente, poner el enlace; si no, escribir "No se copió código de terceros"].

| Integrante | Aportes principales |
|---|---|
| Matias Campaña | Interfaz gráfica (Tkinter) |
| Martin Recalde | Código del juego |
| Mateo Taez | Revisión del proyecto |

La parte de C++ (lectura del historial, lista enlazada y ranking con burbuja) la hicimos los tres por igual.

---

## Créditos y recursos de terceros

### Herramientas de inteligencia artificial

| Herramienta | Para qué se usó |
|---|---|
| Claude (Anthropic) | Apoyo para entender conceptos, revisar y corregir errores del código en Python y C++, y ayudar con la redacción de la documentación, incluido este README. [completar aquí: detallar partes específicas] |
| ChatGPT (OpenAI) | Ayuda con el diseño de colores de la interfaz (fondo azul oscuro, botones azules, fichas roja y amarilla) |

### Librerías

- **Python, biblioteca estándar:** `tkinter` para la interfaz gráfica [completar aquí: confirmar las demás que usamos, por ejemplo `datetime` o `csv`].
- **C++, biblioteca estándar (STL):** `fstream` y `sstream` para leer el historial [completar aquí: confirmar].
- No usamos librerías externas que haya que instalar.

### Recursos visuales

La estructura del menú y del juego (pantallas, botones, tablero y funcionamiento) la hicimos nosotros. Solo el diseño de colores contó con ayuda de ChatGPT, como se indica arriba. [completar aquí: si usamos imágenes, íconos o fuentes de otro lugar, poner su origen].

---

## Licencia

Este proyecto se distribuye bajo la **Licencia MIT** (código abierto). Cualquier persona puede usar, copiar y modificar el código, siempre que se mantenga el aviso de autoría. El texto completo está en el archivo [`LICENSE`](./LICENSE).

