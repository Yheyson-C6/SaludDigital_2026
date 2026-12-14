from pathlib import Path
import subprocess
import sys

base_dir = Path(__file__).resolve().parent
notebooks = [
    base_dir / "scripts" / "1_Crear_Carpetas.ipynb",
    base_dir / "scripts" / "2_Crear_Estructura.ipynb",
    base_dir / "scripts" / "3_Generar_Data_Turismo.ipynb",
    base_dir / "scripts" / "4_Proceso_ETL.ipynb",
    base_dir / "scripts" / "5_Loading_MongoDB.ipynb",
    base_dir / "scripts" / "6_Reportes.ipynb",
]

for nb in notebooks:
    print(f"Ejecutando {nb.name}...")
    subprocess.run(
        [
            sys.executable, "-m", "jupyter", "nbconvert",
            "--to", "notebook", "--execute", "--inplace", str(nb)
        ],
        check=True,
    )

print("Pipeline completo ejecutado con éxito.")