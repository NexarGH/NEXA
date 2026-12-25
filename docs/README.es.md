# NEXA

**Sistema de análisis fundamental y decisiones de trading asistido por IA.**

NEXA es un proyecto experimental que investiga cómo convertir publicaciones económicas y contexto de mercado en análisis transparentes y estructurados para MetaTrader 5.

> **Estado:** desarrollo inicial. NEXA no ejecuta operaciones ni ofrece asesoramiento financiero. La primera versión es una base de análisis de datos, no un generador de señales.

## Objetivos
- Recopilar publicaciones económicas y noticias relevantes verificables.
- Comparar el resultado real con el consenso y la lectura anterior.
- Separar los datos medidos de su interpretación y de las hipótesis.
- Evaluar posibles impactos por activo y horizonte temporal.
- Exigir confirmación del mercado y controles de riesgo independientes antes de una ejecución futura.
- Registrar entradas y salidas para probar y auditar los resultados.

## Alcance actual — v0.1
La primera entrega ofrece una biblioteca Python que valida una publicación económica y calcula la diferencia numérica entre el dato real y el pronóstico. Deliberadamente **no determina si el resultado es alcista o bajista**: el significado de un valor mayor o menor depende del indicador, del contexto económico y de lo que el mercado ya haya descontado.

## Estructura
~~~text
NEXA/
├── docs/
├── src/nexa/
├── tests/
├── .env.example
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
~~~

## Inicio rápido
Se requiere Python 3.10 o superior.

~~~bash
python -m venv .venv
python -m pip install -e ".[dev]"
pytest
~~~

Activación del entorno:
- Windows PowerShell: .venv\Scripts\Activate.ps1
- macOS/Linux: source .venv/bin/activate

## Principios de seguridad
- No publiques credenciales del bróker, claves API ni datos personales.
- Una sola publicación económica no basta para justificar una operación.
- El núcleo inicial solo informa diferencias entre datos; no genera órdenes.
- Cualquier módulo futuro de ejecución deberá tener límites de riesgo independientes, validación, registros y pruebas en demo.

Consulta la [arquitectura](architecture.md) y la [hoja de ruta](roadmap.md).

## Licencia
Este proyecto se distribuye bajo la licencia MIT. Consulta [LICENSE](../LICENSE).
