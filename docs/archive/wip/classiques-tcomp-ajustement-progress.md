---
title: Chantier classiques-tcomp-ajustement — grands classiques de l'ajustement (Terminale complémentaires)
date: 2026-12-26
status: clos le 2026-12-26
---

# Chantier classiques-tcomp-ajustement — grands classiques de l'ajustement (Terminale complémentaires)

## Reprendre ici

- **État** : clos. #4665 mergée ; fiche écrite en prod en brouillon le 2026-12-26 : `10a887e4` (6 exercices, 3 sections). 6 PDF tirés de la prod, 0 débord.
- **Prochaine action** : aucune.
- **En attente de David** : relire et publier le brouillon (voir « À regarder à la relecture »).
- **Pièges** : pas de Σ ni de p-valeur ; `fiche:verifier` depuis le worktree avec `PYTHON_FICHES` ; ne jamais `git add -f` un dossier entier.
- **Worktree** : retiré ; la suite se fait depuis le dépôt principal.

## Décisions

- Contenu : [liste de la Terminale complémentaires](../../wip/classiques-liste-tcomp.md), en entier : six classiques, aucun sujet « Pour aller plus loin », donc une seule fiche.
- Titre composé : « Statistique à deux variables · Grands classiques » (nom de la notion dans l'arbre).

## Sources des données

- Moore : Wikipédia, « Transistor count » (relevé le 2026-12-26).
- Hubble : table 1 de l'article de 1929, 24 lignes contrôlées sur le scan.
- Zipf : comptage fait sur le texte Gutenberg n° 5097.
- Galton : 928 couples, jeu `HistData::Galton`, convertis en cm.
- Cigognes : table de Matthews (2000). Article non lisible en ligne ; les 17 lignes, saisies de mémoire, redonnent exactement les régressions publiées sur mpcm-evolution.com (dont celle à deux variables).

## Relevé en base (prod, 2026-12-26)

- Aucun des six sujets n'existe ; rien à marquer. Voisins : « Le quartet d'Anscombe » (2de), « La planche de Galton » (T spé, sans rapport avec les tailles).

## Découpage

- [x] Conventions, plan, rangement
- [x] Rédaction, pages relues
- [x] Simulation, essai local
- [x] PR mergée (#4665)
- [x] `--publier` par David, contrôle en base et PDF

## À regarder à la relecture (David)

- **Moindres carrés**, version guidée : 14 sous-questions ; la question 5 (cas général) est la plus abstraite. À couper d'abord : la question 6 (programme).
- **Hubble** (24 couples) et **cigognes** (17 lignes, trois listes) : saisie longue à la calculatrice.
- L'énoncé redonne les coefficients arrondis après la question qui les demande, pour que toute la classe ait les mêmes nombres.
- Sous les nuages de Hubble et de Zipf, l'équation affichée garde x et y : une phrase du corrigé le dit.
- Mise en page : quelques tableaux et le programme sont coupés entre deux colonnes du PDF.

## Écarts au plan

- Moore : le retard de 3,3 ans se trouve en cherchant l'année où le modèle atteint 28 milliards.
- Galton : la démonstration « produit des pentes = r² » n'est que dans la version guidée ; ordonnée 50,8 et non 50,9.
- Cigognes : la droite naissances / surface est donnée au corrigé guidé, pas demandée.
