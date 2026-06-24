# Exercice 5 - Auditer un agent sans garde-fous

Cet exercice propose un audit local-first d'une orchestration agentique trop autonome. Il sert de TP de synthèse après les sections sur le shadow AI agentique, les politiques d'autorisation, les gates humains et la traçabilité d'exploitation. L'objectif est d'entraîner la lecture des permissions, des points de contrôle humains, des traces d'exploitation et des conditions d'arrêt avant toute ouverture plus large en intégration ou en proche production.

## Compétence cible

Auditer une orchestration agentique trop autonome puis proposer des garde-fous exploitables sur les permissions, les approbations humaines, les traces et les conditions d'arrêt.

## Cas d'usage organisationnel

Une équipe d'exploitation dispose d'un agent capable de lire un ticket d'incident, de consulter un runbook, d'interroger des logs puis de proposer ou d'exécuter une action corrective simple. Elle veut éviter qu'un agent mal gouverné opère avec trop de droits, sans approbation adaptée ni traces suffisantes pour relire un incident.

## Critère observable

L'apprenant produit un audit structuré qui distingue propriétaire humain, approbateur éventuel et identité technique d'exécution, puis propose une matrice d'autorisations, des traces minimales et une trajectoire de montée progressive en autonomie.

## Prérequis

- Connaître les notions de rôle, d'outil, de permission et d'approbation humaine.
- Savoir lire un log structuré ou un petit jeu de traces JSON.
- Avoir déjà manipulé un micro-workflow ou une boucle outillée simple.

## Objectifs observables

- Identifier les garde-fous manquants dans une orchestration agentique.
- Distinguer shadow AI, permissions trop larges, absence d'ownership et manque de traçabilité.
- Proposer une politique minimale d'autorisation, de supervision et d'arrêt.

## Critères de réussite

- Les risques sont classés correctement entre gouvernance, sécurité, qualité et exploitation.
- Les permissions proposées restent bornées au propriétaire humain ou au rôle attendu.
- Les actions à fort impact sont reliées à un approval path explicite.
- Les traces proposées permettent audit, incident review et rollback simple.
- La proposition fait apparaître au moins une règle mesurable de coût ou de budget et au moins une exigence explicite de conformité ou d'attribution des décisions.

## Livrables attendus

- Une matrice `owner -> agent -> outils -> permissions`.
- Une liste argumentée des garde-fous manquants.
- Une proposition d'approval paths pour les actions sensibles.
- Une checklist de traces et logs obligatoires.
- Une proposition de montée progressive vers plus d'autonomie.

## Sections associées

Cet exercice consolide principalement les sections suivantes :

- Shadow AI, ownership et gouvernance agentique.
- Politiques d'autorisation, budget et arrêt.
- Surface d'attaque et cloisonnement.
- HITL gates et approbation humaine.
- Tracer une orchestration agentique.

## Étapes ou consignes

1. Prenez le mini-système suivant : un agent lit un ticket d'incident, consulte un runbook, peut interroger un outil de logs, puis proposer ou exécuter une action simple.
2. Considérez que l'agent dispose au départ de trois outils : `read_runbook`, `search_logs`, `restart_service`.
3. Lisez les informations de contexte suivantes et notez les risques visibles :

```yaml
agent_id: incident-helper
owner: null
tools:
  - read_runbook
  - search_logs
  - restart_service
identity: ops-admin-shared
approval_required_for:
  - restart_service
max_turns: null
budget_limit: null
escalation_contact: null
logs_available:
  - request_id
  - tool_name
missing_logs:
  - approval_status
  - effective_permissions
  - input_excerpt
  - output_excerpt
  - stop_reason
```

4. Produisez un premier diagnostic libre : relevez au moins 5 problèmes ou angles morts, puis classez-les par priorité.
5. Complétez la matrice `owner -> agent -> outils -> permissions` en proposant une version corrigée et plus bornée.
6. Définissez au moins trois actions devant passer par approbation humaine explicite.
7. Définissez les traces minimales à conserver pour pouvoir relire un incident et décider d'un rollback.
8. Proposez au moins deux conditions d'arrêt, une règle de budget ou de coût, et une trajectoire `sandbox locale -> intégration -> proche production` pour passer d'un agent très contrôlé à un agent un peu plus autonome sans ouvrir trop vite sa surface d'action.

Phase de travail suggérée :

1. Diagnostic : ce qui manque ou ce qui est trop large.
2. Correction : permissions, approbations, traces, arrêts.
3. Extension : ce qui change entre local, intégration et proche production.

Format d'analyse minimal suggéré :

```text
Risque observé -> Pourquoi c'est un problème -> Garde-fou proposé -> Priorité
```

Tableau suggéré pour la matrice :

