# Chantier `ecarts-notifications-controles`

## Reprendre ici

_Mis à jour le 2026-12-25, après #4606 : lot fini, journal archivé._

- **État** : lot fini. L265 corrigé par #4606 ; ouvert au registre jusqu'à la mise en prod
- **Prochaine action** : aucune. Défaut voisin inscrit : L267 (notifications écrites à la main), lot `notifications-a-la-main`
- **En attente de David** : `pnpm deploy:prod`, puis barrer L265
- **Pièges** : le destinataire lit toute la ligne de sa notification (`target_user_ids` compris)
- **Worktree / branche** : retirés au merge

## Constats

- Seul appelant concerné : la page « Assigner » d'un contrôle (`assessments/[id]/assign`). Le cahier
  de texte (`give-assessment`, `add-assessment`) vise une classe entière : une seule notification, inchangé.
- Prod (lecture seule, 2026-12-25) : aucune notification de contrôle à plusieurs élèves nommés. Rien à
  nettoyer en base.
