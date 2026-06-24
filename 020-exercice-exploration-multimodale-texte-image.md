# Exercice : exploration multimodale texte + image

----

## Prérequis

- Structure générale d'un appel de chat moderne.
- Distinction entre instruction, données et format de sortie.
- Lecture préalable de `Structurer des messages multi-parts et multimodaux`.

----

## Objectifs observables

- Construire une requête avec texte de contexte et image.
- Comparer un cas texte seul puis texte + image.
- Comparer, si utile, `top_p=0.3` puis `top_p=0.8`.
- Produire une sortie bornée.
- Vérifier si l'image apporte une information utile.

----

## Critères de réussite

- Requête avec texte, image et sortie attendue clairement séparés.
- Comparaison entre profils de paramétrage lisible et justifiée.
- Rendu final avec au moins une corrélation observée.
- Rendu final avec au moins une incertitude restante.

----

## Livrables attendus

- Message multi-part minimal documenté.
- Point de comparaison texte seul sur le même cas.
- Deux exécutions comparables, par exemple `top_p=0.3` puis `top_p=0.8`.
- Tableau `observation -> signal utile -> doute restant`.
- Note courte sur coût, portabilité et gouvernance du cas.
- Variante `provider managé`.
- Variante `locale ou self-hosted`.
- Même contrat d'entrée pour les deux variantes.

----

## Sections associées

- Messages multi-parts et contenus mixtes.
- Différences de format entre providers.
- Paramètres de sélection et de génération.
- Multimodalité, efficience et gouvernance.

----

## Étapes - préparer le cas

- Préparer un texte court.
- Sujet possible : évolution d'un indicateur métier ou environnemental.
- Associer une image simple.
- Format possible : graphique, carte ou capture annotée.
- Exécuter d'abord une version texte seul.
- Utiliser ce résultat comme baseline de comparaison.

----

## Étapes - construire la requête

- Construire une requête multi-part.
- Demander explicitement :
  - les points clés du texte ;
  - ce que l'image confirme, nuance ou contredit ;
  - une réponse finale bornée en trois observations maximum.
- Décrire le payload minimal.
- Inclure instruction, texte, image, format de sortie attendu.
- Inclure aussi une règle d'incertitude.
- Exécuter une première variante avec `top_p` plus resserré.
- Si le backend le justifie, exécuter une seconde variante avec `top_p` plus large.

----

## Exemple - payload minimal

- Payload minimal suggéré.

```json
{
  "instruction": "Comparer le texte et l'image fournis.",
  "texte": "...",
  "image": "url-ou-contenu-inline-selon-backend",
  "sortie_attendue": "observations bornees + incertitudes"
}
```

----

## Exemple - format de sortie

- Format de sortie minimal suggéré.

```json
{
  "points_cles": ["..."],
  "correlations": ["..."],
  "incertitudes": ["..."]
}
```

----

## Étapes - comparer les résultats

- Comparer texte seul vs texte + image.
- Comparer stabilité et prudence.
- Comparer diversité de formulation.
- Comparer clarté de la corrélation texte-image.
- Décider si l'image était réellement nécessaire.
- Décider si un traitement textuel suffisait.

----

## Traces minimales attendues

- Identifiant du cas.
- Type de payload utilisé.
- Taille ou nature de la pièce image.
- Latence apparente.
- Coût estimé ou volume relatif de tokens.
- Motif indiquant si l'image a apporté un gain observable.

----

## Erreurs fréquentes

- Demander une synthèse libre sans borner la sortie.
- Comparer `top_p` et l'image en même temps.
- Modifier plusieurs variables sans garder le reste constant.
- Utiliser une image trop riche pour un premier essai.
- Oublier de noter si l'information utile vient du texte.
- Oublier de noter si l'information utile vient de l'image.
- Oublier de noter si l'information utile vient des deux.

----

## Limites et risques connus

- Certains backends exposent différemment le support image.
- La qualité de lecture dépend fortement du modèle.
- La qualité de lecture dépend aussi du format.
- Un faible gain de qualité peut coûter beaucoup plus cher.
- Une chaîne explicite de parsing ou d'extraction peut suffire.
- L'écart entre `top_p` bas et `top_p` haut reste souvent secondaire.
- La qualité du payload et du modèle pèse souvent davantage.

----

## Évaluation

- Jeu de cas : au moins 3 paires texte + image de complexité comparable.
- Résultat attendu : sortie bornée, lisible et prudente sur chaque cas.
- Règle de validation : sur au moins 2 cas sur 3, justification correcte de l'utilité réelle de l'image.
- Limite de reproductibilité : la formulation exacte peut varier selon le backend.
- Limite de reproductibilité : la formulation exacte peut varier selon la politique d'échantillonnage.

----

## Sandbox locale

- Identique : structure du message.
- Identique : comparaison des sorties.
- A renforcer : lisibilité du payload.
- A renforcer : choix d'une image simple.

----

## Intégration

- Identique : même sortie bornée.
- Identique : même logique d'analyse.
- A renforcer : validation des formats.
- A renforcer : journalisation des pièces.
- A renforcer : profils d'appel.

----

## Proche production

- Identique : même compétence de comparaison multimodale.
- A renforcer : suivi des coûts.
- A renforcer : contrôle des flux sensibles.
- A renforcer : politique de rétention.

----

## Variantes techniques minimales

| Variante | Approche |
|----------|----------|
| **Provider managé** | Envoi direct texte + image, mapping backend, contrôle des tailles |
| **Locale / self-hosted** | Pipeline : parsing/OCR → validation → modèle local |

> **Même sortie finale** et **même règle d'incertitude** pour les deux variantes.

----

## Qualité / sécurité / conformité / coûts

- Qualité : vérifier que l'image apporte un signal utile.
- Qualité : éviter un simple effet de démonstration.
- Sécurité : exclure les images sensibles.
- Sécurité : exclure les documents avec données personnelles réelles.
- Conformité : documenter les pièces transmises.
- Conformité : documenter le cadre de conservation.
- Coûts : comparer le surcoût multimodal au gain réellement observé.

----