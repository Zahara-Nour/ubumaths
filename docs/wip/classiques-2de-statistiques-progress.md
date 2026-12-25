---
title: Chantier classiques-2de-statistiques — grands classiques de « Comparer deux séries » (2de)
date: 2026-12-25
status: rédaction en cours
---

# Chantier classiques-2de-statistiques — grands classiques de « Comparer deux séries : moyenne, médiane, dispersion » (2de)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction des 5 exercices en cours.
- **Prochaine action** : `assert_all.py`, `check:ubumark`, `fiche:verifier`, relecture des pages, simulation, essai local, PR.
- **En attente de David** : rien.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ;
  ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **Worktree** : `../ubumaths-wt-classiques-2de-statistiques`, branche `feat/classiques-2de-statistiques`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : cinq classiques, **aucun « Pour aller plus loin »**, donc une seule fiche.
- L'arrêt de bus passe avant Anscombe dans la fiche (même section, du plus simple au plus long) : seul l'ordre change.

## Relevé en base (prod, 2026-12-25)

- Aucun des cinq sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Statistiques — séries 1 et 2 » `3f39ad96` et `d2006a22`, « La moyenne géométrique ne
  dépasse jamais la moyenne arithmétique » `79e349cd`.

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction (5 exercices, 5 variantes autonomes), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
