from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

input_path = BASE_DIR / "produccion.csv"
output_path = BASE_DIR / "reporte_produccion.xlsx"

def main():

    if not input_path.exists():
        raise FileNotFoundError("No existe produccion.csv")

    df = pd.read_csv(input_path)

    resumen = pd.DataFrame({
        "Total de lotes":[len(df)],
        "Producción total":[df["produccion"].sum()]
    })

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer,index=False,sheet_name="Produccion")
        resumen.to_excel(writer,index=False,sheet_name="Resumen")

    print("Reporte generado correctamente.")

if __name__=="__main__":
    main()