"""Corrigé du mini-exercice : compter les événements FAILED dans un CSV."""
import csv
from pathlib import Path

# Chemin du CSV, calculé à partir de la position de ce fichier
CHEMIN = Path(__file__).resolve().parent / "petit_connexions.csv"


def compter_failed(chemin: str) -> int:
    """Retourne le nombre de lignes dont la colonne 'statut' vaut FAILED."""
    nb = 0
    with open(chemin, encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f):      # chaque ligne = un dictionnaire
            if ligne["statut"] == "FAILED":
                nb += 1
    return nb


def echecs_par_utilisateur(chemin: str) -> dict:
    """Bonus : retourne {utilisateur: nombre d'échecs}."""
    resultat = {}
    with open(chemin, encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f):
            if ligne["statut"] == "FAILED":
                u = ligne["utilisateur"]
                resultat[u] = resultat.get(u, 0) + 1
    return resultat


if __name__ == "__main__":
    print("Nombre d'événements FAILED :", compter_failed(str(CHEMIN)))
    print("Par utilisateur :", echecs_par_utilisateur(str(CHEMIN)))