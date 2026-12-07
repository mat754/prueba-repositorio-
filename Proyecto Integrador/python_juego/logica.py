import os
from datetime import datetime

FILAS = 6
COLUMNAS = 7


RUTA_HISTORIAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "historial.csv")

D = [(0, 1), (1, 0), (1, 1), (-1, 1)]


class NodoPila:
    def __init__(self, fila, columna):
        self.fila = fila
        self.columna = columna
        self.abajo = None         


class Pila:
    def __init__(self):
        self.tope = None           
        self.tamano = 0           
    def esta_vacia(self):
        return self.tope is None

    def push(self, fila, columna):
        nuevo = NodoPila(fila, columna)
        nuevo.abajo = self.tope    
        self.tope = nuevo          
        self.tamano = self.tamano + 1

    def pop(self):
        if self.esta_vacia():
            return None
        nodo = self.tope
        self.tope = nodo.abajo    
        self.tamano = self.tamano - 1
        return (nodo.fila, nodo.columna)

    def top(self):
        if self.esta_vacia():
            return None
        return (self.tope.fila, self.tope.columna)


class NodoCola:
    def __init__(self, jugador):
        self.jugador = jugador     
        self.siguiente = None


class Cola:
    def __init__(self):
        self.frente = None
        self.final = None

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, jugador):
        nuevo = NodoCola(jugador)
        if self.esta_vacia():
            self.frente = nuevo
        else:
            self.final.siguiente = nuevo
        self.final = nuevo

    def desencolar(self):
        if self.esta_vacia():
            return None
        nodo = self.frente
        self.frente = nodo.siguiente
        if self.frente is None:
            self.final = None
        return nodo.jugador

    def ver_frente(self):
        if self.esta_vacia():
            return None
        return self.frente.jugador



class Juego:
    def __init__(self, nombre1, nombre2):
        self.nombre1 = nombre1
        self.nombre2 = nombre2
        self.nueva_partida()

    def nueva_partida(self):
        self.T = []
        for i in range(FILAS):
            fila = []
            for j in range(COLUMNAS):
                fila.append(0)
            self.T.append(fila)

        self.pila = Pila()
        self.turnos = Cola()
        self.turnos.encolar(1)
        self.turnos.encolar(2)
        self.terminada = False
        self.resultado = ""        

    def turno_actual(self):
        return self.turnos.ver_frente()

    def cambiar_turno(self):
        jugador = self.turnos.desencolar()
        self.turnos.encolar(jugador)

    def colocar_ficha(self, columna):
        if self.terminada:
            return -1
        if columna < 0 or columna >= COLUMNAS:
            return -1
        if self.T[0][columna] != 0:   
            return -1

        fila = FILAS - 1
        while self.T[fila][columna] != 0:
            fila = fila - 1

        jugador = self.turno_actual()
        self.T[fila][columna] = jugador
        self.pila.push(fila, columna)

        if self.hay_victoria(fila, columna, jugador):
            self.terminada = True
            self.resultado = "gana_" + str(jugador)
        elif self.pila.tamano == FILAS * COLUMNAS:     
            self.terminada = True
            self.resultado = "empate"
        else:
            self.cambiar_turno()
        return fila

    def contar(self, fila, columna, d_fila, d_col, jugador):
        total = 0
        for k in range(1, 4):
            f = fila + k * d_fila
            c = columna + k * d_col
            if f < 0 or f >= FILAS or c < 0 or c >= COLUMNAS:
                break                   
            if self.T[f][c] != jugador:
                break                   
            total = total + 1
        return total

    def hay_victoria(self, fila, columna, jugador):
        for d in D:
            d_fila = d[0]
            d_col = d[1]
            positivo = self.contar(fila, columna, d_fila, d_col, jugador)
            negativo = self.contar(fila, columna, -d_fila, -d_col, jugador)
            total = 1 + positivo + negativo      
            if total >= 4:
                return True
        return False

    def guardar_resultado(self):
        ganador = "ninguno"
        if self.resultado == "gana_1":
            ganador = self.nombre1
        elif self.resultado == "gana_2":
            ganador = self.nombre2

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        linea = (fecha + "," + self.nombre1 + "," + self.nombre2 + "," +
                 self.resultado + "," + ganador + "," + str(self.pila.tamano))

        hace_falta_encabezado = (not os.path.exists(RUTA_HISTORIAL)
                                 or os.path.getsize(RUTA_HISTORIAL) == 0)

        archivo = open(RUTA_HISTORIAL, "a", encoding="utf-8")
        if hace_falta_encabezado:
            archivo.write("fecha_hora,jugador1,jugador2,resultado,ganador,total_jugadas\n")
        archivo.write(linea + "\n")
        archivo.close()


