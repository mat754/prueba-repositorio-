# juego.py
# Programa principal de Conecta 4. Se ejecuta con:  python juego.py

import tkinter as tk

import interfaz          # aquí están todas las pantallas (menú, registro, tablero...)

ventana = tk.Tk()
interfaz.iniciar(ventana)    # dibuja el menú principal
ventana.mainloop()