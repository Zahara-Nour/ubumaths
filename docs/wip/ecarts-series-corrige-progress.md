# Lot d'écarts `series-corrige` — journal

## Reprendre ici

- **État** : V340 corrigé dans le contenu + garde `checkTemplate` (`validators/solution-collee.ts`) ; migration `20261222111945_questions_series_corrige_contenu.sql` (286 modèles) ; PR à ouvrir.
- **Prochaine action** : PR, CI, merge (à la main : diff > 20 000 lignes), puis `pnpm db:migrate` depuis `main` (David d'accord, 2026-12-22).
- **En attente de David** : les 3 brouillons de la prod (4e ratios : 7f5677fb, b37659eb, f0171440 ; sources corrigées, base non touchée) : `create-questions --mettre-a-jour` du lot `4e-series-ratios` avant de les publier.
- **Pièges** : migration de 6 Mo, garde = contenu exact relevé en prod le 2026-12-22 ; un modèle retouché d'ici là la fait échouer en entier → la régénérer (`migration-contenu.ts --dir scripts/questions/series-corrige`). `db:migrate` pousse TOUTES les migrations en attente : regarder la liste avant.
- **Worktree** : `../ubumaths-wt-ecarts-series-corrige`, branche `fix/ecarts-series-corrige`.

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
