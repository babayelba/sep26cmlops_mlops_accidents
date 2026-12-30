"""Nettoie les CSV BAAC et remplit les 4 tables de la base (à exécuter une fois).

Utilisation, depuis la racine du projet :
    uv run python -m src.data.load_database            # remplit la base avec 2019
    uv run python -m src.data.load_database --force    # vide la base, puis la remplit
"""
import argparse

import pandas as pd
from sqlalchemy import Float, Text, func, select
from sqlalchemy.exc import OperationalError

from src.data.database import get_engine, metadata
from src.data.make_dataset import RAW_DIR


def read_csv(table, year):
    """Lit un CSV en texte, sans aucune conversion."""
    path = RAW_DIR / str(year) / f"{table.name}_{year}.csv"
    if not path.exists():
        raise SystemExit(f"Fichier absent : {path}\nLancez d'abord src.data.make_dataset")
    df = pd.read_csv(path, sep=";", dtype=str)
    df.columns = df.columns.str.lower()  # Num_Acc -> num_acc, comme dans la base
    return df


def clean(df, table):
    """Corrige les défauts repérés dans le notebook, selon le type de chaque colonne."""
    result = pd.DataFrame()
    for column in table.columns:
        if column.name == "id":  # numéro créé par la base, absent du CSV
            continue

        # Pour toutes les colonnes : retirer les espaces au début et à la fin (" -1" -> "-1")
        values = df[column.name].str.strip()

        if isinstance(column.type, Text):
            result[column.name] = values
            continue

        if isinstance(column.type, Float):
            # "48,8962100" -> 48.89621
            numbers = pd.to_numeric(values.str.replace(",", "."), errors="coerce")
        else:
            # "138\xa0306\xa0524" -> 138306524 (\xa0 = espace insécable)
            values = values.str.replace("\xa0", "").str.replace(" ", "")
            # Int64, avec une majuscule, accepte les valeurs manquantes
            numbers = pd.to_numeric(values, errors="coerce").astype("Int64")

        # errors="coerce" vide les valeurs illisibles : on le signale au lieu de le cacher
        lost = int(values.notna().sum() - numbers.notna().sum())
        if lost:
            print(f"Attention : {lost} valeurs illisibles dans {table.name}.{column.name}")
        result[column.name] = numbers

    # Département sur 2 caractères, commune sur 5 : "1" -> "01"
    if "dep" in result:
        result["dep"] = result["dep"].str.zfill(2)
        result["com"] = result["com"].str.zfill(5)
    return result


def count_rows(connection, table):
    """Nombre de lignes d'une table : SELECT count(*) FROM table"""
    return connection.execute(select(func.count()).select_from(table)).scalar()


def load(years, force=False):
    """Nettoie tous les fichiers, puis remplit la base."""
    # sorted_tables donne l'ordre des liens : caracteristiques en premier
    tables = metadata.sorted_tables
    engine = get_engine()
    metadata.create_all(engine)

    # begin() ouvre une transaction : tout est enregistré, ou rien en cas d'erreur
    with engine.begin() as connection:
        if count_rows(connection, metadata.tables["caracteristiques"]) > 0:
            if not force:
                raise SystemExit("La base est déjà remplie. Ajoutez --force pour recommencer.")
            for table in reversed(tables):  # ordre inverse, pour respecter les liens
                connection.execute(table.delete())

        for table in tables:
            df = pd.concat([clean(read_csv(table, year), table) for year in years])
            df.to_sql(table.name, connection, if_exists="append", index=False, chunksize=10_000)

            # Contrôle : autant de lignes dans la base que dans les CSV
            in_database = count_rows(connection, table)
            if in_database != len(df):
                raise SystemExit(f"{table.name} : {len(df)} lignes lues, {in_database} en base")
            print(f"{table.name:<17} {in_database:>7} lignes")


# Ce bloc s'exécute seulement si on lance le fichier, pas si on l'importe
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Nettoie les CSV et remplit la base")
    parser.add_argument("--years", type=int, nargs="+", default=[2019])
    parser.add_argument("--force", action="store_true", help="vider la base avant de la remplir")
    args = parser.parse_args()
    try:
        load(args.years, args.force)
    except OperationalError as error:
        raise SystemExit(f"Connexion impossible : {error.orig}")
