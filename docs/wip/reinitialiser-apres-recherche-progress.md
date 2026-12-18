# Bouton « Réinitialiser le mot de passe » absent après une recherche (V320)

## Reprendre ici

- **État** : PR #4252 mergée le 2026-12-18 (V320) ; pas encore en prod.
- **Prochaine action** : après le prochain `deploy:prod`, voir le bouton sur chiph.re puis barrer V320 au registre et archiver ce journal.
- **En attente de David** : essai du nouveau lien « Mot de passe oublié » (V319, modèle Supabase changé le 2026-12-18) ; `deploy:prod`.
- **Pièges** : `search_users_unaccent` ne rend pas `status` ; lu à part dans l'API. L212 (route du mot de passe sans contrôle du statut) reste au registre.
- **Worktree** : retiré.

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
