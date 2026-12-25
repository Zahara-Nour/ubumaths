# Chantier classiques-tspe-limites-fonctions — grands classiques de « Limites de fonctions » (Tle spé)

## Reprendre ici

- **État** : #4599 mergée ; fiches rédigées et relues (français et anglais), simulation et essai local réussis. Rien en prod.
- **Prochaine action** : après le `--publier` de David, contrôle en base (6 sujets, sections, brouillon), PDF par
  `scripts/fiches/regen-depuis-base.ts`, ligne du lot dans `classiques-lots.md`, `fiches-exercices.md` § 1, archivage.
- **En attente de David** : après le merge, depuis le dépôt principal à jour,
  `! pnpm classiques:creer data/fiches/classiques-tspe-limites-fonctions --publier`.
- **Pièges** : `\varepsilon` fait échouer tout le PDF (écrire `\epsilon`) ; `git add -f` sur un dossier embarque les PDF et les images : nommer les sources ; `--publier` est réservé à David.
- **Worktree** : `../ubumaths-wt-classiques-tspe-limites-fonctions`, branche `feat/classiques-tspe-limites-fonctions`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-limites-fonctions/`.
- « Les asymptotes obliques » sont un approfondissement du programme (TSPE-406, TSPE-584) : une note, sans point, comme « Les suites
  adjacentes » du chapitre précédent. À confirmer par David à la relecture.
- Titre de C04 raccourci : « exp(−1/x), plus plate en 0 que toutes les puissances ».

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe (titres et énoncés). Rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
