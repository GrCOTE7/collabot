# Installation de CollaBot en local

## Prérequis

- [Git](https://git-scm.com/)
- [Python 3.14+](https://www.python.org/downloads/)
- [uv](https://github.com/astral-sh/uv) (gestionnaire de paquets et d'env)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (optionnel, pour exécuter le bot dans un conteneur)

---

## 1. Cloner le projet (En utilisant l'URL de ton fork)

```powershell
git clone https://github.com/ton-user/collabot.git
cd collabot
```

---

## 2. Configurer les variables d'environnement

Copie le fichier `.env.example` en `.env`

```powershell
copy .env.example .env
```

### Fichier `.env`

Ouvre `.env` et complète au minimum ton **token Discord** (Voir ci-dessous si besoin)

```env
# Token du bot (obligatoire)
DISCORD_TOKEN=ton_token_discord_ici

# (Optionnel, dev) ID d'un serveur de test
# Les commandes synchronisées y apparaissent instantanément.
# Vide = synchronisation globale (production, multicommunauté).
DISCORD_GUILD_ID=
```

### Obtenir un token Discord

1. Rend-toi sur le [Discord Developer Portal](https://discord.com/developers/applications)
2. Crée une nouvelle application (ou sélectionne-la)
3. Va dans **Bot** > **Reset Token** et copie le token généré
4. Dans **OAuth2 > URL Generator**, coche `bot` et `applications.commands`, sélectionne les permissions nécessaires, puis copie l'URL générée pour inviter le bot sur ton serveur

---

## 3. Lancer le bot

### Option A — En local (Windows)

```powershell
uv sync # Uniquement la première fois
uv run py app.py
# ou
uv run python -m bot
```

`uv sync` installe les dépendances dans un virtual environment isolé. La première exécution peut prendre quelques secondes.

### Option B — Avec Docker installé et lancé

```powershell
docker compose up -d --build
```

- `--build` force la reconstruction de l'image (la première fois uniquement).
- `-d` exécute le conteneur en mode détaché (background).

**Voir les logs du bot :**

```powershell
docker compose logs -f
# ou
docker logs -f collabot
```

Le `-f` suit les logs en temps réel. Appuie sur `Ctrl+C` pour te détacher.

---

## 4. Tester le bot sur Discord

Une fois le bot démarré (en local ou via Docker), connecte-toi à ton serveur Discord et teste les commandes disponibles :

| Commande | Description      | Exemple           |
| -------- | ---------------- | ----------------- |
| `/pong`  | Répond "ping"    | `/pong` → _ping_  |
| `/hi`    | Répond "Salut !" | `/hi` → _Salut !_ |

### Fonctionnalités du bot

- **Réponse à la mention** — Le bot répond automatiquement lorsqu'il est mentionné dans un canal.
- **Message de bienvenue** — Lorsqu'un nouveau membre rejoint le serveur, un message est envoyé automatiquement dans le canal `#bienvenue` (si ce canal existe) - Merci [@Mr_Le_Mal](https://discord.com/channels/1426641527748169833/1573699966277394482/1584959783427903529).

---

## Arrêter le bot

### En local

Appuie sur `Ctrl+C` dans le terminal où le bot tourne.

### Avec Docker

```powershell
docker compose down
```

---

## Dépannage

| Problème                                            | Solution                                                                                                                                                                                    |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Erreur `DISCORD_TOKEN manquant`                     | Vérifie que `.env` existe, est au même niveau que `pyproject.toml`, et contient une valeur non vide pour `DISCORD_TOKEN`.                                                                   |
| Les commandes `/pong` ou `/hi` ne sont pas visibles | Si tu as renseigné `DISCORD_GUILD_ID`, les commandes ont été synchronisées uniquement sur ce serveur. Vide la variable pour une synchronisation globale (plus lente, mais multicommunauté). |
| Le conteneur redémarre en boucle                    | Vérifie les logs avec `docker compose logs` — l'erreur la plus courante est un token Discord invalide.                                                                                      |

