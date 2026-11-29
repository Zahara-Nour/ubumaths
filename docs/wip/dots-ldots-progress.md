# Chantier `dots-ldots`

## Reprendre ici

_Mis à jour le 2026-11-29, migration générée, preuve et audit en cours._

- **État** : 20 modèles publiés en prod portent 34 `\dots` ; exportés dans `scripts/questions/dots-ldots/`, remplacés (16 `\cdots`, 18 `\ldots`), specs vertes, migration `20261129175715_questions_dots_ldots_contenu.sql` commitée.
- **Prochaine action** : preuve rouge/verte de la migration (pile de test prise par une autre session : attente) + `security-auditor` → base locale (`db:a-jour`) et vue à l'écran de 2-3 modèles → PR → merge → `db:migrate` → vérifier 0 `\dots` en prod → verser le journal.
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
