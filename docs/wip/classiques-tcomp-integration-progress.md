---
title: Chantier classiques-tcomp-integration — grands classiques d'« Intégration » (Terminale complémentaires)
date: 2026-12-26
status: en cours
---

# Chantier classiques-tcomp-integration — grands classiques d'« Intégration » (Terminale complémentaires)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction des deux fiches en cours.
- **Prochaine action** : relire les pages, simuler (`pnpm classiques:creer`), essai local, PR.
- **En attente de David** : rien.
- **Pièges** : ni intégration par parties, ni dérivée de √u, ni volume par intégrale sans l'expliquer ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-tcomp-integration`, branche `feat/classiques-tcomp-integration`.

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
- [ ] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
