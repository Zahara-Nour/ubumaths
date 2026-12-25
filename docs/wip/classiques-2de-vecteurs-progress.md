---
title: Chantier classiques-2de-vecteurs — grands classiques de « Décrire un déplacement » (2de)
date: 2026-12-25
status: en cours
---

# Chantier classiques-2de-vecteurs — grands classiques de « Décrire un déplacement : les vecteurs » (2de)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : deux fiches rédigées et relues (FR, EN), simulation sur la prod et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge, David lance `--publier` ; puis contrôle en base, PDF depuis la base, clôture du lot.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-2de-vecteurs --publier`, depuis le dépôt principal, après `git pull`.
- **Pièges** : chapitre **avant** « droites » (aucune équation de droite) ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-2de-vecteurs`, branche `feat/classiques-2de-vecteurs`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : cinq classiques, un sujet « Au-delà ».
- Ceva et Ménélaüs : note hors programme, sans point.

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Le théorème de Varignon dans l'espace » `8752aa65`, « Le barycentre » `58d8a329`,
  « Le centre de gravité d'un triangle » `47644c81`, « Le trajet du maître-nageur » `ccfdbf95`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 5437 assertions (classiques), 3378 (plus loin) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord ; énoncés relus en français
  et en anglais, corrigés relus en français (pages) et en anglais (texte des versions guidées, une partie des pages).
- Pas vu : l'affichage à l'écran dans l'application.

## À signaler à David pour sa relecture

- P01 guidée est longue (environ 2 pages et demie) : trois outils y sont expliqués. La réciproque de Ménélaüs n'est démontrée que dans la guidée.
- C04 : le quart de tour d'un vecteur est justifié par le déplacement et une figure, sans démonstration.
- C05 : la preuve de la plus petite dérive (question 5) demande de développer deux carrés avec des décimaux.
- Corrigés PDF : flèches de vecteurs trop courtes, défaut connu du générateur (V383), pas du contenu.
