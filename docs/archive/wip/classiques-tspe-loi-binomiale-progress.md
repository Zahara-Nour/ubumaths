---
title: Chantier classiques-tspe-loi-binomiale — grands classiques de « Loi binomiale » (Tle spé)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-tspe-loi-binomiale — grands classiques de « Loi binomiale » (Tle spé)

## Reprendre ici

- **État** : clos. #4613 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `9af03ff5`
  (6 exercices), « Pour aller plus loin » `d33aee46` (2 exercices) ; 2 exercices marqués « grand classique ». 8 PDF (énoncé et
  corrigé) régénérés depuis la base, même contenu que les pages relues.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons (points à regarder ci-dessous).
- **Pièges** : `E(X) = np` n'est vu qu'au chapitre suivant ; défauts de l'application inscrits : V391, V392.
- **Worktree** : encore en place, avec le lien non suivi `scripts/fiches/.venv` ; retrait en attente de l'accord de David.

## Décisions

- Contenu : [liste de Tle spé](../../wip/classiques-liste-tspe.md), en entier, sans ajout : six classiques, deux sujets « Vers le supérieur ».
  Sources et plan : `data/fiches/classiques-tspe-loi-binomiale/`.
- L'ordre des classiques suit deux sections (jeux ; décisions), pas l'ordre de la liste.
- Loi de Poisson : approfondissement du programme (TSPE-517), donc note, sans point, comme dans les chapitres précédents.

- C01 : question ajoutée (ajouter un dé ne fait jamais baisser la probabilité), sans quoi « 14 est le plus petit » n'est pas
  démontré. C04 : question ajoutée (rapport de deux différences successives), car le programme en a besoin.
- C06 : la probabilité d'erreur s'appelle `f(p)`, car `e` est lu comme le nombre d'Euler.

## À regarder à la relecture

- C02 guidée est la plus longue (6 questions) : la question 6 (programme) est celle à couper s'il le faut.
- C04, question 4) a) : le calcul sur les factorielles est le plus technique. P01 et P02 guidées sont denses.
- Défauts de l'application, au registre : V391 (combinaisons trop petites au PDF), V392 (`4!=24` lu « 4 ≠ 24 »).

## Relevé en base (prod, 2026-12-25)

- Aucun des huit sujets n'existe. À marquer : `20cb8e38` (surréservation), `ff4c9b15` (prélèvements mélangés, bac).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (6 exercices, 6 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée
- [x] `--publier` par David, contrôle en base et PDF
