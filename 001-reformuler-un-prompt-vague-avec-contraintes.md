# Exercice 1 - Reformuler un prompt vague avec contraintes

## Prérequis

- Savoir utiliser au moins une interface de chat ou un script simple d'appel LLM.
- Connaître les notions de tâche, contexte et format attendu.

## Objectifs observables

- Transformer une consigne vague en prompt exploitable.
- Ajouter des contraintes mesurables sans surcharger inutilement la demande.
- Comparer plusieurs formulations d'une même tâche.
- Identifier, dans une variante avancée, ce qui relève du cadre global, d'une consigne applicative et de la demande utilisateur.

## Critères de réussite

- Le prompt final explicite la tâche, le contexte utile et le format attendu.
- Au moins une contrainte mesurable est ajoutée.
- La comparaison entre variantes aboutit à une justification argumentée.
- Si la variante avancée est traitée, les responsabilités sont correctement séparées entre cadre durable, consigne intermédiaire et demande ponctuelle.

## Livrables attendus

- Trois variantes de prompt sur la même tâche.
- Un court tableau comparatif des résultats observés.
- Une recommandation finale argumentée.

## Étapes ou consignes

1. Prenez une demande vague, par exemple : `Prépare une liste de courses pour un repas de pâtes.
2. Rédigez une deuxième variante avec contraintes explicites : nombre maximal d'éléments, budget, catégories ou format Markdown.
3. Rédigez une troisième variante avec un format plus structuré, par exemple un tableau ou un JSON simple.
4. Exécutez les trois variantes sur le même provider ou runtime.
5. Si possible, rejouez au moins une variante sur un **second provider ou runtime**.
6. Comparez les résultats selon la complétude, la lisibilité, le respect du format et la stabilité observée.

Extension avancée pour aller plus loin :

8. Reprenez la variante la plus prometteuse et répartissez-la en trois couches minimales :
   - cadre global pour l'orientation durable ;
   - consigne applicative intermédiaire pour le format ou les règles de sortie ;
   - demande utilisateur pour le besoin ponctuel.
9. Comparez ce découpage avec une version où tout est placé dans un seul prompt.
10. Si votre pile ne prévoit pas explicitement une couche d'instruction intermédiaire, documentez où cette consigne serait portée.

Tableau de comparaison suggéré :

| Variante | Tâche claire | Format respecté | Résultat exploitable | Remarque |
| --- | --- | --- | --- | --- |
| A | oui / non | oui / non | oui / non | |
| B | oui / non | oui / non | oui / non | |
| C | oui / non | oui / non | oui / non | |

Critères supplémentaires utiles pour l'extension avancée :

| Variante | Répartition correcte des couches | Redondance limitée | Remarque |
| --- | --- | --- | --- |
| Découpée | oui / non | oui / non | |

## Erreurs fréquentes

- Ajouter beaucoup de style sans préciser la tâche.
- Mélanger plusieurs contraintes incompatibles.
- Comparer des variantes qui changent trop de choses à la fois.
- Placer toutes les contraintes, même variables, dans le cadre global.

## Limites et risques connus

- Un petit nombre d'essais ne suffit pas à conclure définitivement.
- Certains providers suivent mieux les formats courts que d'autres.
- Une contrainte trop forte peut améliorer le format tout en appauvrissant le contenu.

## Évaluation

- Jeu de cas : au moins 3 recettes ou variantes de repas.
- Résultat attendu : une liste cohérente, exploitable et correctement structurée.
- Règle de validation : la variante retenue doit respecter les contraintes annoncées sur au moins 2 cas sur 3.
- Limite de reproductibilité : une légère variabilité reste possible selon le modèle et les paramètres.
- Pour l'extension avancée, vérifier aussi que la séparation des couches reste cohérente et qu'aucune contrainte durable n'est mélangée à la demande ponctuelle.

## Qualité / sécurité / conformité / coûts

- Qualité : vérifier la complétude et la cohérence de la liste.
- Sécurité : ne pas utiliser de données personnelles réelles dans les prompts.
- Conformité : conserver une trace simple des variantes testées.
- Coûts : noter si une variante plus longue ou une redondance entre couches d'instruction augmente le volume de tokens sans bénéfice clair.
