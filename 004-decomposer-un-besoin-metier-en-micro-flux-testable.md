# Exercice 4 - Décomposer un besoin métier en micro-flux testable

Cet exercice sert de transition entre les repères de cadrage du début du cursus et les chapitres plus détaillés sur la structuration de prompts, les micro-workflows et la validation. Il peut être traité tôt dans le parcours sur un cas simple, puis repris plus tard quand les modules sur le chaînage, la validation et les variantes documentaires auront été approfondis. Dans le chapitre `Écosystème, tendances et maintenance`, il joue surtout un rôle de prérequis : il prépare la logique `proposer -> vérifier -> appliquer ou rejeter`, sans couvrir à lui seul les sujets de migration, de multimodalité ou de gouvernance d'exploitation.

## Prérequis

- Savoir utiliser au moins une interface de chat ou un script simple d'appel LLM.
- Connaître les notions de tâche, contexte, format de sortie et validation minimale.

## Objectifs observables

- Transformer un besoin métier formulé de manière globale en sous-tâches observables.
- Isoler une étape de classification ou de routage avant la génération finale.
- Définir au moins une règle de validation déterministe sur une étape intermédiaire.
- Séparer explicitement une proposition produite par le LLM d'une étape locale de vérification.
- Identifier un point de non-application ou de retour arrière avant tout changement persistant.

## Critères de réussite

- Le besoin métier est décomposé en étapes explicites et ordonnées.
- Une étape de classification bornée est définie avec un petit ensemble de classes.
- Une règle de validation déterministe est proposée pour au moins une étape.
- L'apprenant justifie un arbitrage simple entre qualité, coût, sécurité et conformité.
- Le micro-flux précise quand une proposition doit être appliquée, corrigée, rejetée ou escaladée.

## Livrables attendus

Noyau obligatoire :

- Un tableau `besoin métier -> sous-tâche -> sortie attendue -> contrôle`.
- Un prompt ou pseudo-prompt pour l'étape de classification.
- Un template ou pseudo-template réutilisable pour au moins une étape du micro-flux.
- Un court commentaire de décision sur le micro-flux retenu.
- Une règle claire indiquant quand la sortie est seulement proposée, quand elle peut être appliquée et quand elle doit être rejetée ou escaladée.
- Une trace minimale du micro-flux : `case_id` ou `correlation_id`, issue attendue, issue prédite, contrôle local retenu.

Approfondissements utiles si vous allez plus loin :

- Un schéma minimal d'entrée / sortie pour l'étape de routage.
- Une justification courte du choix d'architecture : prompt unique, chaîne de prompts, mémoire de session ou flux avec retrieval.
- Une liste courte des variables injectées avec leur source, leur transformation éventuelle et leur validation.
- Pour une variante plus technique, un schéma `proposer -> vérifier -> appliquer / rejeter`.
- Pour une transformation, une note simple sur le retour arrière prévu si la validation échoue.
- Un mini-passage `sandbox locale -> intégration -> proche production` sur le même cas.
- Si le rendu est scripté ou outillé, le comportement attendu en cas d'échec d'appel, de timeout ou de retry.

## Sections associées

- Décomposition explicite de la tâche.
- Structurer un prompt et un micro-workflow.
- Prompt chaining et flux conversationnels.
- Modèle, contexte et système applicatif.
- Métriques déterministes pour extraction, classification et SQL sous contrôle.

## Étapes ou consignes

### Minimum pour valider

Niveau de rendu attendu pour réussir l'exercice :

- produire un micro-flux simple et lisible ;
- borner les issues possibles ;
- définir au moins un contrôle local ;
- montrer au moins une variable utile injectée dans le flux ;
- expliciter une décision `appliquer / rejeter / escalader`.

Le reste constitue un approfondissement utile, pas un prérequis minimal. En particulier, les variantes d'architecture, les comportements de `retry`/`timeout` ou les traces plus riches relèvent d'un niveau d'intégration plus avancé.

Pour réussir l'exercice, il n'est pas nécessaire de choisir entre mémoire de session et retrieval documentaire. Cet arbitrage peut être laissé de côté si le cas traité reste simple.

1. Prenez un besoin métier simple du cycle logiciel, par exemple : `Analyser une erreur reproductible`.
   Variantes possibles : `produire une documentation fidèle d'une fonction existante`, `préparer une refactorisation locale sous contrôle` ou `générer des tests unitaires pour un comportement déjà spécifié`.
