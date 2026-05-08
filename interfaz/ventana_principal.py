import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import sys
import os
from typing import List, Dict, Any

from interfaz.estilos import COLORES, FUENTES, DIMENSIONES
from interfaz.componentes import (
    crear_panel, crear_boton, crear_entrada, 
    crear_etiqueta, crear_tarjeta_estadistica
)
from calculadora import sumar, restar, multiplicar, dividir
from interfaz.utilidades import (
    validar_campos_completos, formatear_resultado, crear_registro_operacion, 
    exportar_historial_txt, exportar_historial_csv, exportar_reporte_qa, calcular_estadisticas
)

# Orquestador principal de la interfaz gráfica y lógica MVC
class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.historial = []
        self.resultados_qa = []
        
        # Configuración básica de la ventana
        self.title("Calculadora Profesional — Sistema de Validación QA")
        self.geometry(f"{DIMENSIONES['ventana_ancho']}x{DIMENSIONES['ventana_alto']}")
        self.configure(bg=COLORES["bg_principal"])
        self.minsize(1100, 700)
        
        # Variables de control para entradas y estados
        self.var_num_a = tk.StringVar()
        self.var_num_b = tk.StringVar()
        self.var_resultado = tk.StringVar(value="—")
        self.var_estado = tk.StringVar(value="Esperando operación...")
        
        # Inicialización de la estructura visual
        self._crear_header()
        self._crear_contenido_principal()
        self._crear_footer()

    # Define la barra superior de la aplicación
    def _crear_header(self):
        h = tk.Frame(self, bg=COLORES["acento_primario"], height=56)
        h.pack(fill="x")
        h.pack_propagate(False)
        
        tk.Label(
            h, text="⚙  CALCULADORA PROFESIONAL  —  Dashboard de Ingeniería", 
            font=FUENTES["titulo_app"], fg="#FFFFFF", bg=COLORES["acento_primario"]
        ).pack(side="left", padx=20, pady=10)
        
        tk.Label(
            h, text="v2.0  |  Python + Pytest", font=FUENTES["footer"], 
            fg="#D0D0FF", bg=COLORES["acento_primario"]
        ).pack(side="right", padx=20)

    # Organiza el cuerpo de la aplicación en 3 columnas
    def _crear_contenido_principal(self):
        c = tk.Frame(self, bg=COLORES["bg_principal"])
        c.pack(fill="both", expand=True, padx=12, pady=8)
        
        izq = tk.Frame(c, bg=COLORES["bg_principal"])
        cen = tk.Frame(c, bg=COLORES["bg_principal"])
        der = tk.Frame(c, bg=COLORES["bg_principal"])
        
        izq.pack(side="left", fill="both", expand=False, padx=(0, 6))
        cen.pack(side="left", fill="both", expand=True, padx=6)
        der.pack(side="left", fill="both", expand=True, padx=(6, 0))
        
        self._crear_panel_calculadora(izq)
        self._crear_panel_estadisticas(izq)
        self._crear_panel_logs(izq)  # Nuevo panel de logs técnicos
        self._crear_panel_historial(cen)
        self._crear_panel_pruebas_qa(der)

    # Panel para mensajes técnicos del sistema
    def _crear_panel_logs(self, parent):
        p = crear_panel(parent, "LOGS TÉCNICOS DE SISTEMA")
        p.pack(fill="both", expand=True)
        
        fl = tk.Frame(p, bg=COLORES["bg_terciario"])
        fl.pack(fill="both", expand=True, padx=8, pady=4)
        
        sb = tk.Scrollbar(fl); sb.pack(side="right", fill="y")
        self.txt_logs = tk.Text(fl, font=FUENTES["footer"], bg=COLORES["bg_terciario"], 
                               fg=COLORES["texto_secundario"], relief="flat", height=8,
                               yscrollcommand=sb.set, state="disabled")
        self.txt_logs.pack(fill="both", expand=True); sb.config(command=self.txt_logs.yview)
        self._log("Sistema inicializado correctamente.")

    def _log(self, msg):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.txt_logs.configure(state="normal")
        self.txt_logs.insert(tk.END, f"[{timestamp}] {msg}\n")
        self.txt_logs.see(tk.END)
        self.txt_logs.configure(state="disabled")

    # Implementa la interfaz de entrada de datos y botones de operación
    def _crear_panel_calculadora(self, parent):
        p = crear_panel(parent, "PANEL DE CÁLCULO")
        p.pack(fill="x", pady=(0, 8))
        
        fi = tk.Frame(p, bg=COLORES["bg_secundario"])
        fi.pack(fill="x", padx=8, pady=4)
        
        crear_etiqueta(fi, "Número A:").grid(row=0, column=0, sticky="w", pady=4)
        crear_entrada(fi, self.var_num_a).grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=4, ipady=4)
        
        crear_etiqueta(fi, "Número B:").grid(row=1, column=0, sticky="w", pady=4)
        crear_entrada(fi, self.var_num_b).grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=4, ipady=4)
        
        fi.columnconfigure(1, weight=1)
        
        fb = tk.Frame(p, bg=COLORES["bg_secundario"])
        fb.pack(fill="x", padx=8, pady=8)
        
        ops = [("Sumar", COLORES["btn_suma"], sumar), ("Restar", COLORES["btn_resta"], restar), 
               ("Mult.", COLORES["btn_multiplicar"], multiplicar), ("Div.", COLORES["btn_dividir"], dividir)]
        
        for i, (t, c, f) in enumerate(ops):
            btn = crear_boton(fb, t, lambda o=t, fn=f: self._ejecutar_operacion(o, fn), c, 14)
            btn.grid(row=i//2, column=i%2, padx=4, pady=4, sticky="ew")
        
        fb.columnconfigure((0, 1), weight=1)
        
        fr = tk.Frame(p, bg=COLORES["bg_terciario"], pady=10)
        fr.pack(fill="x", padx=8, pady=(4, 8))
        
        crear_etiqueta(fr, "RESULTADO:", "cuerpo_bold", COLORES["texto_secundario"], COLORES["bg_terciario"]).pack()
        tk.Label(fr, textvariable=self.var_resultado, font=FUENTES["resultado"], 
                 fg=COLORES["acento_verde"], bg=COLORES["bg_terciario"]).pack(pady=2)
        
        self.lbl_estado = tk.Label(p, textvariable=self.var_estado, font=FUENTES["footer"], 
                                   fg=COLORES["texto_secundario"], bg=COLORES["bg_secundario"], anchor="w")
        self.lbl_estado.pack(fill="x", padx=8, pady=(0, 4))
        
        crear_boton(p, "Limpiar Campos", self._limpiar_campos, COLORES["bg_terciario"], 30).pack(padx=8, pady=(0, 8))

    # Módulo para visualizar métricas en tiempo real
    def _crear_panel_estadisticas(self, parent):
        p = crear_panel(parent, "ESTADÍSTICAS DEL SISTEMA")
        p.pack(fill="x", pady=(0, 8))
        self.frame_stats = tk.Frame(p, bg=COLORES["bg_secundario"])
        self.frame_stats.pack(fill="x", padx=8, pady=8)
        self._actualizar_estadisticas()

    # Refresca los indicadores estadísticos
    def _actualizar_estadisticas(self):
        for w in self.frame_stats.winfo_children():
            w.destroy()
        s = calcular_estadisticas(self.historial)
        ts = [("Total", s["total"], COLORES["acento_primario"]), 
              ("Éxito", s["exitosas"], COLORES["acento_verde"]), 
              ("Falla", s["fallidas"], COLORES["acento_rojo"])]
        
        for i, (t, v, c) in enumerate(ts):
            crear_tarjeta_estadistica(self.frame_stats, t, str(v), c).grid(row=0, column=i, padx=4, pady=4, sticky="ew")
        self.frame_stats.columnconfigure((0, 1, 2), weight=1)
        
        if s["ultima_operacion"]:
            u = s["ultima_operacion"]
            txt = f"Última: {u['operacion']}({u['valor_a']}, {u['valor_b']}) = {u['resultado']}"
            crear_etiqueta(self.frame_stats, txt, "footer", COLORES["acento_azul"]).grid(row=1, column=0, columnspan=3, pady=(8, 0))

    # Panel central para la auditoría de operaciones
    def _crear_panel_historial(self, parent):
        p = crear_panel(parent, "HISTORIAL DE OPERACIONES")
        p.pack(fill="both", expand=True)
        fl = tk.Frame(p, bg=COLORES["bg_secundario"])
        fl.pack(fill="both", expand=True, padx=8, pady=4)
        sb = tk.Scrollbar(fl); sb.pack(side="right", fill="y")
        
        self.lista_historial = tk.Listbox(fl, font=FUENTES["tabla"], bg=COLORES["bg_terciario"], 
                                         fg=COLORES["texto_principal"], relief="flat", highlightthickness=0, yscrollcommand=sb.set)
        self.lista_historial.pack(fill="both", expand=True); sb.config(command=self.lista_historial.yview)
        
        fb = tk.Frame(p, bg=COLORES["bg_secundario"]); fb.pack(fill="x", padx=8, pady=8)
        crear_boton(fb, "Borrar Todo", self._limpiar_historial, COLORES["acento_rojo"], 18).pack(side="left", padx=(0, 4))
        crear_boton(fb, "TXT", self._exportar_txt, COLORES["bg_terciario"], 12).pack(side="left", padx=2)
        crear_boton(fb, "CSV", self._exportar_csv, COLORES["bg_terciario"], 12).pack(side="left", padx=2)

    # Dashboard de validación para pruebas Pytest
    def _crear_panel_pruebas_qa(self, parent):
        p = crear_panel(parent, "PANEL DE PRUEBAS UNITARIAS — QA")
        p.pack(fill="both", expand=True)
        
        self.fr_res_qa = tk.Frame(p, bg=COLORES["bg_secundario"]); self.fr_res_qa.pack(fill="x", padx=8, pady=4)
        self.lbl_qa_total = crear_etiqueta(self.fr_res_qa, "Total: —  |  Aprobadas: —  |  Fallidas: —", "cuerpo_bold", COLORES["texto_secundario"])
        self.lbl_qa_total.pack(fill="x", pady=4)
        
        self.fr_barra = tk.Frame(p, bg=COLORES["bg_terciario"], height=20); self.fr_barra.pack(fill="x", padx=8, pady=4); self.fr_barra.pack_propagate(False)
        self.barra_verde = tk.Frame(self.fr_barra, bg=COLORES["acento_verde"]); self.barra_verde.place(x=0, y=0, relheight=1, relwidth=0)
        self.barra_roja = tk.Frame(self.fr_barra, bg=COLORES["acento_rojo"]); self.barra_roja.place(relx=1, y=0, relheight=1, relwidth=0)
        
        fp = tk.Frame(p, bg=COLORES["bg_secundario"]); fp.pack(fill="both", expand=True, padx=8, pady=4)
        sb = tk.Scrollbar(fp); sb.pack(side="right", fill="y")
        self.lista_pruebas = tk.Listbox(fp, font=FUENTES["tabla"], bg=COLORES["bg_terciario"], 
                                       fg=COLORES["texto_principal"], relief="flat", highlightthickness=0, yscrollcommand=sb.set)
        self.lista_pruebas.pack(fill="both", expand=True); sb.config(command=self.lista_pruebas.yview)
        
        fb = tk.Frame(p, bg=COLORES["bg_secundario"]); fb.pack(fill="x", padx=8, pady=8)
        crear_boton(fb, "Ejecutar Pruebas Pytest", self._ejecutar_pruebas, COLORES["acento_verde"], 24).pack(side="left", padx=(0, 4))
        crear_boton(fb, "Reporte QA", self._exportar_reporte_qa, COLORES["bg_terciario"], 18).pack(side="left", padx=2)

    # Define la barra inferior con información técnica
    def _crear_footer(self):
        ft = tk.Frame(self, bg=COLORES["bg_terciario"], height=30); ft.pack(fill="x", side="bottom"); ft.pack_propagate(False)
        tk.Label(ft, text="MVC Modular  |  Python 3  |  Testing: Pytest  |  Dashboard de Ingeniería", 
                 font=FUENTES["footer"], fg=COLORES["texto_secundario"], bg=COLORES["bg_terciario"]).pack(pady=6)

    # Procesa la operación seleccionada capturando posibles errores
    def _ejecutar_operacion(self, nombre_op, func):
        try:
            na, nb = validar_campos_completos(self.var_num_a.get(), self.var_num_b.get())
            res = func(na, nb); rf = formatear_resultado(res)
            self.var_resultado.set(rf)
            self.var_estado.set(f"✓ {nombre_op} ejecutada correctamente.")
            self.lbl_estado.configure(fg=COLORES["acento_verde"])
            reg = crear_registro_operacion(nombre_op, na, nb, rf, "Exitoso")
            self.historial.append(reg); self._add_hist_vis(reg); self._actualizar_estadisticas()
            self._log(f"Operación Exitosa: {nombre_op}({na}, {nb})")
        except Exception as e:
            self._manejar_error(nombre_op, str(e))

    # Centraliza el manejo visual de errores y excepciones
    def _manejar_error(self, op, msg):
        self.var_resultado.set("ERROR"); self.var_estado.set(f"✗ Error: {msg}"); self.lbl_estado.configure(fg=COLORES["acento_rojo"])
        reg = crear_registro_operacion(op, self.var_num_a.get(), self.var_num_b.get(), msg, "Error")
        self.historial.append(reg); self._add_hist_vis(reg); self._actualizar_estadisticas()
        self._log(f"ERROR en {op}: {msg}")
        messagebox.showwarning("Error", msg)

    # Inserta visualmente la operación en el componente Listbox
    def _add_hist_vis(self, r):
        ic = "✓" if r["estado"] == "Exitoso" else "✗"
        self.lista_historial.insert(0, f"  [{ic}]  {r['timestamp']}  |  {r['operacion']} = {r['resultado']}")
        self.lista_historial.itemconfig(0, fg=COLORES["acento_verde"] if ic=="✓" else COLORES["acento_rojo"])

    def _limpiar_campos(self):
        self.var_num_a.set(""); self.var_num_b.set(""); self.var_resultado.set("—"); self._log("Campos de entrada limpiados.")

    def _limpiar_historial(self): 
        if messagebox.askyesno("Confirmar", "¿Borrar historial?"):
            self.historial.clear(); self.lista_historial.delete(0, tk.END); self._actualizar_estadisticas()
            self._log("Historial de operaciones borrado.")

    def _exportar_txt(self):
        r = filedialog.asksaveasfilename(defaultextension=".txt")
        if r: 
            exportar_historial_txt(self.historial, r)
            self._log(f"Historial exportado a TXT: {os.path.basename(r)}")

    def _exportar_csv(self):
        r = filedialog.asksaveasfilename(defaultextension=".csv")
        if r: 
            exportar_historial_csv(self.historial, r)
            self._log(f"Historial exportado a CSV: {os.path.basename(r)}")

    def _exportar_reporte_qa(self):
        r = filedialog.asksaveasfilename(defaultextension=".txt")
        if r: 
            exportar_reporte_qa(self.resultados_qa, r)
            self._log(f"Reporte QA exportado: {os.path.basename(r)}")

    # Ejecuta el motor Pytest y parsea la salida para el dashboard
    def _ejecutar_pruebas(self):
        self.lista_pruebas.delete(0, tk.END); self.resultados_qa.clear()
        self.var_estado.set("⏳ Ejecutando pruebas..."); self._log("Iniciando motor de pruebas Pytest...")
        self.update_idletasks()
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        tf = os.path.join(base, "test_calculadora.py")
        try:
            p = subprocess.run([sys.executable, "-m", "pytest", tf, "-v", "--color=no"], capture_output=True, text=True, cwd=base)
            ok = tot = 0
            for l in p.stdout.split("\n"):
                if "PASSED" in l or "FAILED" in l:
                    tot += 1; st = "PASSED" if "PASSED" in l else "FAILED"
                    nm = l.split("::")[-1].split(" ")[0]
                    if st == "PASSED": ok += 1
                    self.resultados_qa.append({"nombre": nm, "estado": st})
                    self.lista_pruebas.insert(tk.END, f"  [{'✓' if st=='PASSED' else '✗'}] {st:8s} | {nm}")
                    self.lista_pruebas.itemconfig(tk.END, fg=COLORES["acento_verde"] if st=="PASSED" else COLORES["acento_rojo"])
            
            self.lbl_qa_total.configure(text=f"Total: {tot}  |  Aprobadas: {ok}  |  Fallidas: {tot-ok}", 
                                      fg=COLORES["acento_verde"] if tot==ok and tot > 0 else COLORES["acento_rojo"])
            rv = ok / tot if tot > 0 else 0
            self.barra_verde.place(relwidth=rv); self.barra_roja.place(relx=rv, relwidth=(1-rv) if tot > 0 else 0)
            self.var_estado.set("✓ Pruebas QA finalizadas")
            self._log(f"Suite de pruebas terminada. {ok}/{tot} aprobadas.")
        except Exception as e: 
            self._log(f"CRITICAL ERROR ejecutando Pytest: {str(e)}")
            messagebox.showerror("Error", str(e))
from datetime import datetime
