# Chantier `ecarts-modeles-apostrophes` — lot d'écarts V282

## Reprendre ici

_Mis à jour le 2026-12-13, lot clos._

- **État** : lot fini. #3964 mergée, migrations jouées en prod (`db:migrate` autorisé par David),
  0 modèle sur 3 600 avec `\'` en prod ; V282 barré.
- **Prochaine action** : aucune.

## Journal

### 2026-12-13 — cause

- V282 : 32 modèles publiés en prod montrent « d\'un », « l\'équation ».
- Cause : les générateurs écrivent les textes en chaînes brutes Python (`r'…\'…'`), qui gardent la
  barre oblique. Tous les générateurs de séries ont un filtre `sans_barre` (ou
  `sans_echappement`) appliqué dans `ecrire`, sauf deux : `series-tspe-suites.py` (21 modèles
  touchés) et `series-tspe-continuite-a.py` (11) — 32, le compte exact du registre.
- Correctif : même filtre ajouté aux deux ; JSON régénérés puis formatés : 32 fichiers, 106 lignes,
  vérifiés identiques à l'ancien contenu au remplacement `\'` → `'` près (comparaison JSON
  fichier par fichier). Aucune chaîne `\\'` légitime (LaTeX `\\` suivi d'une apostrophe) dans ces
  lots.
- Prod : modèles publiés → migration de contenu (`scripts/questions/migration-contenu.ts`), jamais
  d'écriture directe.

### 2026-12-13 — migrations

- `migration-contenu.ts` : `20261213092616_questions_tspe_series_suites_contenu.sql` (21 modèles)
  et `20261213092619_questions_tspe_series_continuite_a_contenu.sql` (11 modèles) ; les 8 autres
  modèles des deux lots sont identiques à la prod. Contenu seul, aucune règle d'accès touchée.
- `pnpm test:integration tests/integration/migrations-contenu-publie.test.ts` : 719 verts.

### 2026-12-13 — clôture

- `pnpm db:migrate` (autorisé par David) : les deux migrations appliquées, aucun « absent, saute ».
- Relevé en prod (lecture seule) : 3 600 modèles, aucun ne garde `\'` dans ses variations.
- V282 barré au registre, lot marqué fait.
