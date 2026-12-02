# ADR 005 — Packaging de LogiAI

- **Statut :** accepté, Atelier 6
- **Contexte :** LogiAI ne s'importait que depuis son dossier ; il devient un package installable (`pyproject.toml`, wheel, commande `logiai-predict`).

**Décision 1 — `>=` dans `pyproject.toml`, `==` dans `requirements.txt`.** `pyproject.toml` décrit une *bibliothèque* : des bornes larges (`pandas>=2.0`) la laissent cohabiter avec les autres paquets du collègue. Des `==` y provoqueraient des conflits d'installation impossibles à résoudre. `requirements.txt` décrit un *déploiement* (l'image Docker) : il doit être reproductible à l'identique. Avec des `>=` seulement, deux builds à une semaine d'écart n'installeraient pas les mêmes versions (risque d'`InconsistentVersionWarning` avec scikit-learn).

**Décision 2 — Le modèle reste à côté du package (`models/`), il n'est pas dans le wheel.** Le wheel contient le code ; le modèle est une donnée produite par `python -m logiai.train`, qui change à chaque réentraînement et que l'on localise via `LOGIAI_HOME`. Mettre le modèle dans le package obligerait à publier une nouvelle version du code à chaque réentraînement et alourdirait le wheel. En contrepartie, on perd le « tout-en-un » : il faut livrer `models/` avec le wheel (ou le monter dans le conteneur).
