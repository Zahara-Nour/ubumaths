# Chantier classiques-1spe-produit-scalaire — grands classiques du produit scalaire (1re spé)

## Reprendre ici

- **État** : les deux fiches sont rédigées et relues page par page (FR, EN), simulation sur la prod et essai local
  réussis ; PR de contenu ouverte.
- **Prochaine action** : après le merge, `--publier` par David, puis contrôle en base, PDF depuis la base, clôture du lot
  (`classiques-lots.md`, inventaire de `fiches-exercices.md`, journal archivé).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-1spe-produit-scalaire --publier`, depuis le dépôt
  principal, après le merge et `git pull`.
- **Pièges** : `scripts/fiches/.venv` propre au worktree (pymupdf **et** sympy).
- **Worktree** : `../ubumaths-wt-classiques-1spe-produit-scalaire`, branche `feat/classiques-1spe-produit-scalaire`.

## Décisions

- Contenu : [liste de 1re spé](classiques-liste-1spe.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-1spe-produit-scalaire/`.
- « Le barycentre » reste dans « Au-delà du programme » (liste validée) mais porte ses points de Terminale spécialité
  (TSPE-340, 341, 554, approfondissements), comme Cardan au second degré. À confirmer par David à la relecture.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit titres n'existe. À marquer : Viviani, hauteurs concourantes, Cauchy-Schwarz, parallélogramme et losange.
- Notion unique des fiches : « Produit scalaire ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques », pages relues (4 exercices, 4 variantes autonomes)
- [x] Rédaction « Pour aller plus loin », pages relues (4 exercices, 1 variante autonome)
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Rendu PDF

- V380 (chapeau d'angle décalé dans les corrigés) : évité dans « Grands classiques » (angles α, β, γ), laissé dans « Pour
  aller plus loin ». Les flèches de vecteurs y sont courtes pour la même raison (police Chiphre Math), lisibles.
