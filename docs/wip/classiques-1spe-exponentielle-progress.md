---
title: Grands classiques — la fonction exponentielle, 1re spécialité
date: 2026-12-24
status: en cours
---

# Chantier classiques-1spe-exponentielle

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : 9 exercices (deux fiches, deux langues) mergés par #4571 ; simulation sur la prod réussie depuis `main`. Rien n'est
  encore écrit en prod.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-1spe-exponentielle --publier`, depuis le dépôt
  principal. À savoir avant : l'exercice sur Bernoulli recoupe en partie « Un encadrement du nombre e » `94ab6221`.
- **Prochaine action** (après ce geste) : vérifier en base (9 exercices, sections, brouillon, 2 tags), PDF par
  `scripts/fiches/regen-depuis-base.ts`, `fait (#4571, date)` dans `classiques-lots.md`, archiver ce journal.
- **Pièges** : `PYTHON_FICHES=<venv>/bin/python` (PyMuPDF et sympy) pour `pnpm fiche:verifier`.
- **Worktree / branche** : retirés au merge.

## Contenu

- **Grands classiques** (5) : méthode d'Euler, unicité, intérêts de Bernoulli, carbone 14, chaînette.
- **Pour aller plus loin** (4) : cloche de Gauss, croissance comparée ; e et les factorielles, irrationalité de e.
- **À marquer** : `52fa13d4`, `5fa9d234`.

## Journal

- 2026-12-24 : « Un encadrement du nombre e » `94ab6221` (déjà en base, fiche Applications et une fiche publiée) couvre une
  partie du classique n° 3, ce que le relevé de la liste n'avait pas vu. La liste étant validée en entier, le n° 3 s'écrit sous
  un autre angle : intérêts de Bernoulli, erreur en 3/n, panne des flottants. À signaler à David.
- 2026-12-24 : contrôles passés : 274 et 823 assertions, `check:ubumark` à 0 problème, 0 débord, toutes les pages relues.
  Carbone 14 : l'argument de `age` s'appelle `r`, car `p` désigne déjà la fonction.
