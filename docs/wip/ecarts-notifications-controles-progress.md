# Chantier `ecarts-notifications-controles`

## Reprendre ici

_Mis à jour le 2026-12-25, avant la PR._

- **État** : L265 confirmé dans le code ; tests rouges écrits, correctif en cours
- **Prochaine action** : `notifyNewAssessment` écrit une notification par élève, revues (`code-reviewer` + `security-auditor`), PR
- **En attente de David** : rien
- **Pièges** : le destinataire lit toute la ligne de sa notification (`target_user_ids` compris)
- **Worktree / branche** : `../ubumaths-wt-ecarts-notifications-controles`, `fix/ecarts-notifications-controles`

## Constats

- Seul appelant concerné : la page « Assigner » d'un contrôle (`assessments/[id]/assign`). Le cahier
  de texte (`give-assessment`, `add-assessment`) vise une classe entière : une seule notification, inchangé.
- Prod (lecture seule, 2026-12-25) : aucune notification de contrôle à plusieurs élèves nommés. Rien à
  nettoyer en base.
