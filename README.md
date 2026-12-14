# 🏥 Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

## Descripción General
Proyecto de análisis de datos del Centro Médico Bienestar 2026 que abarca generación de datos simulados, limpieza ETL, almacenamiento en MongoDB (`SaludDigital_2026.pacientes`), visualización con Pandas/Matplotlib, control de versiones en Git/GitHub e integración continua con Jenkins.

## Fases del Proyecto
1. **Fase 1 (`1_Crear_Carpetas.ipynb`)**: Creación de estructura de directorios (`data`, `database`, `reports`, `ci`, `git`, `scripts`).
2. **Fase 2 (`2_Crear_Estructura.ipynb`)**: Generación de `data/base.csv` con el esquema de pacientes.
3. **Fase 3 (`3_Generar_Data_Turismo.ipynb`)**: Simulación de 100,000+ registros en `data/pacientes.csv` con nulos, `"NA"`, duplicados y valores atípicos.
4. **Fase 4 (`4_Proceso_ETL.ipynb`)**: Limpieza de datos, validación de tipos, formateo de fechas y exportación a `database/pacientes_clean.csv`.
5. **Fase 5 (`5_Loading_MongoDB.ipynb`)**: Carga de datos limpios en la base `SaludDigital_2026`, colección `pacientes`.
6. **Fase 6 (`6_Reportes.ipynb`)**: Generación de gráficos y reporte tabular en `reports/`.

## Autor
Yheyson Roni, Castillo Bustamante — Fecha: 14.12.2026