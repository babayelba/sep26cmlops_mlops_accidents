"""Connexion à PostgreSQL et description des 4 tables BAAC.

Créer les tables (sans effet si elles existent déjà) :
    uv run python -m src.data.database
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import (
    BigInteger, Column, Float, ForeignKey, Integer, MetaData, Table, Text, create_engine,
)
from sqlalchemy.exc import OperationalError

# Racine du projet : ce fichier est dans src/data/, on remonte donc de deux dossiers
ROOT = Path(__file__).resolve().parents[2]


def get_engine():
    """Prépare la connexion à la base, avec l'adresse écrite dans .env."""
    load_dotenv(ROOT / ".env")  # lit .env : le mot de passe n'est jamais dans le code
    url = os.getenv("DATABASE_URL")
    if not url:
        raise SystemExit("DATABASE_URL absente : copiez .env.example en .env")
    return create_engine(url)


# Types utilisés :
#   BigInteger  grand nombre entier (201900000001 dépasse la limite d'Integer)
#   Integer     nombre entier : les codes ONISR, avec -1 = non renseigné
#   Float       nombre à virgule
#   Text        texte ("2A", "AUTOROUTE A3")
#
# primary_key : identifiant unique, la base refuse les doublons
# ForeignKey  : la valeur doit exister dans l'autre table
# index       : accélère les recherches sur cette colonne

metadata = MetaData()  # regroupe les 4 tables

# Une ligne = un accident
caracteristiques = Table(
    "caracteristiques", metadata,
    Column("num_acc", BigInteger, primary_key=True, autoincrement=False),
    Column("jour", Integer),
    Column("mois", Integer),
    Column("an", Integer),
    Column("hrmn", Text),       # "01:30"
    Column("lum", Integer),
    Column("dep", Text),        # texte, à cause de la Corse : 2A, 2B
    Column("com", Text),
    Column("agg", Integer),
    Column("int", Integer),
    Column("atm", Integer),
    Column("col", Integer),
    Column("adr", Text),
    Column("lat", Float),
    Column("long", Float),
)

# Une ligne = le lieu d'un accident
lieux = Table(
    "lieux", metadata,
    Column("num_acc", BigInteger, ForeignKey("caracteristiques.num_acc"),
           primary_key=True, autoincrement=False),
    Column("catr", Integer),
    Column("voie", Text),
    Column("v1", Text),
    Column("v2", Text),
    Column("circ", Integer),
    Column("nbv", Integer),
    Column("vosp", Integer),
    Column("prof", Integer),
    Column("pr", Text),
    Column("pr1", Text),
    Column("plan", Integer),
    Column("lartpc", Float),
    Column("larrout", Float),
    Column("surf", Integer),
    Column("infra", Integer),
    Column("situ", Integer),
    Column("vma", Integer),
)

# Une ligne = un véhicule
vehicules = Table(
    "vehicules", metadata,
    Column("id_vehicule", BigInteger, primary_key=True, autoincrement=False),
    Column("num_acc", BigInteger, ForeignKey("caracteristiques.num_acc"),
           nullable=False, index=True),
    Column("num_veh", Text),
    Column("senc", Integer),
    Column("catv", Integer),
    Column("obs", Integer),
    Column("obsm", Integer),
    Column("choc", Integer),
    Column("manv", Integer),
    Column("motor", Integer),
    Column("occutc", Integer),
)

# Une ligne = une personne
usagers = Table(
    "usagers", metadata,
    # Le fichier n'a pas d'identifiant par personne : la base numérote elle-même (1, 2, 3...)
    Column("id", Integer, primary_key=True),
    Column("num_acc", BigInteger, ForeignKey("caracteristiques.num_acc"),
           nullable=False, index=True),
    Column("id_vehicule", BigInteger, ForeignKey("vehicules.id_vehicule"), index=True),
    Column("num_veh", Text),
    Column("place", Integer),
    Column("catu", Integer),
    Column("grav", Integer),    # sert à calculer ce que le modèle doit prédire
    Column("sexe", Integer),
    Column("an_nais", Integer),
    Column("trajet", Integer),
    Column("secu1", Integer),
    Column("secu2", Integer),
    Column("secu3", Integer),
    Column("locp", Integer),
    Column("actp", Text),       # contient des lettres : A, B
    Column("etatp", Integer),
)


# Ce bloc s'exécute seulement si on lance le fichier, pas si on l'importe
if __name__ == "__main__":
    engine = get_engine()
    try:
        metadata.create_all(engine)  # crée les tables absentes, ne touche pas aux autres
    except OperationalError as error:
        raise SystemExit(f"Connexion impossible : {error.orig}")
    print("Tables prêtes :", ", ".join(metadata.tables))
