# Exercice 2 - Résumer un texte en zero-shot puis few-shot

## Prérequis

- Connaître la différence entre zero-shot et few-shot.
- Savoir évaluer une sortie selon une grille simple.

## Objectifs observables

- Comparer une instruction sans exemple et une instruction avec exemple.
- Vérifier si l'ajout d'un exemple stabilise réellement le comportement.
- Justifier le choix final par une observation reproductible.

## Critères de réussite

- Les deux variantes portent sur le même texte et le même objectif.
- La comparaison utilise une grille explicite.
- La conclusion distingue clairement gain réel et simple préférence de style.

## Livrables attendus

- Un prompt zero-shot.
- Un prompt few-shot.
- Un tableau de comparaison sur plusieurs cas.
- Une conclusion courte sur le choix retenu.

## Sections associées

- Few-shot vs zero-shot.
- Calibration sur évals, pas sur l'intuition.

## Étapes ou consignes

1. Sélectionnez un court texte ou un article de quelques paragraphes.
2. Rédigez un prompt zero-shot demandant un résumé en 3 points pour un public non expert.
3. Rédigez un prompt few-shot montrant un exemple du format ou du niveau de vulgarisation attendu.
4. Exécutez les deux variantes sur le même jeu de textes.
5. Comparez les sorties selon la fidélité, la concision, le respect du format et la gestion de l'incertitude.
6. Si possible, rejouez les deux variantes sur un second provider ou runtime pour observer la transférabilité.

Grille minimale suggérée :

| Cas | Variante | Fidélité | Format | Lisibilité | Prudence |
| --- | --- | --- | --- | --- | --- |
| 1 | zero-shot | 1 à 3 | 1 à 3 | 1 à 3 | 1 à 3 |
| 1 | few-shot | 1 à 3 | 1 à 3 | 1 à 3 | 1 à 3 |

## Erreurs fréquentes

- Ajouter un exemple trop long ou trop spécifique.
- Juger la qualité sur un seul texte flatteur.
- Conclure que le few-shot est meilleur sans mesurer son surcoût.

## Limites et risques connus

- Un exemple peut sur-ajuster le modèle à une forme trop étroite.
- Le few-shot peut améliorer le format sans améliorer le fond.
- Certains écarts viennent du provider plutôt que de la technique elle-même.

## Évaluation

- Jeu de cas : au moins 3 textes de nature comparable.
- Résultat attendu : un résumé fidèle, court et stable d'un cas à l'autre.
- Règle de validation : la variante retenue doit obtenir de meilleurs résultats sur au moins 2 dimensions de la grille ou offrir un compromis coût/qualité justifié.
- Limite de reproductibilité : la stabilité peut varier selon les paramètres et le modèle.

## Qualité / sécurité / conformité / coûts

- Qualité : utiliser une grille avec fidélité, lisibilité, format et prudence.
- Sécurité : ne pas injecter d'informations sensibles dans les textes de test.
- Conformité : versionner les deux prompts testés ou conserver leur texte exact.
- Coûts : noter l'effet de l'exemple sur la longueur totale du prompt et sur la latence perçue.
