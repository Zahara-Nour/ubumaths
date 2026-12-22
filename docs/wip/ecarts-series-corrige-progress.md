# Lot d'écarts `series-corrige` — journal

## Reprendre ici

- **État** : V340 corrigé dans le contenu (pas dans le rendu), migration générée, test d'intégration vert ; pas encore de PR.
- **Prochaine action** : réponse de David sur la garde de `checkTemplate` et sur `db:migrate`, puis PR.
- **En attente de David** : (1) garde qui refuse une étape « {{solution:html}} » collée à un mot ? (2) `db:migrate` après le merge, ou par lui ? (3) les 3 brouillons de la prod (4e ratios : 7f5677fb, b37659eb, f0171440 ; sources corrigées, base non touchée) : `create-questions --mettre-a-jour` du lot `4e-series-ratios` avant de les publier.
- **Pièges** : la migration fait 6 Mo (287 modèles, contenu exact relevé en prod le 2026-12-22) ; un modèle retouché en prod d'ici le `db:migrate` la fait échouer en entier (garde) → la régénérer. Diff > 20 000 lignes → merge à la main, pas `pr:merger`.
- **Worktree** : `../ubumaths-wt-ecarts-series-corrige`, branche `fix/ecarts-series-corrige`.

## Écarts du lot

| Écart | Sujet                                                       | État                        |
| ----- | ----------------------------------------------------------- | --------------------------- |
| V340  | `{{solution:html}}` collé au texte qui suit dans un corrigé | contenu corrigé, PR à venir |

## Journal

### 2026-12-22 — V340

- **Constat** : la correction d'un vrai/faux commence par `{{solution:html}}` suivi de l'explication, sans séparateur ; le résolveur (`correction-resolver.ts`) remplace par le texte du bon choix → « FauxUne probabilité… », à l'écran (carte de correction) comme au PDF. Origine : les générateurs des séries (`docs/wip/questions/*.py`, `'{{solution:html}}' + steps[0]`).
- **Décision de David** : modèles propres plutôt qu'un patch du rendu ; séparateur « . » → `{{solution:html}}. Une probabilité…` (« Faux. Une probabilité… »).
- **Règle appliquée** : étape qui commence par `{{solution:html}}`, suivi (espaces éventuelles comprises) d'autre chose que `.` `,` `;` `:` `!` `?` `)` → `{{solution:html}}. `. Ailleurs (milieu de phrase) : aucune occurrence collée en prod.
- **Prod (lecture, 2026-12-22)** : 287 modèles publiés, 1086 étapes ; 3 brouillons (12 étapes) non migrés.
- **Fait** : `scripts/questions/series-corrige/` (export de la prod, corrigé) → `supabase/migrations/20261222083757_questions_series_corrige_contenu.sql` + fixture ; 286 fichiers sources des lots de `scripts/questions/` corrigés (1086 occurrences, 0 restante) ; 103 générateurs `docs/wip/questions/*.py` corrigés. `migrations-contenu-publie.test.ts` vert (758 tests).
- **Après merge de `origin/main`** (59 commits) : 7 sources neuves (`4e-series-ratios`, `5e-series-equations`) et leurs 2 générateurs, encore collés → corrigés ; la prod n'a pas bougé (287 publiés, 3 brouillons : les ratios de 4e).
