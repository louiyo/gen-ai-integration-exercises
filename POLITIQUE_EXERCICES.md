# Politique des exercices — Notebooks TP

Document de référence pour la création et la maintenance des notebooks de TP dans `gen-ai--tech-integration/exercises/`. Cette politique couvre **uniquement les notebooks** (pas les exercices markdown standalone).

---

## 1. Structure des dossiers

```
exercises/
├── POLITIQUE_EXERCICES.md          ← ce fichier
├── notebooks/                      ← énoncés (notebooks apprenants)
│   ├── requirements.txt            ← dépendances communes
│   ├── api_calls.py                ← utilitaire fourni (à partir du module 3)
│   ├── tp-module-2-premiers-appels-api.ipynb
│   ├── tp-module-4-generation-structuree.ipynb
│   └── tp-module-5-pipeline-rag.ipynb
└── notebook_corrected/             ← corrigés
    ├── tp-module-2-corrige.ipynb
    ├── tp-module-4-corrige.ipynb
    └── tp-module-5-corrige.ipynb
```

### Conventions de nommage (figées)

| Élément | Pattern | Exemple |
|---------|---------|---------|
| Énoncé notebook | `tp-module-{N}-{slug-descriptif}.ipynb` | `tp-module-2-premiers-appels-api.ipynb` |
| Corrigé notebook | `tp-module-{N}-corrige.ipynb` | `tp-module-2-corrige.ipynb` |
| Dossier énoncés | `notebooks/` | — |
| Dossier corrigés | `notebook_corrected/` | — |

Le slug dans le nom de l'énoncé doit être cohérent avec le titre du module de slides correspondant.

---

## 2. Format et durée

### Durée cible

**45 minutes** par TP. C'est une contrainte dure qui détermine le nombre d'étapes.

### Nombre d'étapes : 3 à 4 maximum

Les notebooks actuels ont trop d'étapes (5). Un TP de 45 minutes doit comporter **3 à 4 étapes** maximum, progression incluse :

| Étape | Rôle | Durée indicative |
|-------|------|-----------------|
| Setup | Fournir le code de base, vérifier l'environnement | ~5 min |
| Étape 1 | Premier concept à manipuler, squelette à compléter | ~12-15 min |
| Étape 2 | Concept complémentaire ou approfondissement | ~12-15 min |
| Étape 3 | Intégration / synthèse (optionnel) | ~10 min |

**Règle : si une étape ne tient pas en 12-15 min, la scinder en deux sous-étapes ou la simplifier.**

### Ce qu'une étape contient

Chaque étape suit ce patron :

1. **Cellule markdown** : objectif (1-2 lignes), contexte/pourquoi, consignes numérotées.
2. **Cellule code** : squelette avec `# TODO` et `pass  # <-- REMPLACER`, commentaires-guides.
3. **Cellule code de test** : code de vérification (commenté ou non), que l'apprenant décommente.
4. **Cellule markdown** : 2-3 questions de réflexion (pas de code, de la compréhension).

---

## 3. Provider et environnement

### Provider actuel : OpenRouter

Tous les notebooks utilisent **OpenRouter** comme provider unifié (accès à 200+ modèles via une API compatible OpenAI). Cela peut changer à l'avenir — la politique sera mise à jour le cas échéant.

- **Endpoint chat** : `https://openrouter.ai/api/v1/chat/completions`
- **Endpoint embeddings** : `https://openrouter.ai/api/v1/embeddings`
- **Clé API** : variable d'environnement `OPENROUTER_API_KEY` dans un fichier `.env`
- **Modèle par défaut** : `openai/gpt-4.1-mini` (adapter selon le contexte du module)

### Pattern de progression : du from-scratch à l'utilitaire

| Module | Approche |
|--------|----------|
| **Module 2** | L'apprenant **code from scratch** chaque brique (chargement de clé, appel HTTP, parsing, streaming). Pas d'utilitaire fourni. |
| **Module 3+** | L'utilitaire `api_calls.py` est **fourni complet** et importé. L'apprenant se concentre sur le concept du module, pas sur la plomberie. |

**Règle : on ne fait coder la plomberie HTTP qu'une seule fois (module 2). Ensuite, on fournit.**

### `api_calls.py` — utilitaire de référence

- Situé dans `notebooks/api_calls.py`.
- Fourni **complet** — l'apprenant n'y touche pas.
- Supporte multi-provider (OpenAI, OpenRouter, générique compatible OpenAI).
- Expose : `call_api_sync_requests()`, `call_api_sync_sdk()`, `call_api_async_sdk()`, `call_api_stream()`, `make_messages()`, `compute_cost()`.
- Chaque notebook à partir du module 3 commence par importer et tester `api_calls.py`.

---

## 4. Structure interne d'un notebook

### En-tête obligatoire

Chaque notebook commence par une cellule markdown contenant :

```markdown
# TP Module {N} — {Titre descriptif}

> **Formation :** GenAI Tech Integration  
> **Durée indicative :** 45 minutes  
> **Prérequis :** {Python 3.10+, clé API, modules précédents si applicable}  
> **Provider :** OpenRouter  
> **Module slides :** `{chemin vers le dossier slides correspondant}`
```

