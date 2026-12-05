"""Partie de Luce : configuration, écriture du rapport, point d'entrée.

Les fonctions lire_connexions() et analyser() sont écrites par Fatimata
(partie_fatimata.py). Elles seront réunies dans analyse.py à l'assemblage.
"""
import json
import sys
from pathlib import Path

# Dossier racine du projet (le parent du dossier src/)
BASE = Path(__file__).resolve().parent.parent

# Clés obligatoires de config.json et type attendu pour chacune
CLES_CONFIG = {"seuil_echecs": int, "statut_echec": str}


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


def ecrire_rapport(rapport: dict, chemin: str) -> None:
    """Écrit le rapport d'analyse dans un fichier JSON.

    Utilise json.dump() avec indent=2 pour un fichier lisible.
    Crée le dossier de sortie (output/) s'il n'existe pas encore.
    """
    Path(chemin).parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(rapport, f, indent=2, ensure_ascii=False)


def main() -> None:
    """Point d'entrée : config -> lecture CSV -> analyse -> rapport JSON.

    Utilisable après la fusion avec la partie de Fatimata
    (lire_connexions et analyser doivent être dans le même fichier).
    """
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
    # Auto-test de ma partie (à remplacer par main() après la fusion)
    cfg = charger_config(str(BASE / "data" / "config.json"))
    print("Config chargée :", cfg)
    ecrire_rapport({"test": "ok"}, str(BASE / "output" / "test.json"))
    print("Rapport de test écrit : output/test.json")