# Exercice 7 — Implémenter un RAG très simple avec des documents bidons

Cet exercice vous fait construire un pipeline RAG minimal de bout en bout — chargement, découpage, indexation vectorielle sommaire et recherche par similarité — le tout sans framework ni base vectorielle externe. Le but est de comprendre chaque brique avant d'utiliser des solutions clé en main.

**Renvoi :** Les concepts généraux du RAG sont introduits dans `gen-ai--introduction`, section panorama RAG. Ici, on passe à l'implémentation.

## Prérequis

- Python 3.10+ installé.
- Modules standards uniquement : `math`, `json`, `os`, `glob`, `collections`, `re`.
- Aucune dépendance externe nécessaire (pas de sentence-transformers, pas de base vectorielle).
- Avoir compris le schéma générique du RAG : documents → chunks → embeddings → index → retrieval → prompt → réponse.

## Objectifs observables

- Charger des documents Markdown depuis un dossier et en extraire le contenu textuel.
- Découper chaque document en chunks de taille fixe avec recouvrement.
- Construire un index vectoriel minimal à partir de vecteurs TF-IDF maison.
- Réaliser une recherche par similarité cosine entre une requête et les chunks.
- Assembler un prompt contextuel à partir des chunks retrouvés.
- Exécuter une boucle RAG complète sur au moins une question.

## Critères de réussite

- Le chargement ignore correctement les fichiers non Markdown et gère les dossiers vides.
- Le découpage produit des chunks de taille approximativement égale avec le recouvrement demandé.
- L'index vectoriel est construit sans appels à des bibliothèques externes (uniquement `math` et `collections`).
- La recherche retourne les chunks les plus pertinents classés par score décroissant.
- Le prompt final contient explicitement les contextes et la question.
- Au moins une question métier (par exemple `"Combien de jours de congés payés par an ?"`) produit une réponse correcte à partir des documents.

## Livrables attendus

- Un script Python unique `mon_rag.py` contenant toutes les fonctions complétées.
- Les fonctions respectent exactement les signatures et structures de données données ci-dessous.
- Le script s'exécute sans erreur et produit une sortie visible (par exemple un affichage de la boucle RAG complète).
- Les documents bidons sont dans le dossier `007-documents-bidons/`.

## Données et structure de l'exercice

```
exercises/
├── 007-implementer-un-rag-tres-simple-avec-documents-bidons.md
└── 007-documents-bidons/
    ├── politique-conges.md
    ├── guide-produit.md
    ├── guide-utilisation-api.md
    ├── processus-securite.md
    ├── faq-technique.md
    └── processus-ramp-up.md
```

## Étapes ou consignes

### 1. Charger les documents

Écrivez la fonction `load_documents(dossier)` qui :

1. Liste tous les fichiers `.md` dans le dossier donné.
2. Lit chaque fichier et retourne une liste de dictionnaires avec :
   - `id` : nom du fichier sans extension.
   - `filename` : nom complet du fichier.
   - `content` : contenu texte brut du fichier.

```python
def load_documents(dossier: str) -> list[dict]:
    """Charge tous les fichiers .md d'un dossier.
    
    Retourne une liste de dict : {"id": str, "filename": str, "content": str}
    """
    # À compléter
```

### 2. Découper les documents en chunks

Écrivez la fonction `chunk_documents(docs, chunk_size, overlap)` qui découpe chaque document en morceaux de `chunk_size` mots avec un recouvrement de `overlap` mots entre chunks consécutifs.

```python
def chunk_documents(docs: list[dict], chunk_size: int = 100, overlap: int = 20) -> list[dict]:
    """Découpe les documents en chunks de taille fixe avec recouvrement.
    
    Retourne une liste de dict :
    {"chunk_id": str, "doc_id": str, "text": str, "words": list[str]}
    où chunk_id = "{doc_id}_chunk_{n}"
    """
    # À compléter
```

### 3. Construire un vocabulaire et un index TF-IDF maison

Écrivez trois fonctions :

```python
def build_vocabulary(chunks: list[dict]) -> dict[str, int]:
    """Construit un vocabulaire : mot -> index, à partir de tous les chunks.
    Mots convertis en minuscules, ponctuation retirée.
    """
    # À compléter

def compute_tf(words: list[str], vocab: dict[str, int]) -> list[float]:
    """Calcule le vecteur TF (term frequency) pour une liste de mots.
    Retourne un vecteur de taille len(vocab).
    """
    # À compléter

def compute_idf(chunks: list[dict], vocab: dict[str, int]) -> list[float]:
    """Calcule le vecteur IDF à partir de tous les chunks.
    IDF(t) = ln((1 + N) / (1 + df(t))) + 1  (formule scikit-learn smooth)
    où N = nombre de chunks, df(t) = nombre de chunks contenant t.
    """
    # À compléter
```

### 4. Indexer les chunks

Écrivez la fonction `build_index(chunks, vocab, idf)` qui calcule un vecteur TF-IDF pour chaque chunk.

```python
def build_index(chunks: list[dict], vocab: dict[str, int], idf: list[float]) -> list[dict]:
    """Ajoute un vecteur TF-IDF à chaque chunk.
    
    Modifie et retourne la liste des chunks avec une clé "vector" ajoutée.
    tfidf[t] = tf[t] * idf[t]
    """
    # À compléter
```

