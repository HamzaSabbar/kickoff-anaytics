from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


INPUT_DIRECTORY = Path("data/source/kaggle")
OUTPUT_DIRECTORY = Path("data/raw/kaggle")

FILES_TO_LOAD = [
    "games.csv",
    "clubs.csv",
    "competitions.csv",
    "club_games.csv",
    "countries.csv",
]


def generate_output_directory() -> Path:
    """Crée un dossier de sortie horodaté."""

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = OUTPUT_DIRECTORY / timestamp
    output_path.mkdir(parents=True, exist_ok=True)

    return output_path


def load_csv(csv_path: Path) -> pd.DataFrame:
    """Charge un fichier CSV dans un DataFrame."""

    if not csv_path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {csv_path}")

    return pd.read_csv(csv_path, low_memory=False)


def save_parquet(
    dataframe: pd.DataFrame,
    output_path: Path,
) -> None:
    """Enregistre un DataFrame au format Parquet."""

    dataframe.to_parquet(
        output_path,
        index=False,
        engine="pyarrow",
    )


def convert_file(
    filename: str,
    output_directory: Path,
) -> None:
    """Convertit un fichier CSV en Parquet."""

    csv_path = INPUT_DIRECTORY / filename
    dataframe = load_csv(csv_path)

    parquet_filename = csv_path.with_suffix(".parquet").name
    parquet_path = output_directory / parquet_filename

    save_parquet(dataframe, parquet_path)

    print(
        f"{filename} → {parquet_path} "
        f"({len(dataframe):,} lignes, "
        f"{len(dataframe.columns)} colonnes)"
    )


def main() -> None:
    """Lance l'import du dataset historique."""

    output_directory = generate_output_directory()

    for filename in FILES_TO_LOAD:
        convert_file(filename, output_directory)

    print(f"\nImport terminé : {output_directory}")


if __name__ == "__main__":
    main()