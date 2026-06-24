# Exercice 6 - Comparer un premier appel managé et un premier appel local compatible

Cet exercice ancre le geste minimal d'intégration du module 2 : découvrir un modèle utilisable, choisir la bonne surface d'appel, exécuter un premier appel reproductible et comparer ce qui reste portable entre une référence managée et une référence locale ou self-hosted compatible. Dans le chapitre `Écosystème, tendances et maintenance`, il sert surtout de base de comparaison initiale entre variantes ; il ne valide pas, à lui seul, une migration complète avec non-régression, dérive, rollback et gouvernance des traces.

Si vous débutez, faites d'abord deux mini-vérifications séparées : un premier appel managé simple, puis un premier appel local simple. La comparaison vient ensuite, une fois ces deux gestes compris isolément. Cet exercice ne demande donc pas un tout premier contact absolu avec une API, mais un premier comparatif raisonné après une démonstration minimale ou un essai guidé.

## Prérequis

- Avoir déjà vu la structure minimale d'un appel vers une API ou un runtime local de modèle génératif, même sans l'avoir encore exécuté seul de bout en bout.
- Connaître les notions de `model`, `messages`, endpoint, latence et erreur d'appel.
- Disposer d'un environnement managé et d'un environnement local ou self-hosted comparable, ou d'une simulation encadrée fournie par le formateur.
- Disposer d'un runtime local déjà lancé, d'un modèle local disponible et d'un endpoint ou d'une surface d'appel identifiée, par exemple via Ollama, LocalAI ou une surface locale équivalente fournie dans le cadre du cours.
- Préparer un mini jeu de cas très simples, stable et réutilisable.

## Objectifs observables

- Vérifier qu'un modèle est réellement disponible sur deux backends distincts.
- Réaliser un premier appel minimal sur une référence managée et une référence locale ou self-hosted.
- Identifier les écarts de contrat, d'observabilité et de portabilité réelle.
- Repérer si les différences observées relèvent seulement du contrat d'appel ou aussi du support, des traces et de la réversibilité.
- Observer ce qui varie aussi en latence, configuration et responsabilité d'exploitation.
- Produire une conclusion argumentée sur ce qui est réutilisable tel quel et ce qui doit être adapté.

## Minimum attendu

Pour valider l'exercice au niveau minimal, il suffit de produire :

- la même tâche courte sur deux backends ;
- un payload comparable ;
- un statut final relevé pour chaque essai ;
- une latence observée ou estimée ;
- au moins une différence de contrat, de métrique ou d'observabilité ;
- une conclusion expliquant ce qui reste portable tel quel et ce qui doit être retesté.

Ici, une `surface compatible` désigne une API ou un runtime dont la forme d'appel reste assez proche d'une API connue pour réutiliser une partie du client, sans supposer une équivalence complète de comportement.

## Critères de réussite

- Les deux environnements sont décrits explicitement.
- Un appel minimal comparable est exécuté ou spécifié de manière rigoureuse sur chaque backend.
- Le rendu distingue clairement accès, modèle, endpoint, statut final, latence et limites observées.
- La comparaison mentionne au moins un écart d'observabilité ou de support de paramètres entre les deux backends.
- La conclusion finale ne confond pas compatibilité de surface et équivalence complète de comportement, de support ou de gouvernabilité.

Réussite minimale observable : un payload comparable est défini, chaque backend produit soit une réponse exploitable soit une erreur caractérisée, puis le rendu conclut explicitement sur ce qui reste portable, ce qui diverge et ce qui doit être retesté.

## Livrables attendus

- Un tableau `backend A / backend B` avec modèle, surface d'appel, paramètres utilisés et résultat.
- Le payload minimal retenu ou son pseudo-format exact.
- Une note courte sur les écarts observés ou attendus, y compris sur support, traces et réutilisabilité du client.
- Une recommandation sur la portabilité du client et les adaptations minimales à prévoir.
- Une trace minimale par essai : `case_id` ou `correlation_id` si vous en avez un, backend visé, statut final, latence observée, erreur ou limite notable.

## Grille d'observation

Pour enrichir la comparaison si vous allez au-delà du minimum, relevez aussi :

- le format d'entrée réellement accepté ;
- le format de sortie réellement obtenu ;
- la facilité de démarrage ou de relance ;
- la visibilité sur les journaux ;
- la dépendance réseau ;
- le niveau de contrôle apparent sur les données et traces ;
- les limites matérielles ou opérationnelles immédiatement visibles.

## Sections associées

- Flux standard requête-réponse.
- Authentification, quotas et gouvernance minimale.
- Familles d'endpoints et cas d'usage.
- APIs managées vs local et self-hosted.
- Découverte des modèles, endpoints et premier appel.

## Étapes ou consignes

### Minimum pour valider