### 5. Rechercher par similarité cosine

Écrivez la fonction `cosine_similarity(a, b)` et `retrieve(query, chunks, vocab, idf, top_k)`.

```python
def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Calcule la similarité cosine entre deux vecteurs.
    Retourne 0.0 si l'un des vecteurs est nul.
    """
    # À compléter

def retrieve(query: str, chunks: list[dict], vocab: dict[str, int],
             idf: list[float], top_k: int = 3) -> list[dict]:
    """Retourne les top_k chunks les plus similaires à la requête.
    
    Chaque chunk retourné contient une clé "score" supplémentaire.
    """
    # À compléter
```

### 6. Construire un prompt contextuel

```python
def build_prompt(query: str, contexts: list[dict]) -> str:
    """Construit un prompt avec les contextes et la question.
    
    Format :
    Contexte :
    ---
    [texte du chunk 1]
    ---
    [texte du chunk 2]
    ...
    
    Question : [query]
    Réponse :
    """
    # À compléter
```

### 7. Boucle RAG complète

```python
def rag_pipeline(dossier_docs: str, question: str, top_k: int = 3) -> str:
    """Exécute le pipeline RAG complet.
    
    1. Charger les documents.
    2. Découper en chunks.
    3. Construire vocabulaire et IDF.
    4. Indexer les chunks.
    5. Rechercher les chunks pertinents.
    6. Construire le prompt.
    7. Retourner le prompt prêt à être envoyé à un LLM.
    """
    # À compléter
```

### 8. Tester le pipeline

Ajoutez un bloc `if __name__ == "__main__":` qui exécute le pipeline sur au moins deux questions.

Questions à tester (au moins deux) :

1. *"Combien de jours de congés payés les employés de NovaTech ont-ils par an ?"*
2. *"Comment faire si un tableau de bord ne se charge pas ?"*
3. *"Quelle est la procédure en cas d'incident de sécurité ?"*
4. *"Quels sont les prérequis techniques pour utiliser NovaData Platform ?"*

Pour chaque question, le script doit afficher :

```
=== Question : [question] ===
Contextes retrouvés (top_k) :
  1. [doc_id / chunk_id] — score: X.XX
  2. [doc_id / chunk_id] — score: X.XX
  3. [doc_id / chunk_id] — score: X.XX

Prompt généré :
---
[prompt complet]
---
```

> **Note** : Ce pipeline prépare le prompt pour un LLM, mais ne fait pas l'appel. L'exercice se concentre sur la chaîne **documents → retrieval**. L'appel effectif au modèle peut être ajouté comme extension facultative.

## Vérification minimale

À la fin de l'exercice, votre script doit produire des résultats exploitables :

| Question | Document source attendu | Score minimum attendu |
|----------|------------------------|----------------------|
| *Combien de jours de congés payés ?* | `politique-conges` | ≥ 0.05 |
| *Tableau de bord qui ne charge pas ?* | `faq-technique` | ≥ 0.05 |
| *Procédure incident sécurité ?* | `processus-securite` | ≥ 0.05 |

Ces seuils sont volontairement bas : avec un TF-IDF maison sur des documents courts, les scores restent modestes mais la pertinence du classement doit être claire.

## Extension facultative — Appel LLM réel

Si vous avez accès à un endpoint LLM (API managée ou Ollama en local), ajoutez une fonction `answer_with_llm(prompt)` qui envoie le prompt à un modèle et affiche la réponse générée. Comparez la réponse obtenue avec la réponse réelle présente dans les documents source.

```python
def answer_with_llm(prompt: str, api_url: str = None) -> str:
    """Optionnel : envoie le prompt à un LLM et retourne la réponse.
    
    Exemple avec une API compatible OpenAI :
    https://api.openai.com/v1/chat/completions
    ou avec Ollama (local) :
    http://localhost:11434/api/chat
    """
    # Cette fonction n'est pas évaluée — extension libre.
```

## Erreurs fréquentes

- **Tokenization trop naïve** : ne pas retirer la ponctuation fait que `"sécurité"` et `"sécurité."` sont traités comme deux mots distincts. Utiliser `re.findall(r'\w+', texte.lower())`.
- **Oublier le recouvrement** : sans overlap, une phrase contenant un mot-clé peut être coupée en deux et perdue. Ajouter l'overlap systématiquement.
- **Confondre TF et TF-IDF** : TF seul donne trop de poids aux mots fréquents. L'IDF est essentiel pour valoriser les termes rares et discriminants.
- **Vecteur de taille nulle** : si un chunk ne contient que des mots hors vocabulaire (car mal tokenisés), `cosine_similarity` plante. Toujours gérer le cas `norme == 0`.
- **Ne pas normaliser les casse** : `"Sécurité"` et `"sécurité"` doivent être identiques. Tout passer en minuscules dès la tokenization.
- **Prompt mal formé** : oublier de séparer clairement les contextes de la question brouille la distinction pour le LLM. Utiliser des séparateurs explicites (`---`).

----
