"""Projet CSV et JSON en cybersécurité : analyse de connexions.

Pipeline : config.json -> connexions.csv -> analyse -> rapport.json

- lire_connexions() et analyser() : Fatimata
- charger_config(), ecrire_rapport() et main() : Luce
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

# Dossier racine du projet (le parent du dossier src/)
BASE = Path(__file__).resolve().parent.parent

# Clés obligatoires de config.json et type attendu pour chacune
CLES_CONFIG = {"seuil_echecs": int, "statut_echec": str}


def lire_connexions(chemin: str) -> list[dict]:
    """Lit le fichier CSV et renvoie une liste de dictionnaires.

    Utilise csv.DictReader() : chaque ligne devient un dictionnaire dont
    les clés sont les noms de colonnes (timestamp, utilisateur, ip, statut).
    """
    with open(chemin, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def charger_config(chemin: str) -> dict:
    """Lit le fichier de configuration JSON et vérifie son contenu.

    Utilise json.load() pour transformer le fichier en dictionnaire Python,
    puis contrôle que les clés attendues existent et ont le bon type.
    Lève KeyError, TypeError ou ValueError si la config est invalide.
    """
    with open(chemin, encoding="utf-8") as f:
        config = json.load(f)

    for cle, type_attendu in CLES_CONFIG.items():
        if cle not in config:
            raise KeyError(f"Clé manquante dans la config : '{cle}'")
        if not isinstance(config[cle], type_attendu):
            raise TypeError(
                f"'{cle}' doit être de type {type_attendu.__name__}"
            )

    if config["seuil_echecs"] < 1:
        raise ValueError("'seuil_echecs' doit être supérieur ou égal à 1")

    return config


def analyser(evenements: list[dict], config: dict) -> dict:
    """Compte les échecs par utilisateur et par IP, et repère les IP suspectes.

    Une IP est suspecte si son nombre d'échecs est supérieur ou égal
    au seuil défini dans config.json (seuil_echecs).
    """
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


def ecrire_rapport(rapport: dict, chemin: str) -> None:
    """Écrit le rapport d'analyse dans un fichier JSON.

    Utilise json.dump() avec indent=2 pour un fichier lisible.
    Crée le dossier de sortie (output/) s'il n'existe pas encore.
    """
    Path(chemin).parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)


def main() -> None:
    """Point d'entrée : config -> lecture CSV -> analyse -> rapport JSON."""
    try:
        config = charger_config(str(BASE / "data" / "config.json"))
        evenements = lire_connexions(str(BASE / "data" / "connexions.csv"))
        rapport = analyser(evenements, config)
        ecrire_rapport(rapport, str(BASE / "output" / "rapport.json"))
        print("Rapport généré : output/rapport.json")
        print(f"IP suspectes : {rapport['ip_suspectes']}")
    except FileNotFoundError as e:
        print(f"Erreur : fichier introuvable ({e.filename})")
        sys.exit(1)
    except (KeyError, TypeError, ValueError) as e:
        # json.JSONDecodeError est une sous-classe de ValueError
        print(f"Erreur de configuration ou de données : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
