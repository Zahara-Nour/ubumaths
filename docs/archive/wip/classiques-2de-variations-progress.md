---
title: Chantier classiques-2de-variations — grands classiques de « Repérer un maximum » (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-variations — grands classiques de « Repérer un maximum : variations et extrémums » (2de)

## Reprendre ici

- **État** : clos. #4634 mergée, deux fiches écrites en prod en brouillon le 2026-12-25 : « Extremums · Grands classiques » `51391aea` et « Extremums · Pour aller plus loin » `1a21dedc` (2 sections et 2 exercices chacune). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les deux brouillons.
- **Pièges** : chapitre avant « fonctions de référence » (ni parabole, ni variations de la fonction carré) ; « Généralités sur les fonctions · … » est déjà pris en 2de,
  d'où la notion « extremums » ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : deux classiques, un sujet « Vers la 1re », un sujet « Au-delà ».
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
- [x] PR mergée (#4634)
- [x] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 894 assertions (classiques), 2035 (plus loin) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord ; pages relues en
  français et en anglais.
- La boîte : six passages par deux faces (deux par longueur √85, √97, √109), tous traités.
- Pas vu : l'affichage à l'écran dans l'application.
