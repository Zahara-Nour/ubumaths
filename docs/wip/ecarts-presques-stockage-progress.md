# ecarts-presques-stockage

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : migration `20261224181132`, test d'intégration (rouge sans, vert avec) et doc prêts ; règles comparées à la prod : identiques. Revues `code-reviewer` et `security-auditor` sans finding bloquant. PR ouverte.
- **Prochaine action** : merge si CI verte ; puis `db:migrate` après la réponse de David ; puis clore L255 et archiver ce journal.
- **En attente de David** : question d'accès (aucun changement en prod : règles recopiées à l'identique), à trancher avant `db:migrate`.
- **Pièges** : ne pas créer le bucket dans la migration (`supabase/seed.sql` le crée, doublon) ; modèle suivi : `20261126060050` (écart T28).
- **Worktree / branche** : `ubumaths-wt-ecarts-presques-stockage` / `fix/ecarts-presques-stockage`

## Journal

- 2026-12-24 : lot pris par `pnpm ecarts lancer`. Comparaison prod / dépôt faite en lecture seule.
