---
title: Chantier classiques-tcomp-loi-binomiale — grands classiques de « Loi binomiale » (Terminale complémentaires)
date: 2026-12-26
status: PR ouverte
---

# Chantier classiques-tcomp-loi-binomiale — grands classiques de « Loi binomiale » (Terminale complémentaires)

## Reprendre ici

- **État** : 3 classiques et 1 « Vers le supérieur » rédigés, pages relues dans les deux langues, simulation et essai local réussis ; PR ouverte.
- **Prochaine action** : PR mergée, `--publier` par David, puis contrôle en base, PDF, clôture.
- **En attente de David** : rien.
- **Pièges** : ni factorielle, ni loi des grands nombres, ni Bienaymé-Tchebychev (Terminale spécialité) ; E et σ de la loi binomiale : admis, disponibles.
- **Worktree** : `../ubumaths-wt-classiques-tcomp-loi-binomiale`, branche `feat/classiques-tcomp-loi-binomiale-sources` (#4656).

## Décisions

- Contenu : [liste de la Terminale complémentaires](classiques-liste-tcomp.md), en entier, sans ajout. Sources et plan :
  `data/fiches/classiques-tcomp-loi-binomiale/`.
- Intervalle de confiance : aucun point du programme ne le porte (« fourchette de sondage » n'est qu'un problème possible) ; donc une note, comme la loi de Poisson en Terminale spécialité.
- Faits vérifiés à la source : données d'Arbuthnot (82 années), arrêt Castaneda contre Partida (note 17), article de Fisher de 1936 (201 sur 600, 222.5 attendus).

## À regarder à la relecture

- C01 guidée est la plus longue (5 questions) : la question 5 (garçons pour 100 filles) est celle à couper s'il le faut.
- C02 : sujet judiciaire réel ; l'énoncé s'en tient aux chiffres, et le corrigé dit ce que le calcul ne prouve pas.
- P01 : la phrase fausse « p a 95 % de chances d'être dans l'intervalle » est donnée à corriger, dans les deux versions.

## Relevé en base (prod, 2026-12-26)

- Aucun des quatre sujets n'existe. Voisin : « Combien de personnes interroger pour un sondage ? » (Terminale spécialité, par Bienaymé-Tchebychev). À marquer : « Le dé est-il truqué ? » `44ea008c`.

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction « Grands classiques » (3 exercices, 3 variantes autonomes), pages relues
- [x] Rédaction « Pour aller plus loin » (1 exercice, 1 variante autonome), pages relues
- [x] Simulation, essai local
- [x] PR
- [ ] `--publier` par David, contrôle en base et PDF
