# ⚙️ Sistema de Cálculo Profesional y Auditoría de Pruebas de Software

Este proyecto ha sido desarrollado como una solución integral para el curso de **Pruebas de Software**, aplicando metodologías de vanguardia en Aseguramiento de Calidad (QA), Arquitectura Modular (MVC) y Pruebas Unitarias Automatizadas.

## 🎯 Objetivo del Proyecto
Demostrar la implementación de un sistema robusto de cálculo aritmético donde la **integridad de los datos** y la **validación de software** son los pilares fundamentales. No se trata solo de una calculadora, sino de un entorno de pruebas controlado y auditable.

## 🧪 Ingeniería de Pruebas de Software

El núcleo del proyecto se basa en la validación continua. Se ha implementado una suite de pruebas utilizando **Pytest** que garantiza que cada línea de lógica responda exactamente a los requerimientos técnicos.

### Metodología de Pruebas: Patrón AAA
Todas nuestras pruebas unitarias en `test_calculadora.py` siguen el estándar industrial **AAA**:
1.  **Arrange (Organizar)**: Configuración del escenario de prueba (inputs y outputs esperados).
2.  **Act (Actuar)**: Ejecución de la unidad de código bajo evaluación.
3.  **Assert (Afirmar)**: Verificación de que el resultado obtenido coincide con el esperado.

### Matriz de Casos de Prueba (QA Matrix)
Se han diseñado y validado exactamente **14 casos de prueba (TC-01 a TC-14)** que cubren:
- **Camino Feliz**: Operaciones válidas con enteros y decimales.
- **Casos de Borde**: Operaciones con cero y números negativos.
- **Manejo de Errores**: Validación de excepciones `ValueError` (División por cero).
- **Seguridad y Robustez**: Validación de `TypeError` ante inyección de datos inválidos (Strings, Listas, None).

| ID | Categoría | Entrada | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| TC-01 a TC-03 | Sumas | Varias | Éxito Numérico |
| TC-05 a TC-06 | Restas | Varias | Éxito Numérico |
| TC-07 a TC-08 | Multiplicación | Varias | Éxito Numérico |
| TC-09 a TC-11 | División | Varias | Éxito / ValueError |
| TC-12 a TC-14 | Tipado | Inválidos | TypeError |

## 🛠️ Arquitectura y Tecnologías

- **Lenguaje**: Python 3.10+
- **Framework de Pruebas**: Pytest (QA Engine)
- **Interfaz**: Tkinter (Dashboard de Ingeniería)
- **Patrón de Diseño**: MVC (Modelo-Vista-Controlador)

### Características de Robustez
- **Validación Tipográfica**: Uso de `Type Hinting` y `isinstance` para prevenir errores de tipo en tiempo de ejecución.
- **Funciones Puras**: Lógica matemática aislada de la interfaz para facilitar el testeo.
- **Dashboard QA Integrado**: La GUI permite ejecutar la suite de pruebas y visualizar el estado del software en tiempo real con barras de progreso y logs técnicos.

## 🚀 Instalación y Ejecución

1.  Clonar el repositorio:
    ```bash
    git clone https://github.com/usuario/Sistema-Calculo-Pruebas-Software.git
    ```
2.  Instalar dependencias:
    ```bash
    pip install pytest
    ```
3.  Ejecutar la aplicación principal:
    ```bash
    python main.py
    ```
4.  Ejecutar pruebas desde terminal:
    ```bash
    pytest -v
    ```

---
**Proyecto desarrollado para el curso: Pruebas de Software**  
*Enfoque en Calidad, Robustez y Validación Automatizada.*
