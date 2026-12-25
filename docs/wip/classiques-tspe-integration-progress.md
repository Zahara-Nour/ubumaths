---
title: Chantier classiques-tspe-integration — grands classiques de « Calcul intégral » (Tle spé)
date: 2026-12-25
status: en cours
---

# Chantier classiques-tspe-integration — grands classiques de « Calcul intégral » (Tle spé)

## Reprendre ici

- **État** : conventions, plan et rangement écrits, résultats vérifiés par le calcul ; rédaction à lancer.
- **Prochaine action** : un agent `pedagogy-expert` par fiche, puis relecture des pages.
- **En attente de David** : rien.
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
- [ ] Rédaction « Grands classiques » (5 exercices, 5 variantes autonomes), pages relues
- [ ] Rédaction « Pour aller plus loin » (5 exercices, 3 variantes autonomes), pages relues
- [ ] Simulation, essai local
- [ ] PR mergée
- [ ] `--publier` par David, contrôle en base et PDF
