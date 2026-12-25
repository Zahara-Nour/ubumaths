---
title: Chantier classiques-2de-information-chiffree — grands classiques de « Mesurer une hausse ou une baisse » (2de)
date: 2026-12-25
status: rédigé, PR à merger, publication par David
---

# Chantier classiques-2de-information-chiffree — grands classiques de « Mesurer une hausse ou une baisse : l'information chiffrée » (2de)

## Reprendre ici

- **État** : fiche rédigée, relue, simulée et essayée en local ; PR à ouvrir puis à merger.
- **Prochaine action** : après le merge et `git pull`, David lance `--publier` ; ensuite contrôle en base, PDF par `regen-depuis-base.ts`, lot clos.
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-2de-information-chiffree --publier`, depuis le dépôt principal, une fois la PR mergée.
- **Pièges** : un seul script commun, ne pas le modifier ; `fiche:verifier` depuis le worktree : `PYTHON_FICHES=<dépôt principal>/scripts/fiches/.venv/bin/python` ;
  ne jamais `git add -f` un dossier entier (PDF et PNG) ; `--publier` : David seul.
- **Worktree** : `../ubumaths-wt-classiques-2de-information-chiffree`, branche `feat/classiques-2de-information-chiffree`.

## Décisions

- Contenu : [liste de 2de](classiques-liste-2de.md), en entier, sans ajout : trois classiques, **aucun « Pour aller plus loin »**, donc une seule fiche.
- Deux notions (pourcentages, évolutions) → titre composé « Proportionnalité · Grands classiques » (confirmé par la simulation).

## Relevé en base (prod, 2026-12-25)

- Aucun des trois sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Augmentations et réductions » `c0942507`, « Évolutions — séries 1 et 2 »
  `c9266ff6` et `fc1b2aaa`, « Proportions et pourcentages — séries 1 et 2 » `42c9791d` et `1470c43d`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (3 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Vérifications (2026-12-25)

- `assert_all.py` : 987 assertions ; `check:ubumark` : 1646 formules, 0 problème ; `fiche:verifier` : 4 PDF, 0 débord (énoncé 5 p., corrigé 11 p.).
- Toutes les pages relues, français et anglais. Simulation sur la prod et essai local réussis. Pas vu : l'affichage à l'écran dans l'application.

## Écarts au plan (acceptés)

- C01 : lettres p et q pour le sens de variation (a et b servent à la question 4) ; le cas a < 50 abordé par l'exemple 40.
- C02 : l'écart est nommé sans lettre ; l'énoncé ne dit jamais que les volumes sont égaux.
- C03 : l'énoncé ne donne ni 1.02^35, ni 7.1 et 7.2 ; croissance de la puissance 10 admise en mots.
- Anglais : variables Python gardées en français, avec leur sens en anglais.

## Pour la relecture de David

- Versions guidées longues : C02 a 26 sous-questions, C03 en a 21. La plus difficile : C02 question 5 (recommencer la manœuvre).
