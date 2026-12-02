FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Atelier 6 : on installe le package logiai au lieu de copier le dossier source.
# Les dépendances viennent déjà de requirements.txt (versions exactes) -> --no-deps.
COPY pyproject.toml /tmp/build/
COPY logiai/ /tmp/build/logiai/
RUN pip install --no-cache-dir --no-deps /tmp/build && rm -rf /tmp/build

COPY models/ ./models/

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "logiai.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
