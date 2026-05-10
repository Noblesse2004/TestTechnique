# Event Management API

API REST de gestion d'évènements et d'inscriptions, construite avec FastAPI et Python.

---

## Stack utilisée

- **Python 3.11+**
- **FastAPI** — framework web moderne et rapide
- **Pydantic v2** — validation des données
- **Uvicorn** — serveur ASGI
- **Pytest + HTTPX** — tests

Pas de base de données : les données sont stockées en mémoire (dict Python).

---

## Structure du projet

```
backend/
├── app/
│   ├── main.py               # Point d'entrée FastAPI
│   ├── routes/
│   │   ├── events.py         # Routes événements
│   │   └── registrations.py  # Route annulation inscription
│   ├── schemas/
│   │   ├── event.py          # Schemas Pydantic Event
│   │   └── registration.py   # Schemas Pydantic Registration
│   ├── services/
│   │   ├── event_service.py        # Logique métier événements
│   │   └── registration_service.py # Logique métier inscriptions
│   ├── storage/
│   │   └── store.py          # Store mémoire (dicts)
│   └── utils/
│       └── error_handlers.py # Gestionnaires d'erreurs globaux
├── requirements.txt
└── .gitignore
```

---

## Installation

```bash
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

---

## Lancement

```bash
uvicorn app.main:app --reload
```

L'API tourne sur : http://localhost:8000

---

## Swagger

Documentation interactive disponible sur :

```
http://localhost:8000/docs
```

---

## Endpoints

| Méthode | URL | Description |
|--------|-----|-------------|
| GET | /api/events | Liste des évènements |
| POST | /api/events | Créer un évènement |
| GET | /api/events/{id} | Récupérer un évènement |
| PUT | /api/events/{id} | Modifier un évènement |
| DELETE | /api/events/{id} | Supprimer un évènement |
| POST | /api/events/{id}/register | Inscrire un participant |
| GET | /api/events/{id}/registrations | Liste des participants |
| DELETE | /api/registrations/{id} | Annuler une inscription |

### Filtres disponibles sur GET /api/events

- `?search=mot` — recherche dans le titre et la description
- `?date=2025-06-15` — filtre par date (format YYYY-MM-DD)

---

## Exemples curl

**Créer un évènement :**
```bash
curl -X POST http://localhost:8000/api/events \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Conférence Tech Paris",
    "description": "Une conférence sur les nouvelles technos",
    "date": "2025-09-15T09:00:00",
    "location": "Paris, France",
    "capacity": 100
  }'
```

**Lister les évènements :**
```bash
curl http://localhost:8000/api/events
```

**Rechercher un évènement :**
```bash
curl "http://localhost:8000/api/events?search=tech"
```

**Inscrire un participant :**
```bash
curl -X POST http://localhost:8000/api/events/{id}/register \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Armand",
    "lastName": "Ouedraogo",
    "email": "ouedraogoarmand41@gmail.com"
  }'
```

**Annuler une inscription :**
```bash
curl -X DELETE http://localhost:8000/api/registrations/{id}
```

---

## Codes HTTP

| Code | Signification |
|------|--------------|
| 200 | Succès |
| 201 | Création réussie |
| 400 | Erreur de validation |
| 404 | Ressource introuvable |
| 409 | Email déjà inscrit |
| 422 | Évènement complet |

---

## Lancer les tests

```bash
cd backend
pytest tests/ -v
```

---

## Collection Postman

Une collection Postman complète est disponible dans le dossier `postman/`.

**Importer dans Postman :**
1. Ouvrir Postman
2. Cliquer sur **Import**
3. Sélectionner `postman/event-management-api.postman_collection.json`
4. Importer aussi `postman/environment.json` pour l'environnement local

---

## Choix techniques

- **Store mémoire** : simple dict Python, suffisant pour un test technique, facile à remplacer par une vraie DB
- **Pydantic v2** : validation automatique des données entrantes, erreurs claires
- **Services séparés** : la logique métier est isolée des routes pour garder le code lisible
- **Pas de classes/ORM** : on reste sur des dicts simples, plus facile à expliquer

---

## Limites du projet

- Les données sont perdues au redémarrage du serveur (pas de persistance)
- Pas d'authentification
- Pas de pagination sur les listes
- Pas de base de données

---

## Améliorations possibles

- Ajouter une base de données (PostgreSQL + SQLAlchemy)
- Ajouter une authentification JWT
- Ajouter de la pagination
- Ajouter des logs structurés
- Déployer avec Docker
