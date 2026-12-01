# admin-classes-archivees — la classe quittée restait en étiquette dans la fiche de l'élève

## Reprendre ici

_Mis à jour le 2026-12-01, après #3581._

- **État** : clos ; #3581 mergée, migration `20261201203257` jouée en prod (filtre, garde `is_admin` et droits vérifiés en lecture seule) · **Prochaine action** : aucune ; les 6 routes partent en prod au prochain `deploy:prod` (demandé par David seul) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : aucun

---

## Constat (2026-12-01, depuis le chantier `bilan-chapitre`)

Admin › Utilisateurs : cliquer la croix d'une classe archivait bien l'inscription (vérifié en prod), mais
l'étiquette restait, même après rechargement. Six lectures des classes d'un élève ne filtraient pas
`status = 'active'` : `add-to-class`, `remove-from-class`, `users/[id]` (PATCH), `class-students`,
`search-users/pending`, et la fonction SQL `search_users_unaccent`.

## Question d'accès (tranchée par David le 2026-12-01 : « je valide »)

- Qui lit quoi de nouveau ? Personne ; la fonction reste admin seul et rend moins.
- Qui ne lit plus ? L'admin ne voit plus, dans la fiche, les classes quittées (historique gardé en base).
