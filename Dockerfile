# === BUILD STAGE ===
FROM python:3.14-slim AS builder

WORKDIR /app

# Installe uv via le script officiel
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copie uniquement les fichiers nécessaires pour la résolution des dépendances
COPY pyproject.toml uv.lock ./

# Crée l'environnement virtuel et installe les dépendances
ENV UV_PROJECT_ENVIRONMENT=/app/.venv
RUN uv sync --frozen --no-install-project

# Copie le code source du projet
COPY src/ ./src/
COPY bot/ ./bot/

# === RUNTIME STAGE ===
FROM python:3.14-slim

WORKDIR /app

# Installe uv via le script officiel (nécessaire pour la CMD)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Hérite les dépendances du builder
COPY --from=builder /app/.venv /app/.venv

# Ajoute le venv au PATH
ENV PATH="/app/.venv/bin:/usr/local/bin:$PATH"

# Variables d'environnement
ENV PYTHONUNBUFFERED=1

# Copie les fichiers de l'application
COPY --from=builder /app/src ./src
COPY --from=builder /app/bot ./bot

# Expose le port si nécessaire (pour healthcheck par exemple)
EXPOSE 8080

# Commande de démarrage du bot
CMD ["python", "-m", "bot"]
