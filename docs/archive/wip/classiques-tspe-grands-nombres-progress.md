---
title: Chantier classiques-tspe-grands-nombres — grands classiques de « Loi des grands nombres » (Tle spé)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-tspe-grands-nombres — grands classiques de « Loi des grands nombres » (Tle spé)

## Reprendre ici

- **État** : clos. #4618 mergée, fiches écrites en prod en brouillon le 2026-12-25 : « Grands classiques » `defe173b`
  (2 sections, 5 exercices), « Pour aller plus loin » `53a81cb0` (2 sections, 2 exercices). 8 PDF (énoncé et corrigé, FR et EN)
  régénérés depuis la base, sans débord, mêmes nombres de pages que ceux relus.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier les brouillons (points à regarder ci-dessous).
- **Pièges** : la notion de l'arbre est « Sommes et concentration » : les fiches s'appellent « Sommes et concentration · … ».
- **Worktree** : retiré au merge ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de Tle spé](../../wip/classiques-liste-tspe.md), en entier, sans ajout : cinq classiques, deux sujets « Pour aller plus loin »
  (théorème central limite ; aiguille de Buffon). Sources et plan : `data/fiches/classiques-tspe-grands-nombres/`.
- Théorème central limite et aiguille de Buffon : hors programme, donc note, sans point.

## Pour la relecture de David

- Exercices longs. À couper d'abord : théorème central limite guidé, 4) d) ou 6) f) ; Sicherman guidé, question 5 ; roulette guidée, question 2.
- Faits historiques vérifiés dans une source le 2026-12-25 :
  - Sicherman : lettre du 27 janvier 1977 à Gardner, publiée en février 1978 (sicherman.net/sdice.html) ; énoncé corrigé, 1978 → 1977.
  - Barbier : article de 1860 (numdam JMPA_1860_2_5__273_0) ; il attribue à Bertrand le passage par l'espérance, d'où « publie » et non « due à ».
  - Buffon 1777 (traduction de Hey et al.), Lazzarini 1901 (source secondaire), Literary Digest 1936 (Lohr et Brick 2017) : énoncés exacts.
- Sondage : « p = 0,5 est le cas le plus défavorable » est admis dans l'énoncé ; contrôlé par le calcul pour n = 1 000 et 1 100.

## Relevé en base (prod, 2026-12-25)

- Aucun des sept sujets n'existe, rien à marquer. Voisins à ne pas refaire : « L'inégalité de Bienaymé-Tchebychev » `df69748b` (1re), « Les dérangements »
  `72bb695c`, « Doubler sa mise à chaque perte » `28d8b90c`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (2 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR mergée
- [x] `--publier` par David, contrôle en base et PDF
