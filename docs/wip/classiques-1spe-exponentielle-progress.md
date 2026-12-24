---
title: Grands classiques — la fonction exponentielle, 1re spécialité
date: 2026-12-24
status: en cours
---

# Chantier classiques-1spe-exponentielle

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : 9 exercices rédigés et relus (deux fiches, deux langues), simulation sur la prod et essai local réussis ; PR de
  contenu ouverte.
- **Prochaine action** : merger la PR dès la CI verte, puis `git pull` du dépôt principal.
- **En attente de David** : après le merge, `! pnpm classiques:creer data/fiches/classiques-1spe-exponentielle --publier`
  depuis le dépôt principal. Ensuite : vérifier en base, PDF par `regen-depuis-base.ts`, tableau des lots, archivage.
- **Pièges** : PyMuPDF et sympy ne sont pas dans le worktree : `PYTHON_FICHES=<venv>/bin/python`.
- **Worktree / branche** : `ubumaths-wt-classiques-1spe-exponentielle`, `feat/classiques-1spe-exponentielle`.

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
