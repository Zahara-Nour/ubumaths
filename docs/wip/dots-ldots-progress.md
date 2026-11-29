# Chantier `dots-ldots`

## Reprendre ici

_Mis à jour le 2026-11-29, preuves faites, PR à ouvrir._

- **État** : 20 modèles publiés en prod portent 34 `\dots` ; exportés dans `scripts/questions/dots-ldots/`, remplacés (16 `\cdots`, 18 `\ldots`), specs vertes, migration `20261129175715_questions_dots_ldots_contenu.sql` commitée.
- **Prochaine action** : PR → CI → merge → `db:migrate` (seule migration en attente ?) → vérifier 0 `\\dots` en prod → verser le journal.
- **En attente de David** : rien.
- **Pièges en cours** : `--dir` RELATIF pour `migration-contenu.ts` (sinon chemin de la machine dans la migration) ; après un commit, `MM` = index laissé par lint-staged → `git restore --staged` ; `migration list --linked` avant `db:migrate`.
- **Worktree / branche** : `ubumaths-wt-dots-ldots` · `fix/dots-ldots`.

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