Le bloc `Minimum attendu` plus haut définit la cible de validation. Les étapes ci-dessous montrent comment produire ce minimum de façon propre, puis comment l'enrichir si vous allez plus loin.

Si vous travaillez à partir d'une démonstration formateur, d'une capture encadrée ou d'un backend partiellement simulé, vous pouvez valider l'exercice au niveau minimal à condition de distinguer clairement :

- ce qui a été réellement exécuté ;
- ce qui a été observé indirectement ;
- ce qui reste à retester en situation réelle.

Au niveau minimal, un simple identifiant de cas comme `case-001` suffit si vous n'avez pas encore de vrai `correlation_id` technique.

1. Choisissez une tâche courte et stable, par exemple : `résumer en une phrase le rôle d'une API de modèles génératifs`.
2. Préparez un cas nominal simple. Si vous allez plus loin, ajoutez ensuite une légère variante de formulation et un essai avec un paramètre modifié comme `temperature`.
3. Relevez pour le backend A managé :
   - le modèle visible et retenu ;
   - la famille d'endpoint utilisée ;
   - les prérequis d'accès ;
   - les signaux de retour disponibles.
4. Relevez pour le backend B local ou self-hosted :
   - le runtime réellement lancé ;
   - le modèle réellement servi ;
   - la surface compatible disponible ;
   - les limites ou écarts déjà visibles ;
   - la visibilité sur la machine, les journaux et l'exposition réseau.
5. Rédigez un payload minimal comparable sur les deux environnements.
6. Exécutez l'appel, ou documentez précisément son exécution attendue si l'exercice est traité sur table.
7. Comparez les résultats selon :
   - succès ou échec de l'appel ;
   - statut final ;
   - latence observée ;
   - volume de tokens si l'information est disponible, ou absence de cette mesure si elle ne l'est pas ;
   - métriques ou traces disponibles ;
   - différences de comportement ou de contrat.
8. Concluez sur trois points :
   - ce qui se réutilise tel quel ;
   - ce qui doit être adapté ;
   - ce qui doit être retesté avant intégration réelle.
9. Si vous allez plus loin, ajoutez une courte lecture d'intégration :
   - quel backend externalise le plus de responsabilité d'exploitation ;
   - quelles traces ou métriques manquent encore pour un usage d'intégration réel ;
   - si chaque backend ressemble plutôt à une brique intégrable durable, ou seulement à une démonstration pratique.

### Extensions utiles si vous allez plus loin

Pour une version plus riche de l'exercice, vous pouvez ajouter :

- deux cas simples supplémentaires ou deux variantes contrôlées ;
- un test explicite d'un paramètre comme `temperature` ;
- une lecture plus poussée des traces, des journaux et des métriques ;
- une qualification plus nette de la responsabilité d'exploitation de chaque backend.

- tester explicitement le support ou non de paramètres comme `temperature`, `max_tokens`, `logprobs`, `presence_penalty` ou `frequency_penalty` ;
- rejouer le même appel avec un réglage modifié pour voir si l'effet reste visible et comparable ;
- noter si un retry a été tenté et sur quel type d'erreur ;
- compléter la comparaison avec une lecture plus poussée des traces exportables, de la rétention et des responsabilités d'exploitation.

Si un backend n'expose pas de métriques d'usage, de coût ou de volume de tokens, il ne faut pas traiter cela comme un échec de l'exercice. C'est déjà un écart d'observabilité à documenter.

Variante courte de qualification : rejouez le même appel avec un réglage modifié, par exemple `temperature`. Si le backend annonce aussi `frequency_penalty` ou `presence_penalty`, vous pouvez les tester ensuite sur un cas adapté. Le but n'est pas d'obtenir "la meilleure réponse", mais d'observer si le paramètre produit un effet visible, comparable, ou au contraire aucun effet clairement lisible.

Si vous ne disposez réellement que d'un seul backend, vous pouvez traiter l'autre variante sur table à partir d'une démonstration formateur, d'une capture encadrée ou d'un contrat d'API documenté, à condition de distinguer clairement ce qui a été observé et ce qui a été seulement documenté.

Si un backend ignore un paramètre comme `temperature` ou ne remonte pas de métriques de tokens, cela n'invalide pas l'exercice. C'est précisément un écart de contrat ou d'observabilité à relever.

Traces minimales à relever pour chaque essai :

- `case_id` ou `correlation_id` ;
- backend et endpoint visés ;
- modèle réellement appelé ;
- statut final : succès, refus, erreur ou timeout ;
- latence observée ou estimée ;
- volume de tokens si disponible ;
- erreur exploitable, limite visible ou absence de métriques.

Si le backend ou le script prévoit un retry, il faut aussi noter s'il a été déclenché et sur quel type d'erreur.

