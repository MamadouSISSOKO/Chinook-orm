from pathlib import Path
import pandas as pd
from models import engine, init_db

DATA_DIR = Path("data")

CSV_TABLES = {
    "artists.csv": "artist",
    "albums.csv": "album",
    "genres.csv": "genre",
    "tracks.csv": "track",
    "playlists.csv": "playlist",
    "playlist_track.csv": "playlist_track",
    "invoice_line.csv": "invoice_line",
}


def importer_csvs():
    init_db()
    for filename, table_name in CSV_TABLES.items():
        csv_path = DATA_DIR / filename
        if not csv_path.exists():
            print(f"[Attention] Fichier introuvable : {csv_path}")
            continue
        df = pd.read_csv(csv_path)
        df.to_sql(table_name, con=engine, if_exists="replace", index=False)
        print(f"[OK] {filename} -> table '{table_name}' ({len(df)} lignes)")

if __name__ == "__main__":
    importer_csvs()
