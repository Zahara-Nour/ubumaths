---
title: Chantier classiques-tspe-espace-vecteurs — grands classiques des vecteurs de l'espace (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-espace-vecteurs — grands classiques des vecteurs de l'espace (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : les deux fiches sont écrites et relues page par page (FR, EN) ; simulation sur la prod et `--essai-local` réussis.
- **Prochaine action** : après le merge et l'écriture par David, contrôle en base et PDF (`regen-depuis-base.ts`), puis clôture (skill
  `/classiques-chapitre`, § 5).
- **En attente de David** : `! pnpm classiques:creer data/fiches/classiques-tspe-espace-vecteurs --publier`, depuis le dépôt principal, après
  le merge et `git pull`.
- **Pièges** : ni produit scalaire ni équation de plan (chapitres suivants) ; titre composé sur la sous-notion « vecteurs de l'espace »,
  pour laisser « Espace » au lot `tspe-espace-equations`.
- **Worktree** : `../ubumaths-wt-classiques-tspe-espace-vecteurs`, branche `feat/classiques-tspe-espace-vecteurs`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout : cinq classiques, trois sujets « Pour aller plus loin ».
  Sources et plan : `data/fiches/classiques-tspe-espace-vecteurs/`.
- Barycentre pondéré : approfondissement (TSPE-340), déjà traité en 1re dans le plan ; ici, « centre de gravité » seulement.
- Hypercube : les dénombrements viennent du chapitre « dénombrement », vu avant.

## Relevé en base (prod, 2026-12-25)

- Aucun des huit sujets n'existe (titres et énoncés). Rien à marquer « grand classique » dans ce chapitre.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (3 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## À signaler à David pour sa relecture

- C03, C04 et C05 guidées sont longues ; en C04 (volumes), le découpage du cube en trois morceaux se lit sur la figure, sans démonstration.
- P02, question 3 (cas général de Desargues) est la plus abstraite ; le dessin de P03 s'appuie sur quatre couleurs.
- Corrigés PDF : flèches de vecteurs trop courtes, défaut connu du générateur (V383), pas du contenu.
