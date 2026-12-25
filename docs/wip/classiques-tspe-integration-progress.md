---
title: Chantier classiques-tspe-integration — grands classiques de « Calcul intégral » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-integration — grands classiques de « Calcul intégral » (Tle spé)

## Reprendre ici

- **État** : les deux fiches sont écrites et relues (toutes les pages, deux langues) ; simulation sur la prod et essai local réussis ; PR ouverte.
- **Prochaine action** : après le merge, David lance `! pnpm classiques:creer data/fiches/classiques-tspe-integration --publier` (dépôt principal, après `git pull`) ; ensuite contrôle en base, PDF, clôture du lot.
- **En attente de David** : la commande `--publier`.
- **Pièges** : le venv des fiches est dans le dépôt principal (`PYTHON_FICHES=…`), sans sympy ; `\varphi` et `\varepsilon` cassent le PDF.
- **Worktree** : `../ubumaths-wt-classiques-tspe-integration`, branche `feat/classiques-tspe-integration`.

## Décisions

- Contenu : [liste de Tle spé](classiques-liste-tspe.md), en entier, sans ajout. Sources et plan : `data/fiches/classiques-tspe-integration/`.
- Volume par tranches (boule, trompette, Gauss) : hors programme, la formule est expliquée et donnée dans chaque énoncé qui s'en sert.
- Encadrement de H(n) : approfondissement du programme (TSPE-497), donc ce point n'est pas posé ; l'exercice porte les points d'intégration qu'il travaille.
- Série harmonique : ni doublement, ni livres empilés, ni constante d'Euler (déjà dans deux autres exercices).

## Relevé en base (prod, 2026-12-25)

- Aucun des dix titres n'existe. À marquer : `90488f8c` « Suite définie par une intégrale ».

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (5 exercices, 3 variantes autonomes), pages relues
- [x] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF

## Remarques pour la relecture de David

- Énoncés longs, avec la question à retirer si besoin : la boule guidée (2) c) ou 3) b)), la série harmonique guidée (3), les sommes de Riemann guidées (6), l'intégrale de Gauss (5) b)).
- Défauts du générateur PDF, sans toucher au contenu : intégrales petites au fil du texte et dans un `align*`.
