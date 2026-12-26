---
title: Chantier classiques-2de-nombres-reels — grands classiques de « Situer et encadrer un nombre » (2de)
date: 2026-12-25
status: clos le 2026-12-25
---

# Chantier classiques-2de-nombres-reels — grands classiques de « Situer et encadrer un nombre : les nombres réels » (2de)

## Reprendre ici

- **État** : lot clos. #4623 mergée, fiches `11f9a6bc` et `c2167fb5` en brouillon en prod, contrôlées en base ; 12 PDF régénérés depuis la base, sans débord.
- **Prochaine action** : aucune pour la session.
- **En attente de David** : relecture et publication des deux brouillons.
- **Pièges** : l'inégalité des moyennes et les lunules sont réservées à `2de-calcul-algebrique` : ne pas les traiter.
- **Worktree** : retiré.

## Décisions

- Contenu : [liste de 2de](../../wip/classiques-liste-2de.md), en entier, sans ajout. Sources et plan : `data/fiches/classiques-2de-nombres-reels/`.
- « Pour aller plus loin » : une seule section, « Au-delà du programme » (la liste n'a rien « Vers la 1re » dans ce chapitre).

## Relevé en base (prod, 2026-12-25)

- Aucun des six sujets n'existe ; rien à marquer. Voisins à ne pas refaire : « Deux irrationnels de produit entier » `62c800f1`, « Deux irrationnels de
  produit irrationnel » `c0f51946`, « Le produit de deux irrationnels » `78452f65`, « Un cercle de périmètre rationnel » `b90a0da1`, « Le rectangle d'or » `265170a1`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4623)
- [x] `--publier` par David, contrôle en base et PDF

## Remarques pour la relecture de David

- Questions à retirer si un énoncé est trop long : feuille A4 guidée (6, pliage et format Letter), spirale guidée (6, le raccourci), √a guidé (3, l'autre preuve), 0,999… guidé (6, le nombre irrationnel).
- Admis dans les énoncés : le calcul sur les écritures illimitées (décaler, soustraire) ; tout rationnel a une écriture qui finit par se répéter (guidée) ; L/2 < ℓ pour le format A.
- Défauts du générateur PDF, sans toucher au contenu : V401 (formule maigre dans du gras) ; inscrits pendant ce lot : V404 (`\cfrac`), V405 (petites fractions dans un `align*` sans « = »).
