# Chantier `mot-de-passe-longueur`

## Reprendre ici

_Mis à jour le 2026-12-13, après #3939._

- **État** : #3939 mergée, PAS déployée · **Prochaine action** : aucune, journal à archiver après le déploiement · **En attente de David** : `pnpm deploy:prod`, sans urgence · **Pièges en cours** : aucun · **Worktree / branche** : aucun

## Historique

- 2026-12-13 : point non bloquant de l'audit de #3871 (`loginFormSchema.password` sans `.max()`, contre la règle 1 de CLAUDE.md). 72 = limite de bcrypt chez Supabase Auth, qui refuse un mot de passe plus long : aucun mot de passe enregistré ne dépasse, la borne ne bloque personne. `registerFormSchema` et les cours particuliers avaient déjà `.max(72)` ; le mot de passe du lien du parent garde `.max(128)`.
- 2026-12-13 : #3939 mergée ; la revue a aussi corrigé le refus muet de `/auth/login` (seul `form.error` est affiché).
