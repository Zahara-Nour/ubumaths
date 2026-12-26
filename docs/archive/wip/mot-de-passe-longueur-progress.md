# Chantier `mot-de-passe-longueur`

## Reprendre ici

_Chantier clos le 2026-12-18._

- **État** : clos. #3939 livrée en prod · **Reste** : rien

## Historique

- 2026-12-13 : point non bloquant de l'audit de #3871 (`loginFormSchema.password` sans `.max()`, contre la règle 1 de CLAUDE.md). 72 = limite de bcrypt chez Supabase Auth, qui refuse un mot de passe plus long : aucun mot de passe enregistré ne dépasse, la borne ne bloque personne. `registerFormSchema` et les cours particuliers avaient déjà `.max(72)` ; le mot de passe du lien du parent garde `.max(128)`.
- 2026-12-13 : #3939 mergée ; la revue a aussi corrigé le refus muet de `/auth/login` (seul `form.error` est affiché).
- 2026-12-18 : vérifié livré en prod, chantier clos, journal archivé.
