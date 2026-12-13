# Chantier `mot-de-passe-longueur`

## Reprendre ici

_Mis à jour le 2026-12-13, PR en préparation._

- **État** : borne de 72 caractères sur le mot de passe de connexion, d'inscription (`signupFormSchema`) et du nouveau mot de passe après un lien de réinitialisation · **Prochaine action** : PR, revue, merge · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-mot-de-passe-longueur`, `fix/mot-de-passe-longueur`

## Historique

- 2026-12-13 : point non bloquant de l'audit de #3871 (`loginFormSchema.password` sans `.max()`, contre la règle 1 de CLAUDE.md). 72 = limite de bcrypt chez Supabase Auth, qui refuse un mot de passe plus long : aucun mot de passe enregistré ne dépasse, la borne ne bloque personne. `registerFormSchema` et les cours particuliers avaient déjà `.max(72)` ; le mot de passe du lien du parent garde `.max(128)`.
