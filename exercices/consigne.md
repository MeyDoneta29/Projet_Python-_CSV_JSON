# Mini-exercice : compter les connexions échouées

**Durée : 7 minutes** | **Fichier fourni : `petit_connexions.csv`**

## Contexte
Un serveur enregistre chaque tentative de connexion dans un fichier CSV.
Colonnes : `timestamp`, `utilisateur`, `ip`, `statut` (SUCCESS ou FAILED).

## Objectif
Écrire un script Python qui affiche le **nombre d'événements FAILED**.

## Point de départ
```python
import csv

nb_failed = 0

with open("petit_connexions.csv", encoding="utf-8", newline="") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        # TODO : si le statut de la ligne vaut "FAILED", ajouter 1 au compteur
        ...

print("Nombre d'événements FAILED :", nb_failed)
```

## Indices
1. `csv.DictReader` donne chaque ligne sous forme de dictionnaire.
2. La colonne qui nous intéresse s'appelle `"statut"` : `ligne["statut"]`.
3. Une comparaison s'écrit avec `==`.

## Vérification
Votre script doit afficher un nombre. Comparez avec votre voisin(e).

## Bonus
Afficher le nombre d'échecs **par utilisateur** (indice : un dictionnaire).