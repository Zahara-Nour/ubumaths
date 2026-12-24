# ecarts-presques-stockage

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : L255 confirmé (prod lue dans `pg_policies` : 4 règles, identiques à la migration archivée ; aucune dans les migrations actives). Test et migration en cours.
- **Prochaine action** : test rouge → migration → vert, revues `code-reviewer` + `security-auditor`, PR.
- **En attente de David** : question d'accès (aucun changement en prod : règles recopiées à l'identique), à trancher avant `db:migrate`.
- **Pièges** : ne pas créer le bucket dans la migration (`supabase/seed.sql` le crée, doublon) ; modèle suivi : `20261126060050` (écart T28).
- **Worktree / branche** : `ubumaths-wt-ecarts-presques-stockage` / `fix/ecarts-presques-stockage`

## Journal

- 2026-12-24 : lot pris par `pnpm ecarts lancer`. Comparaison prod / dépôt faite en lecture seule.
