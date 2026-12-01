# admin-classes-archivees — la classe quittée restait en étiquette dans la fiche de l'élève

## Reprendre ici

_Mis à jour le 2026-12-01, avant l'ouverture de la PR._

- **État** : correctif écrit, tests verts (unitaires + intégration rouge sans la migration, vert avec) · **Prochaine action** : revues (`code-reviewer` + `security-auditor`), PR, merge, puis `db:migrate` (migration additive, `CREATE OR REPLACE`) · **En attente de David** : rien (question d'accès tranchée) · **Pièges en cours** : aucun · **Worktree / branche** : `ubumaths-wt-admin-classes-archivees` · `fix/admin-classes-archivees`

---

## Constat (2026-12-01, depuis le chantier `bilan-chapitre`)

Admin › Utilisateurs : cliquer la croix d'une classe archivait bien l'inscription (vérifié en prod), mais
l'étiquette restait, même après rechargement. Six lectures des classes d'un élève ne filtraient pas
`status = 'active'` : `add-to-class`, `remove-from-class`, `users/[id]` (PATCH), `class-students`,
`search-users/pending`, et la fonction SQL `search_users_unaccent`.

## Question d'accès (tranchée par David le 2026-12-01 : « je valide »)

- Qui lit quoi de nouveau ? Personne ; la fonction reste admin seul et rend moins.
- Qui ne lit plus ? L'admin ne voit plus, dans la fiche, les classes quittées (historique gardé en base).
