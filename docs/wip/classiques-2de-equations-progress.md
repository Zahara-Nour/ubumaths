---
title: Chantier classiques-2de-equations — grands classiques des équations (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-equations — grands classiques des équations (2de)

## Reprendre ici

- **État** : deux fiches rédigées et relues page par page (6 exercices, 12 variantes, FR et EN) ; simulation sur la prod et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge et l'écriture par David, contrôler en base, régénérer les PDF, clore le lot.
- **En attente de David** : `pnpm classiques:creer data/fiches/classiques-2de-equations --publier`, depuis le dépôt principal, après le merge.
- **Pièges** : une seule notion (« Équations : premier degré »), sinon le titre devient « Algèbre · … » ; ni f(x), ni système, ni liste Python ;
  `fiche:verifier` : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier.
- **Worktree** : `../ubumaths-wt-classiques-2de-equations`, branche `feat/classiques-2de-equations`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : cinq classiques, un sujet « Au-delà ».
- « Les cent volailles » : équations diophantiennes, au programme de maths expertes → note, sans point.

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe (titres et énoncés). Rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
