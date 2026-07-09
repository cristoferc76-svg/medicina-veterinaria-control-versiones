from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

input_path = BASE_DIR / "lotes_validados.csv"
output_path = BASE_DIR / "produccion.csv"

def main():

    if not input_path.exists():
        raise FileNotFoundError("No existe lotes_validados.csv")

    df = pd.read_csv(input_path)

    df["produccion"] = df["cantidad"] * 2

    df.to_csv(output_path,index=False)

    print("Producción procesada correctamente.")

if __name__=="__main__":
    main()