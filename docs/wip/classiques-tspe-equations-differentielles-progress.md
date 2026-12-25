---
title: Chantier classiques-tspe-equations-differentielles — grands classiques de « Équations différentielles » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-equations-differentielles — grands classiques de « Équations différentielles » (Tle spé)

## Reprendre ici

- **État** : conventions, plan et rangement écrits ; rédaction en cours.
- **Prochaine action** : rédiger les deux fiches (un agent `pedagogy-expert` par fiche), relire les pages, simuler.
- **En attente de David** : rien.
- **Pièges** : `\varepsilon`, `\varphi` et `\lfloor` cassent le PDF ; pas d'intégrale (chapitre suivant) ; le venv du
  worktree (`scripts/fiches/.venv`, pymupdf et sympy) n'est pas versionné.
- **Worktree** : `../ubumaths-wt-classiques-tspe-equations-differentielles`, branche `feat/classiques-tspe-equations-differentielles`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tspe-equations-differentielles/`.
- y′ = y², la vidange et la goutte (frottement au carré) se ramènent à une équation du programme par une fonction auxiliaire **donnée** :
  points de Terminale, dont TSPE-473. Le ressort, sans connaissance exigible au programme, et la variation de la constante portent
  une note, sans point.

## Relevé en base (prod, 2026-12-25)

- Aucun des neuf sujets n'existe. À marquer : `0499f5f9` (équation logistique, bac).
- Voisins, non refaits : « Un bassin de truites pollué » (y′ = −0.005y + 6), « Le freinage d'un chariot de manège ».

## Découpage

- [x] Conventions, plan, rangement
- [ ] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (4 exercices, 2 variantes autonomes), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
