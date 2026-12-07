# interfaz.py
# Todas las pantallas del juego con Tkinter (menú, reglas, ranking, registro,
# tablero y ventana de fin). Usa la clase Juego de logica.py para las jugadas.
# Aquí NO hay clases: solo funciones y variables globales.

import tkinter as tk
from tkinter import messagebox

# Conexión con logica.py: estos nombres deben existir allá
from logica import Juego, FILAS, COLUMNAS, limpiar_nombre, leer_historial, ordenar_ranking

# ------------------------------------------------------------
# CONSTANTES (tamaños y colores sacados de las imágenes)
# ------------------------------------------------------------
ANCHO_MAXIMO = 800  # ancho máximo de la zona del juego (aunque la ventana sea más grande)

COLOR_FONDO = "#1a2555"
COLOR_AZUL = "#2563eb"
COLOR_TARJETA = "#1e3a8a"
COLOR_TEXTO = "white"
COLOR_SUBTEXTO = "#bfdbfe"
COLOR_GRIS = "#334155"
COLOR_VACIO = "white"
COLOR_J1 = "#ef4444"      # jugador 1 = rojo
COLOR_J2 = "#facc15"      # jugador 2 = amarillo

# ------------------------------------------------------------
# VARIABLES GLOBALES
# ------------------------------------------------------------
ventana = None            # ventana principal (la crea juego.py)
contenedor = None         # frame donde se dibuja cada pantalla
juego = None              # objeto Juego de logica.py (guarda matriz, pila y cola)
nombre1 = ""              # nombre limpio del jugador 1
nombre2 = ""              # nombre limpio del jugador 2

entrada1 = None           # cajas de texto del registro
entrada2 = None
canvas = None             # zona donde se dibuja el tablero
tam_actual = 0            # tamaño de cada casilla en pixeles (se calcula según la ventana)
x_inicio = 0              # dónde empieza el tablero dentro del canvas (izquierda)
y_inicio = 0              # dónde empieza el tablero dentro del canvas (arriba)
label_turno = None        # texto "Turno: ..."
label_ficha = None        # circulito de color del turno
ventana_fin = None        # ventanita de fin de partida


# ------------------------------------------------------------
# FUNCIÓN QUE LLAMA juego.py PARA ARRANCAR TODO
# ------------------------------------------------------------
def iniciar(ventana_principal):
    global ventana, contenedor

    ventana = ventana_principal
    ventana.title("Conecta 4")
    ventana.geometry("540x740")
    ventana.minsize(500, 700)             # tamaño mínimo para que todo se vea
    ventana.configure(bg=COLOR_FONDO)
    ventana.resizable(True, True)         # permite agrandar y maximizar la ventana

    # contenedor: zona donde se dibuja cada pantalla. Se queda centrada en la ventana
    # y ocupa todo el alto. El ancho se ajusta en la función ajustar_ancho().
    contenedor = tk.Frame(ventana, bg=COLOR_FONDO, width=480)
    contenedor.pack(fill="y", expand=True, pady=20)
    contenedor.pack_propagate(False)      # el contenedor NO se encoge al tamaño de lo que tiene dentro

    # Cada vez que cambie el tamaño de la ventana, se ejecuta ajustar_ancho
    ventana.bind("<Configure>", ajustar_ancho)

    mostrar_menu()


def ajustar_ancho(evento):
    # Se ejecuta cuando la ventana cambia de tamaño (por ejemplo al maximizarla).
    # Este evento también llega desde los botones y etiquetas, por eso se revisa
    # que haya sido la ventana principal.
    if evento.widget != ventana:
        return

    ancho = evento.width - 60             # dejamos un espacio a cada lado
    if ancho > ANCHO_MAXIMO:
        ancho = ANCHO_MAXIMO
    contenedor.config(width=ancho)


# ------------------------------------------------------------
# FUNCIONES AUXILIARES
# ------------------------------------------------------------
def limpiar_pantalla():
    # Borra todo lo del contenedor para dibujar otra pantalla
    for widget in contenedor.winfo_children():
        widget.destroy()


