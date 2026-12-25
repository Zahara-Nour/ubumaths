---
title: Chantier classiques-tcomp-suites — grands classiques des suites (Terminale complémentaires)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tcomp-suites — grands classiques de « Suivre une évolution jusqu'à l'équilibre » (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : conventions, plan et rangement écrits ; rédaction en cours (un agent par fiche).
- **Prochaine action** : relire les écarts des agents, puis `pnpm fiche:verifier` et relecture des pages.
- **En attente de David** : rien.
- **Pièges** : ni récurrence ni logarithme (hors programme, ou chapitre suivant) ; `fiche:verifier` depuis le worktree :
  `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-tcomp-suites`, branche `feat/classiques-tcomp-suites`.

## Décisions

- Contenu : [liste de Tle comp.](classiques-liste-tcomp.md), en entier, sans ajout : quatre classiques, un « Vers le supérieur ».
- Les chaînes de Markov sont au programme de Terminale expertes : points TEXP, et l'énoncé explique toute la notion.
- « Lynx et lièvres » : suites au mois (cycle d'environ dix ans et demi) ; le modèle différentiel existe déjà en Tle spé.

## Relevé en base (prod, 2026-12-25)

- Aucun des cinq sujets n'existe. Voisin : « Proies et prédateurs » `3bd789ad` (Tle spé, équations différentielles). Rien à marquer.

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction « Grands classiques » (4 exercices, 4 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