### Section Objectifs

Liste numérotée de **3 à 5 objectifs** concrets, formulés au présent ou futur simple :

```markdown
## Objectifs

À l'issue de ce TP, vous saurez :

1. **Verbe d'action** + concept ciblé
2. ...
3. ...
```

### Section Fil rouge (recommandée)

Un cas d'usage métier simple qui traverse tout le TP. Exemples observés :
- Module 4 : classifieur de tickets support IT
- Module 5 : assistant support sur corpus interne

Le fil rouge donne cohérence et ancrage métier.

### Étapes

Voir section 2 ci-dessus. Chaque étape est séparée par un titre `## Étape N — {Titre} (~{durée} min)`.

### Section de clôture

Chaque notebook se termine par :

1. **Questions de bilan** (2-3 questions de réflexion globale).
2. **Tableau d'auto-évaluation** des compétences acquises (format case à cocher).
3. **Extensions** (si terminé en avance) — 2-3 pistes courtes, non évaluées.

---

## 5. Règles de rédaction du code

### Squelettes à compléter

- Marquer chaque passage à compléter par `# TODO :` suivi d'une description courte.
- Laisser `pass  # <-- REMPLACER` ou `None  # <-- REMPLACER` comme placeholder.
- Fournir les **signatures de fonction complètes** avec docstring et types.
- Fournir les **tests** (commentés si nécessaire) — l'apprenant les décommente après avoir codé.

### Code fourni (non modifiable)

- Précéder la cellule d'un commentaire : `# ============================================================` et `# Étape 0 — Setup (fourni, ne pas modifier)`.
- Le code fourni doit être testé et fonctionnel.

### Style

- Noms de fonctions et variables en **français** (`charger_cle_api`, `appeler_openrouter`).
- Docstrings en français avec description, Args, Returns.
- Types Python natifs (`list[dict]`, `str | None`).
- Pas de logique cachée : chaque TODO correspond à un concept que l'étape enseigne.

---

## 6. Corrigés

### Convention

- Un corrigé par notebook, dans `notebook_corrected/`.
- Nom : `tp-module-{N}-corrige.ipynb`.
- Tous les `TODO` et `pass` sont remplacés par le code fonctionnel.
- Les tests sont décommentés et exécutables.
- Les questions de réflexion peuvent rester sans réponse (elles sont discutées en session).

### Contenu

Le corrigé est la **version exécutable complète** du notebook énoncé :
- Même structure d'étapes.
- Même fil rouge.
- Code de production concis mais lisible (pas d'optimisation prématurée).
- Commentaires uniquement là où la logique n'est pas évidente.

---

## 7. Dépendances

Le fichier `notebooks/requirements.txt` est **commun à tous les notebooks** et cumulatif. Ajouter les dépendances d'un nouveau module sans supprimer celles des précédents.

Structure actuelle :

| Package | Modules concernés |
|---------|-------------------|
| `requests` | Module 2 (appels HTTP bas niveau) |
| `python-dotenv` | Tous (chargement `.env`) |
| `openai` | Module 3+ (SDK, via `api_calls.py`) |
| `sqlite-vec` | Module 5 (index vectoriel) |
| `numpy` | Module 5 (calcul vectoriel) |

---

## 8. Anti-patterns à éviter

| Anti-pattern | Correction |
|--------------|------------|
| Plus de 4 étapes dans un TP de 45 min | Fusionner ou supprimer |
| Réexpliquer un concept déjà défini dans les slides | Renvoi vers le module slides, pas de redéfinition |
| Faire coder la plomberie HTTP après le module 2 | Utiliser `api_calls.py` |
| TODO sans indication de ce qu'il faut faire | Toujours commenter le `# TODO :` |
| Tests non fournis (l'apprenant doit inventer le test) | Fournir le test, l'apprenant le décommente |
| Corrigé avec une structure différente de l'énoncé | Même étapes, même fil rouge |
| Utiliser un provider autre qu'OpenRouter sans mise à jour de la politique | Documenter le changement ici d'abord |
| Notebook sans section auto-évaluation | Ajouter le tableau de clôture |

---

## 9. Checklist de création d'un nouveau notebook

- [ ] Nom : `tp-module-{N}-{slug}.ipynb` dans `notebooks/`
- [ ] En-tête avec formation, durée, prérequis, provider, module slides
- [ ] 3-5 objectifs concrets
- [ ] Fil rouge métier défini
- [ ] 3-4 étapes maximum, chacune ~12-15 min
- [ ] Setup fourni (code fonctionnel, non modifiable)
- [ ] Chaque TODO commenté avec indication claire
- [ ] Tests fournis (commentés si nécessaire)
- [ ] Questions de réflexion après chaque étape
- [ ] Section de clôture : questions de bilan + auto-évaluation + extensions
- [ ] Corrigé créé dans `notebook_corrected/tp-module-{N}-corrige.ipynb`
- [ ] `requirements.txt` mis à jour si nouvelle dépendance
- [ ] Provider : OpenRouter (ou mise à jour de cette politique si changement)
