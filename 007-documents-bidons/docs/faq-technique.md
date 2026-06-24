# FAQ technique — NovaData Platform

## Que faire si un tableau de bord ne se charge pas ?

Vérifier d'abord votre connexion réseau. Si le problème persiste, vider le cache navigateur et réessayer. Les tableaux de bord volumineux (plus de 50 widgets) peuvent mettre jusqu'à 10 secondes à charger. Si le chargement dépasse 30 secondes, contacter le support.

## Comment exporter les données d'un tableau de bord ?

Cliquer sur le bouton Exporter en haut à droite, puis choisir le format (PDF, CSV, PNG). L'export PDF supporte les options de mise en page portrait ou paysage. Les exports CSV sont limités à 10 000 lignes par fichier.

## Peut-on connecter NovaData à une base de données on-premise ?

Oui, via le NovaData Gateway. Il s'agit d'un agent léger à installer sur le réseau interne. La Gateway supporte PostgreSQL, MySQL, SQL Server et Oracle. L'installation prend environ 15 minutes et nécessite Java 17 ou supérieur.

## Quelle est la différence entre un dataset et une vue ?

Un dataset est une source de données brute (table SQL, fichier CSV, topic Kafka). Une vue est une transformation appliquée à un dataset (filtre, agrégation, jointure) qui peut être réutilisée dans plusieurs tableaux de bord.

## Les données sont-elles chiffrées au repos ?

Oui, toutes les données sont chiffrées au repos avec AES-256. Les clés de chiffrement sont gérées par AWS KMS pour la version cloud. Pour l'installation on-premise, les clés sont stockées dans un HSM ou un coffre-fort de mots de passe au choix du client.
