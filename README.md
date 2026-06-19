# Todo App — Docker Compose

Application web de gestion de tâches containerisée avec Docker Compose.

## Architecture

```
Navigateur
    |
    | http://localhost:8080
    v
Frontend (nginx:alpine)
    |
    | http://localhost:5000
    v
Backend API (FastAPI / Python)
    |
    | PostgreSQL
    v
Base de données (postgres:16)
```

| Service  | Rôle                              | Port         |
|----------|-----------------------------------|--------------|
| frontend | Interface web (nginx)             | 8080         |
| backend  | API REST (FastAPI)                | 5000         |
| db       | Base de données PostgreSQL        | non exposé   |
| adminer  | Interface admin de la DB (bonus)  | 8081         |

## Structure du projet

```
todo-compose-app/
├── compose.yaml
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   └── app.js
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    └── main.py
```

## Prérequis

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installé et démarré

## Lancer l'application

```bash
docker compose up -d
```

## Accès

- **Frontend** → http://localhost:8080
- **Backend API** → http://localhost:5000/tasks
- **Adminer** → http://localhost:8081

### Connexion Adminer

| Champ        | Valeur        |
|--------------|---------------|
| Système      | PostgreSQL    |
| Serveur      | db            |
| Utilisateur  | todo_user     |
| Mot de passe | todo_password |
| Base         | todo_db       |

## Commandes utiles

```bash
# Vérifier l'état des services
docker compose ps

# Voir les logs
docker compose logs backend
docker compose logs db

# Tester l'API
curl http://localhost:5000/tasks
curl -X POST http://localhost:5000/tasks -H "Content-Type: application/json" -d '{"title":"Ma tâche"}'

# Arrêter l'application (données conservées)
docker compose down

# Arrêter et supprimer les volumes (données supprimées)
docker compose down -v
```

## Réseaux Docker

Deux réseaux sont utilisés pour isoler les services :

- **frontend-network** : connecte le frontend et le backend
- **backend-network** : connecte le backend et la base de données

Le frontend ne peut pas accéder directement à la base de données, ce qui renforce la sécurité de l'application. Seul le backend fait le lien entre les deux réseaux.

## Persistance des données

Les données PostgreSQL sont stockées dans un volume nommé `postgres_data`. Elles survivent à un `docker compose down` et sont restaurées au prochain `docker compose up -d`.
