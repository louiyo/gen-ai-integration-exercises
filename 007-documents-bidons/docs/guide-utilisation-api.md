# Guide d'utilisation de l'API NovaData

## Authentification

Tous les appels à l'API NovaData nécessitent une clé d'API transmise dans l'en-tête `X-API-Key`. Les clés sont générées depuis la console d'administration et peuvent être associées à des rôles (lecture seule, lecture-écriture, admin).

## Endpoints principaux

### Récupérer des données

```
GET /api/v2/datasets/{dataset_id}/data
```

Paramètres :
- `limit` : nombre de lignes (max 1000, défaut 100).
- `offset` : index de départ.
- `format` : `json` (défaut) ou `csv`.

### Créer un tableau de bord

```
POST /api/v2/dashboards
```

Corps de la requête (JSON) :
```json
{
  "name": "Mon tableau de bord",
  "description": "Description optionnelle",
  "widgets": []
}
```

### Déclencher une alerte

```
POST /api/v2/alerts
```

Corps de la requête :
```json
{
  "name": "Alerte seuil",
  "metric": "revenue.daily",
  "condition": "greater_than",
  "threshold": 10000,
  "channels": ["email", "slack"]
}
```

## Gestion des erreurs

L'API retourne des codes HTTP standard :
- `200 OK` : succès.
- `400 Bad Request` : paramètre invalide.
- `401 Unauthorized` : clé API manquante ou invalide.
- `404 Not Found` : ressource inexistante.
- `429 Too Many Requests` : quota dépassé.
- `500 Internal Server Error` : erreur serveur.

## Rate limiting

Le quota est de 1000 requêtes par minute pour les comptes Pro et 5000 pour les comptes Enterprise. En cas de dépassement, le header `Retry-After` indique le délai d'attente en secondes.
