# Chantier `limite-connexion-reseau`

## Reprendre ici

_Mis à jour le 2026-12-11, après #3871._

- **État** : #3871 mergée (100 connexions / 15 min par IP), PAS déployée · **Prochaine action** : PR 2, la limite par adresse (connexion 3 / 15 min) ne compte que les essais ratés (go de David le 2026-12-11) · **En attente de David** : `pnpm deploy:prod` · **Pièges en cours** : non bloquants de l'audit (`.max()` du mot de passe de connexion, quota de GoTrue) · **Worktree / branche** : PR 2 à ouvrir

## Historique

- 2026-12-11 : en classe, le prof a reçu « Trop de tentatives de connexion », comme plusieurs élèves. Table `rate_limits` de prod (lecture seule) : seau `login:ip` du réseau de l'établissement à 5/5, plusieurs seaux `login:email` et `signup:email` à 3/3. Correctif : 100 par IP. Le seau par adresse reste la protection contre la devinette d'un mot de passe.
- 2026-12-11 : #3871 mergée. David valide la PR 2 (ne compter que les échecs par adresse).
