import csv
import json
from collections import Counter


def lire_connexions(chemin: str) -> list[dict]:
    """Lit le fichier CSV et renvoie une liste de dictionnaires (un par événement)."""
    with open(chemin, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def analyser(evenements: list[dict], config: dict) -> dict:
    """Compte les échecs par utilisateur et par IP, et repère les IP suspectes."""
    par_user = Counter()
    par_ip = Counter()

    for e in evenements:
        if e["statut"] == config["statut_echec"]:
            par_user[e["utilisateur"]] += 1
            par_ip[e["ip"]] += 1

    return {
        "total_evenements": len(evenements),
        "total_echecs": sum(par_ip.values()),
        "echecs_par_utilisateur": dict(par_user),
        "echecs_par_ip": dict(par_ip),
        "ip_suspectes": [ip for ip, n in par_ip.items()
                         if n >= config["seuil_echecs"]],
    }


# Petit test pour vérifier que ça marche (lancé seulement si on exécute ce fichier)
if __name__ == "__main__":
    with open("../data/config.json", encoding="utf-8") as f:
        config = json.load(f)
    evenements = lire_connexions("../data/connexions.csv")
    print(analyser(evenements, config))