2. Décomposez-le en 3 à 5 sous-tâches, par exemple : reformulation du symptôme, proposition d'hypothèse, vérification locale, décision d'application ou de rejet.
3. Définissez un ensemble borné d'issues possibles, par exemple : `hypothese_plausible`, `verification_requise`, `correction_limitee`, `escalade_humaine`.
4. Rédigez un prompt court pour demander uniquement l'issue attendue ou l'hypothèse bornée, sans correction finale détaillée.
5. Décrivez les variables injectées dans cette étape : d'où elles viennent, si elles sont gardées telles quelles, résumées, tronquées ou validées avant réinjection.
6. Définissez une règle de validation simple, par exemple : issue dans l'ensemble autorisé, test local qui passe, diff borné ou schéma respecté.
7. Ajoutez une note sur les cas ambigus : abstention, relecture ou escalade humaine.
8. Définissez quel artefact local sert de vérification : test, diff, schéma, relecture ciblée ou exécution bornée.
9. Décidez explicitement si la sortie reste une suggestion, peut être appliquée directement ou doit passer par une validation humaine.

Mini-tableau de distinction utile si vous hésitez entre plusieurs issues :

| Issue | Sens minimal |
| --- | --- |
| `hypothese_plausible` | piste utile mais encore sans preuve locale |
| `verification_requise` | piste testable avant toute action |
| `correction_limitee` | correction bornée déjà contrôlable localement |
| `escalade_humaine` | risque, périmètre ou incertitude trop large pour continuer seul |

### Extensions optionnelles si vous avez le temps

10. Comparez si possible une variante `prompt unique` et une variante `chaîne courte`, puis expliquez laquelle contrôle le mieux le risque d'erreur dans votre cas.
11. Si vous allez plus loin, indiquez si votre cas relève plutôt d'un prompt unique, d'une chaîne de prompts, d'une mémoire de session ou d'un retrieval documentaire, puis justifiez ce choix en une à trois phrases.
12. Si vous prolongez l'exercice, décrivez ce qui resterait identique en sandbox locale, en intégration et en proche production, et ce qui devrait être renforcé.

Format d'appel minimal suggéré :

```text
Entrée: un symptôme observable, un extrait ciblé et un comportement attendu.
Sortie attendue: une issue bornée et, si besoin, une justification très courte.
```

Variante de transfert vers un cas non logiciel :

```text
Entrée: un message utilisateur brut.
Sortie attendue: une classe unique et, si besoin, une justification très courte.
```

Schéma minimal de sortie suggéré si vous prolongez l'exercice :

```json
{
  "issue": "hypothese_plausible | verification_requise | correction_limitee | escalade_humaine",
  "justification_courte": "optionnel"
}
```

Gabarit de prompt minimal :

```text
Classe le cas suivant dans une seule issue parmi :
hypothese_plausible, verification_requise, correction_limitee, escalade_humaine.

Réponds uniquement avec un JSON respectant le schéma attendu.
```

Gabarit de variables minimal si vous formalisez un template :

```text
Variables attendues :
- `symptome` : texte brut ou reformulé ;
- `contexte_court` : extrait utile, éventuellement tronqué ;
- `contraintes` : format attendu et issues autorisées.
```

Exemple partiel de réponse attendue :

| Besoin métier | Sous-tâche | Sortie attendue | Contrôle | Risque si erreur |
| --- | --- | --- | --- | --- |
| Erreur reproductible | Reformulation du symptôme | Symptôme clarifié | Fidélité à l'entrée | Mauvais cadrage |
| Erreur reproductible | Hypothèse bornée | `hypothese_plausible` ou `verification_requise` | Exact match sur l'issue | Mauvaise piste |
| Erreur reproductible | Vérification locale | test, diff ou reproduction minimale | Exécution locale | Correction non fiable |

Vous pouvez reprendre exactement cette structure de tableau pour votre propre cas, en adaptant les issues, les contrôles et les risques à votre contexte.

Variante d'architecture à comparer si vous prolongez l'exercice :

- `prompt unique` si toute la décision tient dans un seul tour avec un format de sortie borné ;
- `chaîne de prompts` si une étape intermédiaire doit être vérifiée ou pilote la suite du parcours ;
- `mémoire de session` si l'information utile vient surtout des tours précédents ;
- `retrieval documentaire` si la réponse dépend d'une connaissance externe, versionnée ou absente de l'entrée immédiate.

Heuristique simple de choix si vous comparez ces variantes :

- information déjà présente dans l'entrée -> `prompt unique` ;
- étape intermédiaire à contrôler avant la suite -> `chaîne de prompts` ;
- information utile surtout issue des tours précédents -> `mémoire de session` ;
- information externe versionnée absente de l'entrée -> `retrieval documentaire`.

Mini jeu de cas local prêt à l'emploi :

- `Le test de validation des emails échoue après le changement de regex.` -> `verification_requise`
- `La fonction retourne bien le bon résultat, mais la docstring décrit un effet de bord absent.` -> `correction_limitee`
- `La stacktrace signale une clé manquante et aucun cas minimal n'a encore été isolé.` -> `hypothese_plausible`
- `Le service de paiement est instable en production et plusieurs systèmes tiers sont impliqués.` -> `escalade_humaine`
- `Une fonction de conversion CSV -> JSON existe déjà, mais aucun test ne couvre les cas d'encodage.` -> `correction_limitee`
- `Un assistant propose une modification sur trois fichiers alors que le besoin annoncé porte sur une seule fonction.` -> `verification_requise`
- `La documentation générée mentionne un appel réseau alors que le code n'en contient aucun.` -> `correction_limitee`

