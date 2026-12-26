---
title: Chantier classiques-1gen-exponentielles — grands classiques de « Fonctions exponentielles » (1re générale)
date: 2026-12-26
status: en cours
---

# Chantier classiques-1gen-exponentielles — grands classiques de « Évoluer en continu au même taux : les fonctions exponentielles » (1re générale)

## Reprendre ici

- **État** : 4 exercices (guidés et autonomes, français et anglais) rédigés, 32 pages relues, simulation et essai local réussis ; PR ouverte, merge dès que la CI est verte.
- **Prochaine action** : après le merge, `--publier` par David, puis contrôle en base, PDF (`scripts/fiches/regen-depuis-base.ts`) et clôture du lot.
- **En attente de David** : après le merge et `git pull`, depuis le dépôt principal : `! pnpm classiques:creer data/fiches/classiques-1gen-exponentielles --publier`.
- **Pièges** : ni logarithme ni nombre e en 1re générale ; seuils par essais à la calculatrice ; x ≥ 0.
- **Worktree** : `../ubumaths-wt-classiques-1gen-exponentielles`, branche `feat/classiques-1gen-exponentielles`.

## Décisions

- Contenu : [liste de la 1re générale](classiques-liste-1gen.md), en entier, sans ajout : quatre classiques, une seule fiche. Sources et plan : `data/fiches/classiques-1gen-exponentielles/`.
- Titre de la fiche avec deux notions (Fonction exponentielle, Évolutions) : la première seule donnerait le titre de la fiche de 1re spé.
- Demi-vie de la caféine : 4 h en moyenne, de 2 à 8 h (EFSA). Valeur du terrain de Manhattan : 1 740 milliards de dollars en 2014 (Barr, Smith, Kulkarni, 2018), arrondie à 1 700.
- Données d'Ebbinghaus contrôlées dans Murre et Dros, PLoS ONE, 2015, table 3 (la mesure à 9 h, 35.8 %, est omise : 6 colonnes au plus).
- Seuil de 30 mg et modèle des révisions : inventés, et dits tels.

## Relevé en base (prod, 2026-12-26)

- Aucun des quatre sujets n'existe ; rien à marquer. Voisins : « Intérêts composés ou simples », « Le vrai taux d'un crédit ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction (4 exercices, 4 variantes autonomes), pages relues
- [x] Simulation, essai local
- [x] PR
- [ ] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture

- **Durées (versions guidées, estimées, sans essai en classe)** : « 12 % par an » et « Ebbinghaus », 55 à 60 min ; Manhattan, 45 à 50 min ; le café, 50 à 55 min.
  Pour alléger : la question 6 de « 12 % par an » ; la troisième révision dans la question 4) b) d'Ebbinghaus.
- **Les plus délicats** : l'exposant 1/400 et l'écriture 1.7 × 10¹² (Manhattan, question 5) a)) ; le calcul littéral avec d (le café, version autonome, question 4) b)).
