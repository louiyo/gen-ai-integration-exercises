# Exercice : cas complexe avec ReAct et revision bornee

- **Objectif** : decrire une boucle `observer -> agir -> relire` avec revision bornee sans deriver vers une boucle ouverte.
- **Criteres de reussite** : boucle bornee en tours, criteres d'arret explicites, revision finale apporte une correction utile.

----

## Consignes

1. Prendre un cas simple mais dynamique (ex. replanification d'une reunion apres annulation tardive).
2. Boucle courte : observation -> proposition d'action -> lecture resultat -> decision continuer/arreter.
3. Seconde passe bornee de revision (oublis, incoherences, repetitions).
4. Borner a 2 tours maximum.
5. Decrire le contrat minimal de l'action centrale (entree, sortie, critere d'arret, motif d'escalade).
6. Si le backend l'expose, tester `frequency_penalty` mesure sur ce cas.
7. Comparer si la reduction de repetitions apporte un vrai gain.

Format minimal : `{tour, observation, action_proposee, resultat, decision: continuer|arreter|escalader}`

----

## Progression

| Contexte | Identique | A renforcer |
| --- | --- | --- |
| **Sandbox** | Boucle courte, arret borne | Lisibilite trace |
| **Integration** | Meme logique de boucle | Timeouts, autorisations, journalisation |
| **Proche production** | Meme competence | Budgets, politique d'escalade, permissions |

----

## Erreurs frequentes et limites

- Laisser la boucle se relancer sans critere d'arret. Traiter la revision comme une replanification complete. Croire qu'une penalite remplace une meilleure structure.
- ReAct perd en interet si la boucle devient trop longue. Un `frequency_penalty` sans effet visible ne doit pas etre conserve.

----
