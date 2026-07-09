from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

input_path = BASE_DIR / "lotes.csv"
output_path = BASE_DIR / "lotes_validados.csv"

def main():

    if not input_path.exists():
        print("lotes.csv no existe. Creando archivo de ejemplo...")

        df = pd.DataFrame({
            "id_lote":[1,2,3],
            "producto":["Vacuna","Antibiótico","Vitaminas"],
            "cantidad":[100,80,120]
        })

        df.to_csv(input_path,index=False)

    df = pd.read_csv(input_path)

    df["estado"] = "VALIDADO"

    df.to_csv(output_path,index=False)

    print("Archivo generado:", output_path)

if __name__=="__main__":
    main()