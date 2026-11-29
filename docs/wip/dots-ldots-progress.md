# Chantier `dots-ldots`

## Reprendre ici

_Mis à jour le 2026-11-29, après #3411 (mergée, migration PAS encore jouée en prod)._

- **État** : #3411 mergée (20 modèles, 34 `\dots` → 16 `\cdots` + 18 `\ldots`) ; migration `20261129175715_questions_dots_ldots_contenu.sql` prête, 4 conditions réunies (accès : personne ; preuve rouge faite ; `security-auditor` sans finding ; additive avec rollback).
- **Prochaine action** : `db:migrate` dès que `migration list --linked` ne montre plus QUE `20261129175715` (ou que David accepte de tout pousser) → vérifier en prod 0 `\dots` dans `question_templates` → verser le journal (`docs/archive/wip/dots-ldots/`).
- **En attente de David** : au merge, 5 migrations d'autres chantiers aussi en attente (`idees-6e-espace` 180111, `idees-6e-mediatrices` 180441, 2-497 181251, `idees-6e-donnees` 181411 + 181420) : `db:migrate` les pousserait toutes → pas joué.
- **Pièges en cours** : `db:migrate` pousse TOUTES les migrations en attente ; la garde refuse si un des 20 modèles a changé en prod entre-temps (régénérer depuis un nouvel export).
- **Worktree / branche** : aucun (retirés par `pr:merger`).

---

## Historique

### 2026-11-29 — origine

Trouvé en vérifiant à l'écran 834c734f v6 (chantier `idees-2de-calcul-litteral`, #3401) : `x=\dots`
rendu en commande brute ; corrigé là-bas en `\ldots`. 64 autres `\dots` dans `scripts/questions/`.

### 2026-11-29 — remplacement

- Prod (lecture) : 20 modèles, tous `published`, 34 `\dots` (variations ; aucun dans une réponse
  attendue). Fichiers de `scripts/questions/` pas fiables (copies multiples) → export de prod
  (`export-question-templates.ts`).
- Règle : `\cdots` si le caractère suivant est `+ < > =` ou le précédent `< >` (sommes, chaînes
  d'inégalités) ; `\ldots` sinon (listes, ensembles, cases de tableau, « sous la forme $1+\ldots$ »).
  34 choix relus un par un ; diff : 26 lignes, ne diffèrent que par `\dots`.
- Rendu hors écran : Typst (`\ldots` → …, `\cdots` → `dots.c`), lecture à voix haute : les deux connus.
- `question:specs` : 20/20 importables, tous les tirages réussis.
- Preuve : `migrations-contenu-publie` 523 verts ; 5 rouges sans le corps ; verts après restauration
  (`cmp`). `security-auditor` : aucun finding (ni faible).
- Base locale : migration jouée ; 18 des 20 modèles présents (333c2268, 5a0a2ea8 absents en local :
  sautés). 7 `\dots` restent en local dans des brouillons « essai local » qui n'existent pas en prod.
- Rendu : `\ldots` vu à l'écran (cases du tableau de f3addbe3) ; `\dots` vu brut dans le brouillon
  local 929518d9 ; `convertLatexToMarkup` de MathLive : `\dots` → `ML__error`, `\cdots` et
  `\ldots` sans erreur dans chaque contexte du lot (somme, chaîne d'inégalités, ensemble, `x=`).
  L'aperçu de `/dev/modeles` n'affiche pas les étapes `steps` après une réponse fausse (2ffa6d80).
- #3411 mergée. `db:migrate` NON joué : 5 migrations d'autres chantiers en attente au même moment.
