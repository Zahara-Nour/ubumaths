# Lot d'écarts `series-corrige` — journal

## Reprendre ici

- **État** : #4430 mergée et migrée (286 modèles) ; #4435 (3 ratios de 4e) mergée, migration `20261222113804` **pas encore poussée**.
- **Prochaine action** : `db:migrate` quand la migration `20261222113015_questions_5_series_equations_rangement_tags.sql` (session `series-5e-equations-rangement`) est passée ou que David dit de pousser les deux ; puis relire la prod (0 publié refusé par la garde) et clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : (1) go pour `db:migrate` à côté de la migration de la session 5e équations ; (2) 4 brouillons de 5e équations collés : la session `series-5e-equations-rangement` merge `origin/main` puis `create-questions --mettre-a-jour` depuis son worktree (les fichiers de `main` n'ont pas les id).
- **Pièges** : `db:migrate` pousse tout : `migration list --linked` d'abord.
- **Worktree** : retiré ; clôture depuis le dépôt principal (doc).

## Écarts du lot

| Écart | Sujet                                                       | État                                |
| ----- | ----------------------------------------------------------- | ----------------------------------- |
| V340  | `{{solution:html}}` collé au texte qui suit dans un corrigé | contenu corrigé + garde, PR à venir |

## Journal

### 2026-12-22 — V340

- **Constat** : la correction d'un vrai/faux commence par `{{solution:html}}` suivi de l'explication, sans séparateur ; le résolveur (`correction-resolver.ts`) remplace par le texte du bon choix → « FauxUne probabilité… », à l'écran (carte de correction) comme au PDF. Origine : les générateurs des séries (`docs/wip/questions/*.py`, `'{{solution:html}}' + steps[0]`).
- **Décision de David** : modèles propres plutôt qu'un patch du rendu ; séparateur « . » → `{{solution:html}}. Une probabilité…` (« Faux. Une probabilité… »).
- **Règle appliquée** : étape qui commence par `{{solution:html}}`, suivi (espaces éventuelles comprises) d'autre chose que `.` `,` `;` `:` `!` `?` `)` → `{{solution:html}}. `. Ailleurs (milieu de phrase) : aucune occurrence collée en prod.
- **Prod (lecture, 2026-12-22)** : 287 modèles publiés, 1086 étapes ; 3 brouillons (12 étapes) non migrés.
- **Fait** : `scripts/questions/series-corrige/` (export de la prod, corrigé) → `supabase/migrations/20261222083757_questions_series_corrige_contenu.sql` + fixture ; 286 fichiers sources des lots de `scripts/questions/` corrigés (1086 occurrences, 0 restante) ; 103 générateurs `docs/wip/questions/*.py` corrigés. `migrations-contenu-publie.test.ts` vert (758 tests).
- **Après merge de `origin/main`** (59 commits) : 7 sources neuves (`4e-series-ratios`, `5e-series-equations`) et leurs 2 générateurs, encore collés → corrigés ; la prod n'a pas bougé (287 publiés, 3 brouillons : les ratios de 4e).
- **Garde** (David : « fais les 2 », 2026-12-22) : `checkTemplate` refuse une étape qui commence par `{{solution:html}}` collé (mot, formule, guillemet) ou suivi d'une espace et d'une majuscule. **Piège trouvé par la garde** : « Trouver un diviseur » (71621ba5) écrit `{{solution:html}} est un diviseur de …` (réponse sujet de la phrase, correct) ; ma 1re règle y avait mis un point → rendu, retiré du lot, migration régénérée (286 modèles) ; espace + minuscule ou formule laissé par la garde. Balayage de `scripts/`, `data/`, `tests/` : 0 étape refusée. Tests : garde 8 verts, `review/` + publication 1428 verts, intégration 758 verts, `check:incremental` 0.
- **Revue** (`code-reviewer`, Sonnet) : aucun bloquant. Mineur 1 corrigé : la garde laissait passer `{{solution:html}} $a^0=1$ : …` (espace + formule qui ouvre une phrase) ; refusé désormais, sauf formule qui prolonge la réponse (`=`, `<`, `>`, `~`, `\,`, `\unit`, `\%`, `\approx`, `\text`). Mineur 2 (unité collée `{{solution:html}}%` refusée) : aucun cas, laissé. Balayage : 0 refus ; tests 1430 verts.
- **#4430 mergée, `db:migrate` passé** (2026-12-22, seule migration en attente) : en prod, 1083 étapes en `{{solution:html}}. `, 71621ba5 intact. **Restaient** : les 3 ratios de 4e, publiés par leur session après mon relevé (contenu collé) → 2e migration `20261222113804_questions_series_corrige_ratios_contenu.sql` (lot `scripts/questions/series-corrige-ratios/`) ; 4 brouillons de 5e équations créés à 11 h 29 depuis des fichiers encore collés (e2df5822, dcaf2d65, a12a2a11, 3031dc6b) → `create-questions --mettre-a-jour` du lot `5e-series-equations` par David avant publication (sources corrigées sur `main`).
