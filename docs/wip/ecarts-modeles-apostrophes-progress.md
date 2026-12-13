# Chantier `ecarts-modeles-apostrophes` — lot d'écarts V282

## Reprendre ici

_Mis à jour le 2026-12-13, avant la PR._

- **État** : cause trouvée et corrigée dans les générateurs ; JSON régénérés ; migration de contenu à fabriquer.
- **Prochaine action** : `migration-contenu.ts` sur les deux lots, test d'intégration, PR.
- **En attente de David** : rien.
- **Pièges en cours** : les JSON régénérés doivent passer par `pnpm format` (sinon diff de mise en forme sur 40 fichiers).
- **Worktree / branche** : `../ubumaths-wt-ecarts-modeles-apostrophes` · `fix/ecarts-modeles-apostrophes`.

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
