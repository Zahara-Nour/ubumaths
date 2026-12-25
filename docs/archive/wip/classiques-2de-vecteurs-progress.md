---
title: Chantier classiques-2de-vecteurs — grands classiques de « Décrire un déplacement » (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-vecteurs — grands classiques de « Décrire un déplacement : les vecteurs » (2de)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : clos. #4639 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `b44fa1f5` (2 sections, 5 exercices), « Pour
  aller plus loin » `2950e478` (1 section, 1 exercice). 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons (« À signaler à David pour sa relecture »).
- **Pièges** : chapitre **avant** « droites » (aucune équation de droite) ; un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout : cinq classiques, un sujet « Au-delà ».
- Ceva et Ménélaüs : note hors programme, sans point.

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Le théorème de Varignon dans l'espace » `8752aa65`, « Le barycentre » `58d8a329`,
  « Le centre de gravité d'un triangle » `47644c81`, « Le trajet du maître-nageur » `ccfdbf95`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4639)
- [x] `--publier` par David, contrôle en base et PDF

## Vérifications

- `assert_all.py` : 5437 assertions (classiques), 3378 (plus loin) ; `check:ubumark` 0 problème ; `fiche:verifier` sans débord ; énoncés relus en français
  et en anglais, corrigés relus en français (pages) et en anglais (texte des versions guidées, une partie des pages).
- Pas vu : l'affichage à l'écran dans l'application.

## À signaler à David pour sa relecture

- P01 guidée est longue (environ 2 pages et demie) : trois outils y sont expliqués. La réciproque de Ménélaüs n'est démontrée que dans la guidée.
- C04 : le quart de tour d'un vecteur est justifié par le déplacement et une figure, sans démonstration.
- C05 : la preuve de la plus petite dérive (question 5) demande de développer deux carrés avec des décimaux.
- Corrigés PDF : flèches de vecteurs trop courtes, défaut connu du générateur (V383), pas du contenu.
