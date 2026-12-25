---
title: Chantier classiques-2de-variations — grands classiques de « Repérer un maximum » (2de)
date: 2026-12-25
status: rédaction en cours
---

# Chantier classiques-2de-variations — grands classiques de « Repérer un maximum : variations et extrémums » (2de)

## Reprendre ici

- **État** : les deux fiches rédigées et relues ; simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : merger la PR, puis donner à David `! pnpm classiques:creer data/fiches/classiques-2de-variations --publier`.
- **En attente de David** : rien.
- **Pièges** : chapitre avant « fonctions de référence » (ni parabole, ni variations de la fonction carré) ; « Généralités sur les fonctions · … » est déjà pris en 2de,
  d'où la notion « extremums » ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-2de-variations`, branche `feat/classiques-2de-variations`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : deux classiques, un sujet « Vers la 1re », un sujet « Au-delà ».
- Titre : notion « extremums » seule (avec « variations » en plus, le titre composé serait « Fonctions · … », trop large).
- Didon : note hors programme, sans point. Galilée : points de 1re spé, `explique`.

## Relevé en base (prod, 2026-12-25)

- Aucun des quatre sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Le plus grand enclos » `b8a52aaf`,
  « Un enclos le long d'un mur » `44fd8df7`, « Le symétrique d'un point et le plus court chemin » `c49ed26f`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (2 exercices, 2 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 894 assertions (classiques), 2035 (plus loin) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord ; pages relues en
  français et en anglais.
- La boîte : six passages par deux faces (deux par longueur √85, √97, √109), tous traités.
