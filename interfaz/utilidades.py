import os
import csv
from datetime import datetime
from typing import List, Dict, Any, Tuple

# Retorna la estampa de tiempo actual formateada
def obtener_fecha_hora() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Valida y convierte una cadena a float
def validar_entrada_numerica(valor: str) -> float:
    if not valor or str(valor).strip() == "":
        raise ValueError("El campo no puede estar vacío.")
    try:
        return float(str(valor).strip())
    except:
        raise ValueError(f"'{valor}' no es un número válido.")

# Valida ambos campos de entrada simultáneamente
def validar_campos_completos(v1: str, v2: str) -> Tuple[float, float]:
    return validar_entrada_numerica(v1), validar_entrada_numerica(v2)

# Formatea el resultado para evitar decimales innecesarios
def formatear_resultado(valor: float) -> str:
    if valor == int(valor):
        return str(int(valor))
    return str(round(valor, 6))

# Genera un diccionario con los datos de la operación
def crear_registro_operacion(op: str, n1: Any, n2: Any, res: str, st: str) -> Dict[str, Any]:
    return {
        "timestamp": obtener_fecha_hora(),
        "operacion": op,
        "valor_a": n1,
        "valor_b": n2,
        "resultado": res,
        "estado": st
    }

# Calcula métricas generales del historial
def calcular_estadisticas(historial: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(historial)
    exitosas = sum(1 for r in historial if r["estado"] == "Exitoso")
    
    conteo = {"Suma": 0, "Resta": 0, "Multiplicación": 0, "División": 0}
    for r in historial:
        op = r.get("operacion", "")
        if op in conteo:
            conteo[op] += 1
            
    ultima = historial[-1] if historial else None
    
    return {
        "total": total,
        "exitosas": exitosas,
        "fallidas": total - exitosas,
        "conteo_operaciones": conteo,
        "ultima_operacion": ultima
    }

# Exporta los registros a un archivo de texto plano
def exportar_historial_txt(historial: List[Dict[str, Any]], ruta: str):
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write("=" * 72 + "\n")
        archivo.write("  HISTORIAL DE OPERACIONES - CALCULADORA PROFESIONAL\n")
        archivo.write(f"  Generado: {obtener_fecha_hora()}\n")
        archivo.write("=" * 72 + "\n\n")
        
        for i, reg in enumerate(historial, 1):
            linea = f"  [{i:03d}] {reg['timestamp']} | {reg['operacion']} | Res: {reg['resultado']} | {reg['estado']}\n"
            archivo.write(linea)
            
        archivo.write("\n" + "=" * 72 + "\n")
        archivo.write(f"  Total de registros: {len(historial)}\n")
        archivo.write("=" * 72 + "\n")

# Exporta los registros a formato CSV
def exportar_historial_csv(historial: List[Dict[str, Any]], ruta: str):
    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        campos = ["timestamp", "operacion", "valor_a", "valor_b", "resultado", "estado"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(historial)

# Genera el reporte técnico de las pruebas Pytest
def exportar_reporte_qa(resultados: List[Dict[str, Any]], ruta: str):
    with open(ruta, "w", encoding="utf-8") as archivo:
        archivo.write("=" * 72 + "\n")
        archivo.write("  REPORTE DE CALIDAD (QA) - SISTEMA DE CÁLCULO\n")
        archivo.write(f"  Generado: {obtener_fecha_hora()}\n")
        archivo.write("=" * 72 + "\n\n")
        
        for r in resultados:
            icono = "✓" if r.get("estado") == "PASSED" else "✗"
            archivo.write(f"  [{icono}] {r.get('nombre')} | {r.get('estado')}\n")
            
        archivo.write("\n" + "=" * 72 + "\n")