def crear_boton(padre, texto, comando, color=COLOR_AZUL):
    # Crea un botón con el estilo de las imágenes
    boton = tk.Button(padre, text=texto, command=comando,
                      font=("Arial", 16, "bold"),
                      bg=color, fg=COLOR_TEXTO,
                      activebackground="#1d4ed8", activeforeground="white",
                      relief="flat", bd=0, cursor="hand2", pady=12)
    return boton


def salir():
    # Cierra la aplicación por completo
    ventana.destroy()


# ------------------------------------------------------------
# PANTALLA 1: MENÚ PRINCIPAL (4 botones)
# ------------------------------------------------------------
def mostrar_menu():
    limpiar_pantalla()

    # centro: caja que se queda en el medio de la pantalla aunque la ventana sea grande
    centro = tk.Frame(contenedor, bg=COLOR_FONDO)
    centro.pack(expand=True, fill="x")

    tk.Label(centro, text="CONECTA 4", font=("Arial", 40, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack(pady=(0, 10))
    tk.Label(centro, text="¡Conecta cuatro fichas para ganar!",
             font=("Arial", 14), bg=COLOR_FONDO, fg=COLOR_SUBTEXTO).pack(pady=(0, 40))

    crear_boton(centro, "JUGAR", mostrar_registro).pack(fill="x", pady=8)
    crear_boton(centro, "RANKING", mostrar_ranking).pack(fill="x", pady=8)
    crear_boton(centro, "REGLAS", mostrar_reglas).pack(fill="x", pady=8)
    crear_boton(centro, "SALIR", salir).pack(fill="x", pady=8)


# ------------------------------------------------------------
# PANTALLA 2: REGLAS
# ------------------------------------------------------------
def mostrar_reglas():
    limpiar_pantalla()

    tk.Label(contenedor, text="REGLAS DEL JUEGO", font=("Arial", 26, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack(pady=(10, 0))
    tk.Label(contenedor, text="APRENDE A JUGAR CONECTA 4", font=("Arial", 12),
             bg=COLOR_FONDO, fg=COLOR_SUBTEXTO).pack(pady=(0, 15))

    # Cada regla: (título, explicación)
    reglas = [
        ("1. Jugadores", "Participan dos jugadores, cada uno con un color diferente."),
        ("2. Objetivo", "Conseguir conectar cuatro fichas del mismo color."),
        ("3. Turnos", "Cada jugador coloca una ficha por turno, seleccionando una columna."),
        ("4. Ganador", "Gana quien conecte cuatro fichas horizontal, vertical o diagonalmente."),
        ("5. Empate", "Si se llena el tablero y nadie consigue conectar cuatro fichas, la partida termina en empate."),
    ]

    for regla in reglas:
        tk.Label(contenedor, text=regla[0], font=("Arial", 16, "bold"),
                 bg=COLOR_FONDO, fg=COLOR_TEXTO, anchor="w").pack(fill="x", pady=(10, 0))
        tk.Label(contenedor, text=regla[1], font=("Arial", 13),
                 bg=COLOR_FONDO, fg=COLOR_TEXTO, anchor="w",
                 justify="left", wraplength=470).pack(fill="x")

    crear_boton(contenedor, "VOLVER AL MENÚ", mostrar_menu).pack(side="bottom", fill="x", pady=10)


# ------------------------------------------------------------
# PANTALLA 3: RANKING TOP 10 (se calcula leyendo historial.csv)
# ------------------------------------------------------------

def crear_tarjeta(padre, numero, texto, lado):
    # Tarjeta pequeña de arriba: un número grande y una descripción
    tarjeta = tk.Frame(padre, bg=COLOR_TARJETA)
    tarjeta.pack(side=lado, expand=True, fill="x", padx=5)
    tk.Label(tarjeta, text=str(numero), font=("Arial", 22, "bold"),
             bg=COLOR_TARJETA, fg=COLOR_TEXTO).pack(pady=(8, 0))
    tk.Label(tarjeta, text=texto, font=("Arial", 11),
             bg=COLOR_TARJETA, fg=COLOR_SUBTEXTO).pack(pady=(0, 8))


def crear_fila_ranking(textos, colores, fuente, relleno):
    # Dibuja una fila de la tabla con 4 columnas: JUGADOR, GANADAS, EMPATES, PERDIDAS
    fila = tk.Frame(contenedor, bg=COLOR_TARJETA)
    fila.pack(fill="x", pady=2)

    # La primera columna (el nombre) es más ancha que las demás.
    # uniform="ranking" hace que cada columna tenga SIEMPRE el mismo ancho en todas
    # las filas (sin importar el texto), así los números quedan bien alineados.
    fila.columnconfigure(0, weight=5, uniform="ranking")
    for i in range(1, 4):
        fila.columnconfigure(i, weight=2, uniform="ranking")

    for i in range(4):
        if i == 0:
            alineacion = "w"          # el nombre va a la izquierda
        else:
            alineacion = "center"     # los números van centrados
        tk.Label(fila, text=textos[i], font=fuente, bg=COLOR_TARJETA,
                 fg=colores[i], anchor=alineacion, pady=relleno).grid(row=0, column=i, sticky="ew", padx=4)


def mostrar_ranking():
    limpiar_pantalla()

    # El botón de volver se coloca primero abajo para que siempre se vea
    crear_boton(contenedor, "VOLVER AL MENÚ", mostrar_menu).pack(side="bottom", fill="x", pady=8)

    tk.Label(contenedor, text="RANKING GENERAL", font=("Arial", 26, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack(pady=(0, 0))
    tk.Label(contenedor, text="TOP 10 DE JUGADORES", font=("Arial", 12),
             bg=COLOR_FONDO, fg=COLOR_SUBTEXTO).pack(pady=(0, 10))

    # leer_historial() viene de logica.py y devuelve (lista, total de partidas).
    # La lista tiene a TODOS los jugadores: aquí no se borra a nadie.
    resultado = leer_historial()
    lista = resultado[0]
    total_partidas = resultado[1]

    # Ordenamos a TODOS los jugadores de mayor a menor (más ganadas primero).
    # ordenar_ranking() está en logica.py (método burbuja).
    ordenados = ordenar_ranking(lista)

    # Solo mostramos hasta 10 jugadores. Esto es solo para dibujar:
    # el archivo historial.csv no se modifica y nadie se borra.
    cantidad = len(ordenados)
    if cantidad > 10:
        cantidad = 10

    # Tarjetas de arriba (cuentan a todos los jugadores, no solo al top 10)
    tarjetas = tk.Frame(contenedor, bg=COLOR_FONDO)
    tarjetas.pack(fill="x", pady=(0, 10))
    crear_tarjeta(tarjetas, len(lista), "Jugadores registrados", "left")
    crear_tarjeta(tarjetas, total_partidas, "Partidas registradas", "right")

    tk.Label(contenedor, text="Clasificación", font=("Arial", 15, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO, anchor="w").pack(fill="x", pady=(0, 3))

    # Encabezado de la tabla (con los nombres completos para que se entienda)
    crear_fila_ranking(["JUGADOR", "GANADAS", "EMPATES", "PERDIDAS"],
                       [COLOR_SUBTEXTO, "#86efac", COLOR_J2, "#fca5a5"],
                       ("Arial", 10, "bold"), 6)

    if cantidad == 0:
        tk.Label(contenedor, text="Aún no hay partidas registradas.",
                 font=("Arial", 13), bg=COLOR_FONDO, fg=COLOR_SUBTEXTO).pack(pady=25)
    else:
        # Una fila por cada jugador del top 10 (máximo 10 filas)
        for posicion in range(cantidad):
            datos = ordenados[posicion]
            textos = [str(posicion + 1) + ". " + datos[0],
                      str(datos[1]), str(datos[2]), str(datos[3])]
            colores = [COLOR_TEXTO, "#86efac", COLOR_J2, "#fca5a5"]
            crear_fila_ranking(textos, colores, ("Arial", 13, "bold"), 4)

    # Si hay más de 10 jugadores, avisamos que solo se muestran los mejores
    if len(lista) > 10:
        tk.Label(contenedor, text="Mostrando 10 de " + str(len(lista)) + " jugadores",
                 font=("Arial", 11), bg=COLOR_FONDO, fg=COLOR_SUBTEXTO).pack(pady=(6, 0))


# ------------------------------------------------------------
# PANTALLA 4: REGISTRO DE JUGADORES
# ------------------------------------------------------------
def mostrar_registro():
    global entrada1, entrada2
    limpiar_pantalla()

    # centro: caja que se queda en el medio de la pantalla
    centro = tk.Frame(contenedor, bg=COLOR_FONDO)
    centro.pack(expand=True, fill="x")

    tk.Label(centro, text="NUEVA PARTIDA", font=("Arial", 28, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack(pady=(0, 30))

    tk.Label(centro, text="Jugador 1  ●", font=("Arial", 16, "bold"),
             bg=COLOR_FONDO, fg=COLOR_J1, anchor="w").pack(fill="x")
    entrada1 = tk.Entry(centro, font=("Arial", 16), relief="flat")
    entrada1.pack(fill="x", ipady=8, pady=(5, 20))

    tk.Label(centro, text="Jugador 2  ●", font=("Arial", 16, "bold"),
             bg=COLOR_FONDO, fg=COLOR_J2, anchor="w").pack(fill="x")
    entrada2 = tk.Entry(centro, font=("Arial", 16), relief="flat")
    entrada2.pack(fill="x", ipady=8, pady=(5, 25))

    crear_boton(centro, "COMENZAR", validar_nombres).pack(fill="x", pady=5)
    crear_boton(centro, "VOLVER AL MENÚ", mostrar_menu, COLOR_GRIS).pack(fill="x", pady=5)

    entrada1.focus_set()
    entrada2.bind("<Return>", validar_nombres)    # Enter también inicia


def validar_nombres(evento=None):
    # Revisa los nombres y, si están bien, crea el Juego (de logica.py)
    global juego, nombre1, nombre2

    texto1 = entrada1.get().strip()
    texto2 = entrada2.get().strip()

    if texto1 == "" or texto2 == "":
        messagebox.showwarning("Faltan datos", "Los dos jugadores deben ingresar su nombre.")
        return
    if len(texto1) > 15 or len(texto2) > 15:
        messagebox.showwarning("Nombre muy largo", "Cada nombre puede tener máximo 15 caracteres.")
        return

    # limpiar_nombre (de logica.py) quita comas y pone la primera letra en mayúscula
    n1 = limpiar_nombre(texto1, "Jugador 1")
    n2 = limpiar_nombre(texto2, "Jugador 2")

    if n1.lower() == n2.lower():
        messagebox.showwarning("Nombres iguales", "Los jugadores deben tener nombres distintos.")
        return

    nombre1 = n1
    nombre2 = n2
    juego = Juego(nombre1, nombre2)       # partida nueva con matriz, pila y cola
    mostrar_tablero()


# ------------------------------------------------------------
# PANTALLA 5: TABLERO DE JUEGO
# ------------------------------------------------------------
def mostrar_tablero():
    global canvas, label_turno, label_ficha
    limpiar_pantalla()

    tk.Label(contenedor, text="CONECTA 4", font=("Arial", 28, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack(pady=(0, 5))

    # Línea del turno: texto + circulito de color
    marco_turno = tk.Frame(contenedor, bg=COLOR_FONDO)
    marco_turno.pack(pady=(0, 10))
    label_turno = tk.Label(marco_turno, text="", font=("Arial", 18),
                           bg=COLOR_FONDO, fg=COLOR_TEXTO)
    label_turno.pack(side="left")
    label_ficha = tk.Label(marco_turno, text="●", font=("Arial", 22),
                           bg=COLOR_FONDO, fg=COLOR_J1)
    label_ficha.pack(side="left", padx=5)

    # Zona de dibujo del tablero. Se estira para ocupar todo el espacio libre
    # (expand=True) y cada vez que cambia de tamaño se vuelve a dibujar el tablero.
    canvas = tk.Canvas(contenedor, width=350, height=300,
                       bg=COLOR_FONDO, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    canvas.bind("<Button-1>", clic_tablero)
    canvas.bind("<Configure>", redibujar)

    # Nombres de los dos jugadores debajo del tablero
    marco_nombres = tk.Frame(contenedor, bg=COLOR_FONDO)
    marco_nombres.pack(fill="x", pady=12)
    tk.Label(marco_nombres, text="● " + juego.nombre1, font=("Arial", 14, "bold"),
             bg=COLOR_FONDO, fg=COLOR_J1).pack(side="left")
    tk.Label(marco_nombres, text=juego.nombre2 + " ●", font=("Arial", 14, "bold"),
             bg=COLOR_FONDO, fg=COLOR_J2).pack(side="right")

    # Botones de abajo
    marco_botones = tk.Frame(contenedor, bg=COLOR_FONDO)
    marco_botones.pack(fill="x")
    tk.Button(marco_botones, text="Menú", command=volver_al_menu,
              font=("Arial", 12, "bold"), bg="#1d3b2a", fg="#4ade80",
              relief="flat", cursor="hand2", padx=15, pady=6).pack(side="right")

    tk.Button(contenedor, text="Reiniciar partida", command=reiniciar_partida,
              font=("Arial", 13, "bold"), bg="#3b1d3a", fg="#f87171",
              relief="flat", cursor="hand2", padx=15, pady=6).pack(pady=15)

    actualizar_turno()
    dibujar_tablero()


def actualizar_turno():
    # Muestra de quién es el turno leyendo la cola de logica.py
    if juego.terminada:
        label_turno.config(text="Partida terminada")
        label_ficha.config(text="")
        return

    label_ficha.config(text="●")
    turno = juego.turno_actual()
    if turno == 1:
        label_turno.config(text="Turno: " + juego.nombre1)
        label_ficha.config(fg=COLOR_J1)
    else:
        label_turno.config(text="Turno: " + juego.nombre2)
        label_ficha.config(fg=COLOR_J2)


def redibujar(evento):
    # Se ejecuta cuando el canvas cambia de tamaño: volvemos a dibujar el tablero
    dibujar_tablero()


def dibujar_tablero():
    # Dibuja el tablero adaptado al tamaño actual del canvas
    global tam_actual, x_inicio, y_inicio

    ancho = canvas.winfo_width()
    alto = canvas.winfo_height()

    # El tamaño de cada casilla es el más grande que quepa en el ancho y en el alto
    tam_por_ancho = ancho // COLUMNAS
    tam_por_alto = alto // FILAS
    if tam_por_ancho < tam_por_alto:
        tam_actual = tam_por_ancho
    else:
        tam_actual = tam_por_alto

    # Si el canvas todavía no tiene su tamaño real, no dibujamos nada
    if tam_actual < 10:
        return

    # Posición para que el tablero quede centrado dentro del canvas
    x_inicio = (ancho - COLUMNAS * tam_actual) // 2
    y_inicio = (alto - FILAS * tam_actual) // 2

    canvas.delete("all")

    # Fondo azul del tablero
    canvas.create_rectangle(x_inicio, y_inicio,
                            x_inicio + COLUMNAS * tam_actual,
                            y_inicio + FILAS * tam_actual,
                            fill=COLOR_AZUL, outline=COLOR_AZUL)

    # Espacio entre la ficha y el borde de su casilla
    espacio = tam_actual // 10

    for i in range(FILAS):
        for j in range(COLUMNAS):
            valor = juego.T[i][j]
            if valor == 1:
                color = COLOR_J1
            elif valor == 2:
                color = COLOR_J2
            else:
                color = COLOR_VACIO

            x1 = x_inicio + j * tam_actual + espacio
            y1 = y_inicio + i * tam_actual + espacio
            x2 = x_inicio + (j + 1) * tam_actual - espacio
            y2 = y_inicio + (i + 1) * tam_actual - espacio
            canvas.create_oval(x1, y1, x2, y2, fill=color, outline=color)


def clic_tablero(evento):
    # La columna se calcula con la posición x del clic (restando donde empieza el tablero)
    if juego.terminada:
        return
    if tam_actual < 10:
        return

    columna = (evento.x - x_inicio) // tam_actual
    if columna < 0 or columna >= COLUMNAS:
        return

    fila = juego.colocar_ficha(columna)      # logica.py coloca la ficha y revisa victoria
    if fila == -1:
        messagebox.showinfo("Aviso", "Esa columna está llena.")
        return

    dibujar_tablero()
    actualizar_turno()
    if juego.terminada:
        terminar_partida()


def reiniciar_partida():
    respuesta = messagebox.askyesno("Reiniciar", "¿Seguro que quieres reiniciar la partida?")
    if respuesta:
        juego.nueva_partida()
        mostrar_tablero()


def volver_al_menu():
    respuesta = messagebox.askyesno("Volver al menú", "Se perderá la partida actual. ¿Continuar?")
    if respuesta:
        mostrar_menu()


# ------------------------------------------------------------
# FIN DE PARTIDA
# ------------------------------------------------------------
def terminar_partida():
    # Guarda en historial.csv y muestra la ventana final
    try:
        juego.guardar_resultado()
    except OSError:
        messagebox.showerror("Error", "No se pudo guardar en historial.csv")

    # Esperamos 0.6 segundos para que se alcance a ver la última ficha
    ventana.after(600, mostrar_fin)


def mostrar_fin():
    global ventana_fin

    ventana_fin = tk.Toplevel(ventana)
    ventana_fin.title("Fin de la partida")
    ventana_fin.configure(bg=COLOR_FONDO)
    ventana_fin.resizable(False, False)
    ventana_fin.transient(ventana)        # se queda encima de la ventana principal
    ventana_fin.grab_set()                # bloquea la ventana de atrás

    # Centramos la ventanita
    ancho = 420
    alto = 300
    x = ventana.winfo_x() + (ventana.winfo_width() - ancho) // 2
    y = ventana.winfo_y() + (ventana.winfo_height() - alto) // 2
    ventana_fin.geometry(str(ancho) + "x" + str(alto) + "+" + str(x) + "+" + str(y))

    # Si cierran con la X, lo tomamos como "volver al menú"
    ventana_fin.protocol("WM_DELETE_WINDOW", fin_volver_menu)

    if juego.resultado == "gana_1":
        titulo = "¡TENEMOS UN GANADOR!"
        subtitulo = juego.nombre1
        color = COLOR_J1
    elif juego.resultado == "gana_2":
        titulo = "¡TENEMOS UN GANADOR!"
        subtitulo = juego.nombre2
        color = COLOR_J2
    else:
        titulo = "¡EMPATE!"
        subtitulo = "El tablero se llenó. Nadie ganó."
        color = COLOR_SUBTEXTO

    tk.Label(ventana_fin, text="🏆", font=("Arial", 30),
             bg=COLOR_FONDO, fg=COLOR_J2).pack(pady=(15, 0))
    tk.Label(ventana_fin, text=titulo, font=("Arial", 20, "bold"),
             bg=COLOR_FONDO, fg=COLOR_TEXTO).pack()
    tk.Label(ventana_fin, text=subtitulo, font=("Arial", 18, "bold"),
             bg=COLOR_FONDO, fg=color).pack(pady=8)

    crear_boton(ventana_fin, "SEGUIR JUGANDO", fin_seguir_jugando).pack(fill="x", padx=25, pady=4)
    crear_boton(ventana_fin, "VOLVER AL MENÚ", fin_volver_menu, COLOR_GRIS).pack(fill="x", padx=25, pady=4)


def fin_seguir_jugando():
    # Misma pareja de jugadores, tablero nuevo
    ventana_fin.destroy()
    juego.nueva_partida()
    mostrar_tablero()


def fin_volver_menu():
    ventana_fin.destroy()
    mostrar_menu()