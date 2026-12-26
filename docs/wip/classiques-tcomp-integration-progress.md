---
title: Chantier classiques-tcomp-integration — grands classiques d'« Intégration » (Terminale complémentaires)
date: 2026-12-26
status: en cours
---

# Chantier classiques-tcomp-integration — grands classiques d'« Intégration » (Terminale complémentaires)

## Reprendre ici

- **État** : PR #4658 mergée le 2026-12-26 ; les fiches ne sont pas encore en base de prod.
- **Prochaine action** : après l'écriture par David, contrôler en base (5 exercices, 3 sections, brouillon), puis les PDF
  (`scripts/fiches/regen-depuis-base.ts`, regarder la source du tableau de Gini, retouchée après la relecture), puis clôture.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tcomp-integration --publier`, depuis le dépôt principal.
- **Pièges** : ni intégration par parties, ni dérivée de √u, ni volume par intégrale sans l'expliquer ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : retiré au merge ; la suite se fait dans le dépôt principal.

## Décisions

- Contenu : [liste de la Terminale complémentaires](classiques-liste-tcomp.md), en entier, sans ajout : quatre classiques, un sujet « Vers le
  supérieur ». Sources et plan : `data/fiches/classiques-tcomp-integration/`.
- Gini : mêmes données Insee 2024 que la courbe de Lorenz (chapitre de convexité), déjà contrôlées ; aucun indice officiel cité.
- Simpson : absent des points du programme, donc `note` (hors programme), pas de points.

## Relevé en base (prod, 2026-12-26)

- Aucun des cinq sujets n'existe ; rien à marquer. Voisins, à ne pas refaire : la courbe de Lorenz `3b8e401a`, Archimède et la parabole `7f287849`,
  Monte-Carlo `521d5f07`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4658)
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture (David)

- **Tonneaux de Kepler**, version guidée : 19 sous-questions. Pour alléger, couper d'abord 5) d).
- **Approcher π**, version guidée : longue. À couper d'abord : la question 6 (cordes et tangentes), ou 4) c).
- **Aire sous l'hyperbole**, version guidée : 2) c) est la question la plus abstraite de la fiche.
- **Indice de Gini** : 15 sous-questions en version guidée ; la question 5 de la version autonome en réunit quatre.
- Mise en page : le tableau de l'Insee est coupé entre deux colonnes du PDF, avec son en-tête répété.

## Écarts au plan

- Hyperbole : Brouncker absent de la version autonome ; borne basse 0,634 (arrondie par défaut).
- Approcher π : on admet que l'arc est sous ses tangentes et que la fonction est continue ; environ 185 000 rectangles.
- Gini : x e^(x−1) absent de la version autonome ; cas n = 20 ajouté pour interpréter la limite.
- Surplus : la question « Compter » est absente de la version autonome.
