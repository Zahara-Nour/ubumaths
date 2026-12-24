# ecarts-presques-stockage

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : PR #4565 mergée (2026-12-24). Migration `20261224181132` pas encore appliquée en prod.
- **Prochaine action** : quand `20261224174100` (chantier `annales-bac`, destructive) n'est plus en attente, `pnpm db:migrate` si la nôtre est la seule qui reste, relire `pg_policies`, puis clore L255 et archiver ce journal.
- **En attente de David** : rien. Question d'accès tranchée le 2026-12-24 : accès gardés tels quels, `db:migrate` accepté.
- **Pièges** : ne pas créer le bucket dans la migration (`supabase/seed.sql` le crée, doublon) ; modèle suivi : `20261126060050` (écart T28).
- **Worktree / branche** : retirés au merge.

## Journal

- 2026-12-24 : lot pris par `pnpm ecarts lancer`. Comparaison prod / dépôt faite en lecture seule.
