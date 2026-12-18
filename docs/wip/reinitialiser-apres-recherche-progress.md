# Bouton « Réinitialiser le mot de passe » absent après une recherche (V320)

## Reprendre ici

- **État** : correctif, tests, revues (`code-reviewer`, `security-auditor` : rien de bloquant) et vérification à l'écran faits ; PR ouverte.
- **Prochaine action** : CI verte → merge ; puis barrer V320 au registre (le bouton se voit en prod après `deploy:prod`).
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

## Revues (2026-12-18)

- `code-reviewer` : tests renforcés (appariement par identifiant, `.in('id', ids)`, profil absent → `null`, liste vide sans lecture) ; doc `comptes-classes-ecoles.md` complétée.
- `security-auditor` : aucun bloquant ; défaut antérieur inscrit au registre (L212 : la route du mot de passe ne contrôle pas le statut).

## Vérification à l'écran

`e2e/verifs/reinitialiser-apres-recherche.spec.ts` (compte admin fictif, base locale) : rouge sans le correctif (« element(s) not found »), vert avec ; capture `.captures/verifs/pages/reinitialiser-fiche-eleve-recherche-ordi-chrome.png`.
