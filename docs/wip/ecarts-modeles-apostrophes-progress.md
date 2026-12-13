# Chantier `ecarts-modeles-apostrophes` — lot d'écarts V282

## Reprendre ici

_Mis à jour le 2026-12-13, après #3964._

- **État** : #3964 mergée (générateurs corrigés, 2 migrations de contenu, 21 + 11 modèles). Audit
  sans finding bloquant ; rejeu des 40 modèles avec le code de `origin/production` : tous
  importables. Seules ces 2 migrations sont en attente en prod (`migration list --linked`).
- **Prochaine action** : `pnpm db:migrate` depuis le dépôt principal ; vérifier qu'aucun « absent,
  saute » n'apparaît et qu'aucun modèle ne garde `\'` ; barrer V282 ; clore le lot.
- **En attente de David** : autoriser `pnpm db:migrate` (bloqué par la vérification automatique).
- **Pièges en cours** : aucun.
- **Worktree / branche** : retirés par `pr:merger`.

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
