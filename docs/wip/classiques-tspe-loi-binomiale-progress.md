# Chantier classiques-tspe-loi-binomiale — grands classiques de « Loi binomiale » (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : les deux fiches écrites, 74 pages relues (deux langues), simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge, contrôle en base (deux fiches en brouillon, 8 exercices, 3 sections, 2 mentions
  « grand classique »), PDF par `regen-depuis-base.ts`, puis clôture.
- **En attente de David** : après le merge et `git pull`, depuis le dépôt principal :
  `! pnpm classiques:creer data/fiches/classiques-tspe-loi-binomiale --publier`.
- **Pièges** : `E(X) = np` n'est vu qu'au chapitre suivant ; C02, C04 et C06 partagent la majorité, garder leurs angles distincts.
- **Worktree** : `../ubumaths-wt-classiques-tspe-loi-binomiale`, branche `feat/classiques-tspe-loi-binomiale`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout : six classiques, deux sujets « Vers le supérieur ».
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
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
