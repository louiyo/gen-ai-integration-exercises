# Exercice 3 - Comparer un même prompt sur deux providers

> Exercice avancé : à réaliser après maîtrise des exercices 1 et 2.

## Prérequis

- Savoir exécuter un prompt sur au moins deux providers, plateformes ou runtimes distincts.
- Connaître les notions de format attendu et de jeu de cas.

## Objectifs observables

- Vérifier la transférabilité d'un prompt entre deux environnements d'exécution.
- Mesurer les écarts de qualité, de stabilité et de coût.
- Produire une recommandation argumentée fondée sur des observations comparables.

## Critères de réussite

- Le même prompt est exécuté sur deux environnements comparables.
- Le jeu de cas reste identique entre les deux exécutions.
- La recommandation finale explicite les compromis observés.

## Livrables attendus

- Le prompt retenu.
- Un tableau de comparaison entre deux providers ou runtimes.
- Une conclusion sur la portabilité réelle du prompt.

## Sections associées

- Clarté, spécificité, exemples positifs et négatifs.
- Calibration sur évals, pas sur l'intuition.
- Tester des variantes de prompt.
- Détecter et prévenir les régressions au changement de modèle.

## Étapes ou consignes

1. Choisissez une tâche simple mais structurée : résumé, extraction légère ou reformulation contrainte.
2. Rédigez un prompt avec tâche explicite, contexte minimal et format attendu.
3. Exécutez-le sur un premier provider ou runtime.
4. Exécutez exactement le même prompt sur un second provider ou runtime.
5. Comparez les résultats selon la qualité, la stabilité du format, la gestion de l'incertitude, la latence et le coût estimé si l'information est disponible.
6. Décidez si le prompt est réellement portable tel quel, s'il nécessite une adaptation légère ou s'il doit être repensé pour un des deux environnements.

Tableau de comparaison suggéré :

| Cas | Provider A | Provider B | Format stable | Coût / latence | Décision |
| --- | --- | --- | --- | --- | --- |
| 1 | observation | observation | oui / non | note libre | |
| 2 | observation | observation | oui / non | note libre | |
| 3 | observation | observation | oui / non | note libre | |

## Erreurs fréquentes

- Modifier le prompt entre les deux essais.
- Changer aussi la tâche ou le jeu de cas.
- Conclure trop vite à l'interchangeabilité parce que l'API semble similaire.

## Limites et risques connus

- Deux providers compatibles en surface peuvent diverger sur le suivi d'instruction.
- Certains coûts ne sont pas directement visibles depuis l'interface utilisée.
- Un bon résultat sur peu de cas ne prouve pas une portabilité générale.

## Évaluation

- Jeu de cas : au moins 3 entrées comparables.
- Résultat attendu : une comparaison argumentée des écarts observés.
- Règle de validation : la conclusion doit s'appuyer sur des critères explicites, pas sur une impression générale.
- Limite de reproductibilité : les résultats peuvent varier selon les versions de modèle et les paramètres par défaut.

## Qualité / sécurité / conformité / coûts

- Qualité : comparer la fidélité, la lisibilité et la stabilité du format.
- Sécurité : éviter les données sensibles et noter toute différence de politique de refus ou de prudence.
- Conformité : conserver une trace de l'environnement testé et du prompt exact.
- Coûts : relever toute différence notable de consommation, de quota ou de latence.