Exemple résolu minimal :

- Cas : `Le test de validation des emails échoue après le changement de regex.`
- Issue attendue : `verification_requise`
- Pourquoi pas `correction_limitee` : le symptôme pointe vers une régression locale identifiable, mais la correction ne doit pas être acceptée avant exécution d'un test ou d'une reproduction minimale.
- Contrôle local choisi : relancer le test cassé et comparer le diff de la regex proposée.
- Décision finale possible : si le test repasse et que le diff reste borné, la correction peut être proposée pour relecture ; sinon elle est rejetée ou escaladée.

Traces minimales à conserver :

- `case_id` ;
- `correlation_id` ;
- `issue_attendue` ;
- `issue_predite` ;
- `version_prompt_ou_template` ;
- `abstention_ou_escalade_active` ;
- `latence_estimee`.

## Erreurs fréquentes

- Symptôme : le modèle propose directement une correction finale difficile à relire. Cause probable : la sous-tâche n'a pas été bornée. Correction : isoler une issue intermédiaire ou une hypothèse vérifiable avant toute application.
- Symptôme : plusieurs cas semblent rentrer dans plusieurs issues. Cause probable : les catégories se recouvrent. Correction : réduire le nombre d'issues et reformuler leurs frontières.
- Symptôme : un cas ambigu force quand même une décision automatique. Cause probable : aucune abstention ou escalade n'a été prévue. Correction : ajouter explicitement une issue de relecture ou d'escalade.
- Symptôme : le rendu paraît convaincant mais reste non fiable. Cause probable : seul le texte final a été relu. Correction : vérifier aussi l'issue intermédiaire, le contrôle local et la décision d'application.
- Symptôme : la réponse devient floue ou inutilement longue. Cause probable : trop de contexte peu discriminant a été injecté. Correction : garder seulement les éléments nécessaires à la décision.
- Symptôme : une transformation ou un patch paraît bon sans preuve locale. Cause probable : aucun test, diff ou schéma de validation n'a été prévu. Correction : exiger un contrôle local avant toute application.
- Symptôme : une piste plausible est prise pour une correction fiable. Cause probable : confusion entre explication et validation. Correction : distinguer clairement hypothèse, vérification, application et rejet.

## Limites et risques connus

- Un petit jeu de cas ne couvre pas toute la variété métier.
- Une bonne qualification locale d'une issue ne garantit pas seule la robustesse dans un système plus complet.
- Un micro-flux trop fin peut augmenter la latence et la complexité sans bénéfice mesurable.

## Évaluation

- Jeu de cas : au moins 8 symptômes ou demandes couvrant les différentes issues prévues.
- Résultat attendu : chaque cas est orienté vers la bonne issue ou vers une abstention justifiée.
- Règle de validation : au moins 6 cas sur 8 correctement qualifiés, sans erreur critique sur les cas sensibles.
- Limite de reproductibilité : selon le modèle et les paramètres, quelques variations de formulation peuvent apparaître, mais l'issue doit rester stable sur les cas simples.
- Le micro-flux doit aussi expliciter le contrôle local, le cas de rejet éventuel et le mécanisme de retour arrière ou de non-application.
- Le rendu doit montrer comment le contexte utile a été gardé, résumé, tronqué ou exclu selon les étapes.
- Si le rendu est outillé, il doit aussi indiquer la trace minimale conservée et le comportement attendu en cas de timeout, d'échec d'appel ou de retry.
- Si vous avez choisi de prolonger l'exercice vers un cas outillé, le rendu peut aussi justifier pourquoi un RAG serait inutile, utile ou prématuré dans le cas choisi.

## Extension locale, intégration, proche production

| Contexte | Ce qui reste identique | Ce qu'il faut renforcer |
| --- | --- | --- |
| Sandbox locale | Jeu de cas fixe, issues bornées, validation de la sortie | Lisibilité du prompt et contrôle manuel des erreurs |
| Intégration | Même logique d'issues et de décision | Traces, tests automatiques, schéma de sortie, gestion de l'abstention ou de l'escalade |
| Proche production | Même compétence de décomposition | Observabilité, coûts, sur-escalades, sous-escalades, politique de journalisation |

## Qualité / sécurité / conformité / coûts

- Qualité : vérifier que le micro-flux améliore réellement le contrôle et la lisibilité du système.
- Sécurité : ne pas inclure de données personnelles réelles ou de secrets dans les cas de test.
- Sécurité : pour les cas liés au code, éviter aussi les extraits contenant secrets, clés, configurations internes ou traces de production identifiantes.
- Conformité : documenter les issues autorisées et les cas qui doivent être escaladés plutôt qu'automatisés.
- Coûts : noter si la décomposition réduit des appels coûteux ou, au contraire, ajoute une complexité injustifiée.
