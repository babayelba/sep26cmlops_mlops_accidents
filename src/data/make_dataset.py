"""On télécharge les fichiers BAAC (accidents de la route) depuis data.gouv.fr.

Utilisation, depuis la racine du projet :
    uv run python -m src.data.make_dataset                    # 2019
    uv run python -m src.data.make_dataset --years 2019 2020  # plusieurs années
"""
import argparse
import re
from pathlib import Path

import requests

# Racine du projet : ce fichier est dans src/data/, on remonte donc de deux dossiers
ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw" / "baac"

# Adresse qui renvoie la liste de tous les fichiers du jeu de données
DATASET_API = "https://www.data.gouv.fr/api/1/datasets/53698f4ca3a729239d2036df/"

# Les 4 fichiers publiés chaque année
TABLES = ["caracteristiques", "lieux", "vehicules", "usagers"]


def identify(filename):
    """Reconnaît un fichier d'après son nom : « usagers-2019.csv » -> ("usagers", 2019).

    Renvoie None si le fichier ne nous intéresse pas.
    """
    # car[a-z]* accepte les variantes du site : caracteristiques, carcteristiques, caract
    # \d{4} correspond à l'année, sur 4 chiffres
    match = re.fullmatch(
        r"(car[a-z]*|lieux|vehicules|usagers)[-_](\d{4})\.csv", filename.strip().lower()
    )
    if match is None:
        return None
    name, year = match.groups()
    if name.startswith("car"):
        name = "caracteristiques"
    return name, int(year)


def list_urls():
    """Demande à data.gouv.fr l'adresse de chaque fichier : {("usagers", 2019): "https://..."}"""
    response = requests.get(DATASET_API, timeout=60)
    response.raise_for_status()  # arrête le script si le site répond par une erreur
    urls = {}
    for resource in response.json()["resources"]:
        key = identify(resource["title"])
        if key is not None:
            urls.setdefault(key, resource["url"])  # garde la première adresse trouvée
    return urls


def download(years):
    """Télécharge les 4 fichiers de chaque année, sauf ceux déjà présents."""
    urls = list_urls()
    for year in years:
        folder = RAW_DIR / str(year)
        folder.mkdir(parents=True, exist_ok=True)  # crée le dossier s'il n'existe pas
        for table in TABLES:
            target = folder / f"{table}_{year}.csv"
            if target.exists():
                print(f"Déjà présent : {target.name}")
                continue
            if (table, year) not in urls:
                raise SystemExit(f"Introuvable sur data.gouv.fr : {table} {year}")
            response = requests.get(urls[table, year], timeout=300)
            response.raise_for_status()
            target.write_bytes(response.content)
            print(f"Téléchargé : {target.name} ({len(response.content) / 1e6:.1f} Mo)")


# Ce bloc s'exécute seulement si on lance le fichier, pas si on l'importe
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Télécharge les fichiers BAAC")
    parser.add_argument("--years", type=int, nargs="+", default=[2019])
    args = parser.parse_args()
    try:
        download(args.years)
    except requests.RequestException as error:
        raise SystemExit(f"Téléchargement impossible : {error}")
