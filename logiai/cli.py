"""Commande logiai-predict : prédit le retard d'une livraison décrite en JSON."""

import argparse
import json
import sys
from pathlib import Path

from logiai.config import ALERT_THRESHOLD
from logiai.predict import Predictor


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="logiai-predict")
    parser.add_argument("fichier", help="fichier JSON d'une livraison")
    args = parser.parse_args(argv)

    chemin = Path(args.fichier)
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}", file=sys.stderr)
        return 1

    livraison = json.loads(chemin.read_text(encoding="utf-8"))

    # Probabilité de retard calculée par le modèle sauvegardé
    try:
        predictor = Predictor()
    except FileNotFoundError as e:
        print(f"Modèle introuvable : {e.filename}", file=sys.stderr)
        print("Définissez LOGIAI_HOME vers le dossier du projet.", file=sys.stderr)
        return 2
    proba = predictor.predict(livraison)["probabilite_retard"]

    # Affichage : « Probabilité de retard : 87 % (ALERTE) »
    pourcentage = round(proba * 100)
    if proba >= ALERT_THRESHOLD:
        print(f"Probabilité de retard : {pourcentage} % (ALERTE)")
    else:
        print(f"Probabilité de retard : {pourcentage} % (pas d'alerte)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
