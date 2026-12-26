---
title: Chantier classiques-2de-droites — grands classiques des équations de droites (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-droites — grands classiques de « Décrire une droite par un calcul : les équations de droites » (2de)

## Reprendre ici

- **État** : clos. #4638 mergée, deux fiches écrites en prod en brouillon le 2026-12-25 : « Équations de droites · Grands classiques » `4cc3ec27` (2 sections, 4 ex.) et « Équations de droites · Pour aller plus loin » `5aa0b5b9` (1 section, 2 ex.). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les deux brouillons.
- **Pièges** : notion « équations de droites » seule (titre composé) ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré après le merge ; la clôture est de la doc, sur `main`.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : quatre classiques, deux sujets « Au-delà ».
- Programmation linéaire et théorème de Pick : note hors programme, sans point.

- Trains de Marey : tout dépassement est interdit, même en gare ; sinon le départ au plus tôt (9 h 40) n'était pas
  déterminé (un départ à 8 h 50 rattrape le train 1 en gare C).

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe (titres et énoncés). Rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4638, 2026-12-25)
- [x] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 9361 assertions (classiques), 5503 (plus loin) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord ;
  pages relues en français et en anglais.
- Pas vu : l'affichage à l'écran dans l'application (surtout le trait épais du carré manquant, qui doit cacher la fente).
