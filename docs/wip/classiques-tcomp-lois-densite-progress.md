---
title: Chantier classiques-tcomp-lois-densite — grands classiques des lois à densité (Terminale complémentaires)
date: 2026-12-26
status: en cours — fiches écrites, relues et simulées le 2026-12-26 ; publication par David
---

# Chantier classiques-tcomp-lois-densite — grands classiques de « Modéliser une durée aléatoire » (Tle comp.)

## Reprendre ici

- **État** : les deux fiches (7 exercices, 14 variantes, FR et EN) sont écrites et relues page par page ; simulation prod et essai local réussis.
- **Prochaine action** : après le merge et `--publier`, contrôle en base et PDF, puis clôture (ids dans `fiches-exercices.md` et `classiques-lots.md`).
- **En attente de David** : lancer `pnpm classiques:creer data/fiches/classiques-tcomp-lois-densite --publier` depuis le dépôt principal, après le merge.
- **Pièges** : `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ; ne jamais `git add -f` un
  dossier entier (PDF et PNG).
- **Worktree** : `../ubumaths-wt-classiques-tcomp-lois-densite`, branche `feat/classiques-tcomp-lois-densite`.

## Décisions

- Contenu : [liste de la Terminale complémentaires](classiques-liste-tcomp.md), en entier, sans ajout : cinq classiques, un « Vers le supérieur », un
  « Au-delà ». Sources et plan : `data/fiches/classiques-tcomp-lois-densite/`.
- Fiches rangées sous « loi uniforme continue » et « loi exponentielle » : titre composé « Probabilités · … », les deux notions imprimées dessous.

## Relevé en base (prod, 2026-12-26)

- Aucun exercice sur les lois à densité ; rien à marquer, rien à ne pas refaire.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture

- **Titre** « Probabilités · … » : l'arbre n'a pas de notion « lois à densité » ; l'application prend donc le nom de la branche.
- **Durées** des versions guidées, estimées à vue : C01 1 h 10, C02 1 h 20, C03 1 h 15, C04 1 h 10, C05 1 h 20, P01 1 h 30, P02 1 h 30 à 1 h 45.
  Pour alléger, C02 question 5 et C03 question 6 se retirent sans rien casser.
- **Admis dans l'énoncé** : C03, l'attente moyenne en pondérant par les probabilités ; C04 et C05, la probabilité comme rapport d'aires, puis la
  moyenne par une intégrale.
- **P02, question 2 a)** : justifiée par l'observation, sans démonstration.
- Points retirés du plan : TCOMP-253 (C01 vérifie une solution, il ne résout pas) et TCOMP-302 (C03 ne calcule aucune probabilité conditionnelle).
- Au PDF, les bornes des intégrales sont petites dans les calculs alignés (V394). Défaut inscrit pendant ce lot : V412 (borne nommée d).