def limpiar_nombre(nombre, por_defecto):
   
    if nombre is None:
        return por_defecto
    nombre = nombre.replace(",", " ")
    palabras = nombre.split()          
    if len(palabras) == 0:
        return por_defecto
    resultado = ""
    for palabra in palabras:
        resultado = resultado + palabra.capitalize() + " "
    return resultado.strip()


# ============================================================
#  NUEVO: funciones del ranking (leen historial.csv)
#  Estas funciones las usa interfaz.py en la pantalla "Ranking"
# ============================================================

def es_nombre_valido(nombre):
    # Las partidas sin nombre ("Jugador 1" / "Jugador 2") no cuentan para el ranking
    if nombre == "Jugador 1" or nombre == "Jugador 2":
        return False
    return True


def buscar_jugador(lista, nombre):
    # Busca el nombre en la lista [nombre, ganadas, empatadas, perdidas].
    # Si no está, lo agrega con todo en 0.
    for jugador in lista:
        if jugador[0] == nombre:
            return jugador
    nuevo = [nombre, 0, 0, 0]
    lista.append(nuevo)
    return nuevo


def leer_historial():
    # Lee historial.csv y devuelve DOS cosas:
    #   1) la lista del ranking: [[nombre, g, e, p], ...]
    #   2) el total de partidas registradas
    # Posiciones de cada jugador: 0 = nombre, 1 = ganadas, 2 = empatadas, 3 = perdidas
    lista = []
    total_partidas = 0

    if not os.path.exists(RUTA_HISTORIAL):
        return lista, total_partidas

    try:
        archivo = open(RUTA_HISTORIAL, "r", encoding="utf-8")
    except OSError:
        return lista, total_partidas

    for linea in archivo:
        linea = linea.strip()
        if linea == "" or linea.startswith("fecha_hora"):
            continue                      # saltamos líneas vacías y el encabezado

        partes = linea.split(",")
        if len(partes) < 5:
            continue                      # línea dañada: la ignoramos

        nombre1 = partes[1]
        nombre2 = partes[2]
        resultado = partes[3]
        total_partidas = total_partidas + 1

        datos1 = None
        datos2 = None
        if es_nombre_valido(nombre1):
            datos1 = buscar_jugador(lista, nombre1)
        if es_nombre_valido(nombre2):
            datos2 = buscar_jugador(lista, nombre2)

        if resultado == "gana_1":
            if datos1 is not None:
                datos1[1] = datos1[1] + 1
            if datos2 is not None:
                datos2[3] = datos2[3] + 1
        elif resultado == "gana_2":
            if datos2 is not None:
                datos2[1] = datos2[1] + 1
            if datos1 is not None:
                datos1[3] = datos1[3] + 1
        elif resultado == "empate":
            if datos1 is not None:
                datos1[2] = datos1[2] + 1
            if datos2 is not None:
                datos2[2] = datos2[2] + 1

    archivo.close()
    return lista, total_partidas


def ordenar_ranking(lista):
    # Ordenamiento burbuja: primero más ganadas; si empatan, menos perdidas
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            a = lista[j]
            b = lista[j + 1]
            if a[1] < b[1] or (a[1] == b[1] and a[3] > b[3]):
                lista[j] = b
                lista[j + 1] = a
    return lista