# Bouton « Réinitialiser le mot de passe » absent après une recherche (V320)

## Reprendre ici

- **État** : correctif écrit, tests verts ; revue puis PR.
- **Prochaine action** : revue `code-reviewer` + `security-auditor`, vérification à l'écran, PR.
- **En attente de David** : rien (V319, modèle du courriel Reset Password, fait par David le 2026-12-18).
- **Pièges** : `search_users_unaccent` ne rend pas `status` ; le statut est lu à part dans l'API plutôt que par une migration.
- **Worktree** : `../ubumaths-wt-reinitialiser-apres-recherche`, branche `fix/reinitialiser-apres-recherche`.

## Contexte (2026-12-18)

En cours, deux élèves de Terminale complémentaire ne pouvaient plus se connecter. Sur
`/dashboard/admin/users`, la fiche d'une élève trouvée par la recherche ne montrait pas
« Réinitialiser le mot de passe » : la condition `role === 'student' && status === 'approved'`
lisait un `status` absent. Même défaut depuis le filtre par classe (`class-students` ne
demandait pas `status`). Contourné en classe par un appel direct à
`POST /api/admin/users/[id]/password`.

## Correctif

- `api/admin/search-users` : statut lu dans `profiles` pour les identifiants trouvés ; panne → 500.
- `api/admin/class-students` : `status` ajouté au `select` du profil.
- Tests : `__tests__/statut.test.ts` des deux routes (rouges avant, verts après).
