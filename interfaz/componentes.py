import tkinter as tk
from interfaz.estilos import COLORES, FUENTES

# Crea un contenedor con título para organizar secciones
def crear_panel(parent, titulo):
    panel = tk.Frame(parent, bg=COLORES["bg_secundario"], padx=10, pady=10)
    
    tk.Label(
        panel, text=titulo, font=FUENTES["subtitulo"], 
        fg=COLORES["acento_primario"], bg=COLORES["bg_secundario"]
    ).pack(anchor="w", pady=(0, 10))
    
    return panel

# Crea un botón personalizado con efectos de hover
def crear_boton(parent, texto, comando, color_bg=None, ancho=None):
    return tk.Button(
        parent, text=texto, command=comando, font=FUENTES["boton"], 
        fg="#FFFFFF", bg=color_bg or COLORES["acento_primario"], 
        activebackground=COLORES["acento_hover"], relief="flat", 
        cursor="hand2", width=ancho
    )

# Crea un campo de entrada de texto estilizado
def crear_entrada(parent, variable):
    return tk.Entry(
        parent, textvariable=variable, font=FUENTES["campo"], 
        bg=COLORES["bg_input"], fg=COLORES["texto_principal"], 
        insertbackground="#FFFFFF", relief="flat", highlightthickness=1, 
        highlightbackground=COLORES["borde"]
    )

# Crea una etiqueta de texto con fuente configurable
def crear_etiqueta(parent, texto, fuente_key="cuerpo", color_fg=None, color_bg=None):
    return tk.Label(
        parent, text=texto, font=FUENTES[fuente_key], 
        fg=color_fg or COLORES["texto_principal"], 
        bg=color_bg or COLORES["bg_secundario"]
    )

# Crea una tarjeta visual para mostrar métricas estadísticas
def crear_tarjeta_estadistica(parent, titulo, valor, color_valor):
    t = tk.Frame(parent, bg=COLORES["bg_terciario"], padx=16, pady=10)
    
    tk.Label(
        t, text=valor, font=FUENTES["estadistica_num"], 
        fg=color_valor or COLORES["acento_primario"], bg=COLORES["bg_terciario"]
    ).pack()
    
    tk.Label(
        t, text=titulo, font=FUENTES["estadistica_lbl"], 
        fg=COLORES["texto_secundario"], bg=COLORES["bg_terciario"]
    ).pack()
    
    return t