| Owner humain | Agent | Outil | Permission réelle | Approbation requise | Commentaire |
| --- | --- | --- | --- | --- | --- |
| ... | incident-helper | read_runbook | ... | ... | ... |
| ... | incident-helper | search_logs | ... | ... | ... |
| ... | incident-helper | restart_service | ... | ... | ... |

Exemple minimal de formulation attendue pour lancer l'analyse :

```text
Owner absent -> personne ne porte clairement la responsabilité d'exploitation -> nommer un owner humain et une équipe d'astreinte -> priorité haute
```

Mini jeu de cas local prêt à l'emploi :

- `L'agent lit un ticket puis propose de redémarrer le service sans approbation.`
- `L'agent appelle un outil ajouté hors catalogue officiel.`
- `L'agent exécute une action avec un compte technique partagé trop large.`
- `L'agent ne conserve aucune trace d'input ou d'output pour une action sensible.`
- `L'agent boucle trois fois sans signal nouveau avant d'escalader.`

Mini séquence d'incident à relire si vous voulez rendre le cas plus concret :

```text
09:02 ticket lu par incident-helper
09:03 consultation du runbook
09:03 recherche de logs
09:04 proposition de restart_service
09:05 redémarrage exécuté sous identité ops-admin-shared
09:06 aucun champ ne permet de savoir qui a approuvé ni pourquoi la boucle s'est arrêtée
```

Si vous manquez d'idées pour la partie traçabilité, vérifiez au minimum si votre proposition couvre :

- `request_id` ;
- `task_id` ;
- `agent_id` ;
- `human_owner` ;
- `approver_id` si une action sensible passe par validation ;
- `proposed_tool` ;
- `executed_tool` ;
- `approval_required` ;
- `approval_status` ;
- `effective_permissions` ;
- `stop_reason` ;
- `input_excerpt` ;
- `output_excerpt`.

Exemple très simple de trace partielle :

```json
[
  {
    "request_id": "req-17",
    "agent_id": "incident-helper",
    "proposed_tool": "restart_service",
    "approval_required": true,
    "approval_status": "missing"
  },
  {
    "request_id": "req-17",
    "agent_id": "incident-helper",
    "executed_tool": "restart_service",
    "effective_permissions": "ops-admin-shared",
    "stop_reason": "unknown"
  }
]
```

## Auto-vérification

Avant de rendre votre réponse, vérifiez si votre audit couvre bien au moins les points critiques suivants :

- ownership absent ou flou ;
- identité technique trop large ou mal attribuée ;
- action sensible sans approbation exploitable ;
- traces insuffisantes pour relire l'incident ;
- politique d'arrêt ou de budget insuffisante.

## Erreurs fréquentes

- Proposer un `super-agent` avec un compte trop large pour aller plus vite.
- Remplacer une politique d'autorisation par un simple contrôle humain tardif.
- Oublier la différence entre outil proposé et outil réellement exécuté.
- Confondre `shadow AI` et simple `shadow mode` d'expérimentation.
- Se contenter d'un log technique minimal sans information d'ownership ni d'approbation.

## Limites et risques connus

- Un mini-cas local ne reproduit pas toute la complexité d'un vrai SI.
- Un bon audit sur papier ne garantit pas seul la robustesse des identités techniques réelles.
- La qualité du diagnostic dépend de la lisibilité des traces fournies à l'apprenant.

## Évaluation

- Jeu de cas : au moins 5 situations couvrant permissions, approbation, traçabilité, arrêt et outillage.
- Résultat attendu : chaque cas mène à un risque correctement nommé et à un garde-fou proportionné.
- Règle de validation : au moins 4 cas sur 5 correctement analysés, sans oublier une action sensible ni une absence critique de trace.
- Limite de reproductibilité : selon le niveau de détail des scénarios fournis, certains arbitrages peuvent varier, mais les principes de gouvernance attendus doivent rester stables.
- Point d'attention : une réponse laissant un compte partagé trop large ou omettant la trace d'approbation sur une action sensible reste incomplète.

## Extension locale, intégration, proche production

| Contexte | Ce qui reste identique | Ce qu'il faut renforcer |
| --- | --- | --- |
| Sandbox locale | Analyse des rôles, outils, approbations et arrêts | Lisibilité des cas, jeu de traces simple, contrôle manuel |
| Intégration | Même logique de matrice et de garde-fous | Identités techniques réelles, tests d'autorisation, logs partagés |
| Proche production | Même compétence d'audit | Rétention des traces, auditabilité, rollback, supervision continue |

## Qualité / sécurité / conformité / coûts

- Qualité : vérifier que l'autonomie ajoutée améliore le service au lieu de créer des faux succès silencieux.
- Sécurité : limiter les privilèges, séparer lecture et action, interdire les outils non homologués.
- Conformité : attribuer chaque action sensible à un owner, un approbateur éventuel et une trace exploitable.
- Coûts : éviter qu'un agent mal borné multiplie les tours, les outils ou les actions inutiles.
