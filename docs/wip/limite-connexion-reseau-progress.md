# Chantier `limite-connexion-reseau`

## Reprendre ici

_Mis à jour le 2026-12-11, PR ouverte._

- **État** : limite de connexion par IP passée de 5 à 100 par 15 min (`LOGIN_IP_LIMIT`) · **Prochaine action** : merge, puis `pnpm deploy:prod` sur demande de David · **En attente de David** : le déploiement ; décision sur les limites par adresse (connexion 3 / 15 min, inscription 3 / h, qui comptent aussi les essais réussis) · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-limite-connexion-reseau`, `fix/limite-connexion-reseau`

## Historique

- 2026-12-11 : en classe, le prof a reçu « Trop de tentatives de connexion », comme plusieurs élèves. Table `rate_limits` de prod (lecture seule) : seau `login:ip` du réseau de l'établissement à 5/5, plusieurs seaux `login:email` et `signup:email` à 3/3. Correctif : 100 par IP. Le seau par adresse reste la protection contre la devinette d'un mot de passe.
