---
title: Chantier classiques-tspe-equations-differentielles — grands classiques de « Équations différentielles » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-equations-differentielles — grands classiques de « Équations différentielles » (Tle spé)

## Reprendre ici

- **État** : les deux fiches rédigées et relues, simulation et essai local verts, PR ouverte (`feat/classiques-tspe-equations-differentielles`).
- **Prochaine action** : après le `--publier` de David, contrôler en base, faire les PDF (`scripts/fiches/regen-depuis-base.ts`),
  clore le lot (`classiques-lots.md`, `fiches-exercices.md` § 1, journal archivé).
- **En attente de David** : une fois la PR mergée, depuis le dépôt principal à jour,
  `! pnpm classiques:creer data/fiches/classiques-tspe-equations-differentielles --publier`.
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
- Pêche (P03) : prises proportionnelles à chaque population, même coefficient p ; « une part égale » était faux pour p = 1.
- Résultats admis et annoncés dans l'énoncé : retour des populations à leur départ (P03) ; route du chien dérivable, et son
  abscisse prend toutes les valeurs de ]0 ; 1] (P04).
- Écarts au plan gardés (« Grands classiques ») : doublement de la courbe (C01), fonction nulle et programme d'Euler (C02),
  réservoir trouvé vide (C05) dans la seule version guidée ; valeurs d'`euler` données dans l'énoncé.
- Populations observées de C02 : ordres de grandeur connus, sans source citée.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (4 exercices, 2 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
