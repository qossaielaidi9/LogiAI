# Étude de conception — LogiAI

## Besoin

_À rédiger._

## Données

_À rédiger._

## Modèle et métriques

_À rédiger._

## Critères d'acceptation

_À rédiger._

## Cycle de vie

_À rédiger._

## Architecture

```text
                 ┌──────────────────────────── Poste de développement ─────────────────────────────┐
                 │                                                                                 │
  data/livraisons.csv ──► python -m logiai.train ──► models/model.joblib + model_info.json         │
   (logiai.dataset)                                         │                                      │
                 │                                          │ lu au démarrage (LOGIAI_HOME)        │
                 │      ┌───────────────── package logiai (wheel / pip install -e .) ─────────┐    │
                 │      │  config.py   dataset.py   train.py   predict.py (Predictor)         │    │
                 │      │  cli.py ──► commande `logiai-predict livraison.json`                │    │
                 │      │  api/ (FastAPI : /health, /v1/predict, /v1/model-info, clé API)      │    │
                 │      └─────────────────────────────────────────────────────────────────────┘    │
                 └─────────────────────────────────────────────────────────────────────────────────┘

  ┌──────────────────────────────── Docker Compose ─────────────────────────────────┐
  │                                                                                 │
  │  conteneur nginx (port 8080)                 conteneur api (python:3.12-slim)   │
  │  ├─ sert web/index.html          /api/ ───►  ├─ requirements.txt (versions ==)  │
  │  └─ relaie /api/v1/predict                   ├─ logiai installé (site-packages) │
  │                                              ├─ /app/models (modèle)            │
  │                                              ├─ .env (LOGIAI_API_KEY, ADMIN)    │
  │                                              └─ uvicorn logiai.api.main:app     │
  └─────────────────────────────────────────────────────────────────────────────────┘
          ▲                                                   ▲
          │ navigateur (page web, X-API-Key)                   │ curl / autres clients
```

- **Données → modèle :** `logiai.dataset` génère `data/livraisons.csv`, `logiai.train` produit `models/model.joblib` et `models/model_info.json` (version, seuil, métriques).
- **Package `logiai` :** tout le code est installable (`pyproject.toml`). Le modèle et les données **ne sont pas** dans le wheel : `config.py` les trouve dans `LOGIAI_HOME` (dossier courant par défaut). Voir ADR 005.
- **Deux façons d'utiliser le même `Predictor` :** la commande `logiai-predict` (sans réseau, sans clé, sans validation Pydantic) et l'API FastAPI (clé `X-API-Key`, validation 422, CORS).
- **Conteneurs :** l'image `api` installe le package avec `pip install --no-deps` (les dépendances viennent de `requirements.txt`) ; `/app` ne contient plus que `models/`. Nginx sert la page et relaie `/api/` vers l'API, ce qui évite les problèmes CORS (même origine).

## Choix technologiques

_À rédiger._

## Risques et éthique

_À rédiger._

## Limites

_À rédiger._