Format minimal possible pour démarrer : `case-001 | backend-local | succès | 1,4 s | pas de métrique tokens`.

Format d'appel minimal suggéré :

```json
{
  "model": "modele-cible",
  "messages": [
    {"role": "system", "content": "Tu réponds brièvement."},
    {"role": "user", "content": "Résume en une phrase le rôle d'une API de modèles génératifs."}
  ],
  "temperature": 0.2,
  "stream": false
}
```

Tableau de comparaison suggéré :

| Point comparé | Backend A managé | Backend B local ou self-hosted | Décision |
| --- | --- | --- | --- |
| Modèle visible |  |  |  |
| Endpoint ou surface |  |  |  |
| Réponse obtenue |  |  |  |
| Latence |  |  |  |
| Métriques de tokens disponibles |  |  |  |
| Métriques disponibles |  |  |  |
| Support ou responsabilité d'exploitation visible |  |  |  |
| Visibilité sur journaux et machine |  |  |  |
| Rétention ou traces exportables |  |  |  |
| Paramètres avancés testés / effet visible |  |  |  |
| Limites observées |  |  |  |

## Erreurs fréquentes

- Symptôme : la comparaison semble incohérente d'un backend à l'autre. Cause probable : deux tâches différentes ont été testées. Correction : rejouer strictement le même appel minimal avant d'interpréter l'écart.
- Symptôme : la conclusion annonce une portabilité complète trop vite. Cause probable : un seul succès fonctionnel a été surinterprété. Correction : distinguer compatibilité de surface, comportement observé et retests nécessaires.
- Symptôme : le compte rendu mélange modèle, endpoint et backend. Cause probable : les couches techniques n'ont pas été distinguées. Correction : documenter séparément runtime ou provider, endpoint, modèle et paramètres.
- Symptôme : un échec reste inexploitable. Cause probable : ni statut final, ni latence, ni message d'erreur n'ont été relevés. Correction : conserver une trace minimale par essai, y compris en cas d'erreur ou de timeout.
- Symptôme : un backend dit compatible semble pourtant casser plus loin. Cause probable : les options avancées ont été supposées équivalentes. Correction : retester explicitement streaming, structured output, outils ou métriques avant toute généralisation.
- Symptôme : la comparaison semble juger surtout la qualité d'un modèle. Cause probable : les contraintes de runtime, de journaux ou de latence ont été oubliées. Correction : compléter le rendu par une lecture d'exploitation minimale.

## Limites et risques connus

- Un premier appel ne reflète pas la robustesse sous charge ni la qualité du streaming.
- Les performances locales dépendent fortement du matériel disponible.
- Certains signaux de coût ou de tokens peuvent être absents ou partiels selon le backend.
- Un succès sur un cas très simple ne prouve pas la portabilité des appels outillés ou structurés.

## Évaluation

- Jeu de cas minimal : 1 appel comparable sur deux backends distincts.
- Jeu de cas enrichi si vous allez plus loin : 1 second essai identique ou 1 variation simple, puis éventuellement d'autres variantes contrôlées.
- Résultat attendu : une comparaison argumentée des écarts de surface, de comportement et d'observabilité, avec une lecture de la responsabilité d'exploitation si le niveau enrichi est traité.
- Règle de validation : la conclusion doit distinguer explicitement faits observés, hypothèses et retests nécessaires.
- Limite de reproductibilité : le contenu exact des réponses peut varier, mais l'analyse du contrat et des écarts doit rester stable.
- Le rendu doit aussi conserver une trace minimale des essais et expliciter le comportement observé en cas d'erreur, d'absence de métriques, d'absence de mesure tokens ou de retry.

## Extension locale, intégration, proche production

| Contexte | Ce qui reste identique | Ce qu'il faut renforcer |
| --- | --- | --- |
| Sandbox locale | Même geste de découverte, de choix d'endpoint et de premier appel | Lisibilité des payloads, validation manuelle et prise en main du runtime |
| Intégration | Même compétence de comparaison multi-backend | Secrets, traces, profils de paramètres, validation des écarts de compatibilité |
| Proche production | Même logique de qualification avant généralisation | Observabilité, budgets, fallback, saturation, gouvernance d'usage |

## Qualité / sécurité / conformité / coûts

- Qualité : comparer le même geste d'intégration sur deux références réduit les jugements intuitifs et améliore la portabilité réelle.
- Sécurité : ne pas exposer de secret ni de données sensibles dans les traces ou les captures, et noter si le runtime local est exposé plus largement que nécessaire.
- Conformité : documenter clairement l'environnement testé, le modèle, le périmètre réseau et les limites de l'expérience.
- Coûts : relever quand c'est possible les tokens, la latence, les quotas visibles, les coûts indirects du runtime local et le support interne minimal à prévoir.
