---
title: Lot d'écarts mathast-solveur
date: 2026-12-06
status: phase 0 posée, en attente de David
---

# Lot `mathast-solveur`

## Reprendre ici

_Mis à jour le 2026-12-06, avant la première PR._

- **État** : les 11 écarts (V141, V142, V145, V146, V147, V148, V149, V150, V164, V197, V198) revérifiés à la sonde le 2026-12-06 : tous encore vrais. Phase 0 posée à David dans le message de la session (comportements attendus, un exemple par écart).
- **Prochaine action** : réponses de David → tests de preuve rouges, puis corrections, V164 en premier (David, 2026-12-01).
- **En attente de David** : questions 2 à 11 de la phase 0 (V164 et socle validés).
- **Pièges en cours** : sonder par `pnpm math` (conduite de l'Atelier) ; `pi` est refusé, taper `\pi` ou `π`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-solveur` · `fix/ecarts-mathast-solveur`.

## Sonde du 2026-12-06 (avant tout code)

| Écart | Saisie                            | Réponse aujourd'hui                      |
| ----- | --------------------------------- | ---------------------------------------- |
| V164  | `.résoudre (x-50)*e^(-x) > 0`     | S = ∅                                    |
| V141  | `.résoudre sqrt(x+a)=1`           | contradictoire (S = ∅)                   |
| V142  | `.résoudre x-x=a`, `0x=a`         | contradictoire (S = ∅)                   |
| V145  | `.résoudre tan(x) + 1/tan(x) = 2` | S = {π/4}                                |
| V146  | `.domaine tan(2(x+1))`            | ℝ \ {-0,2146018366… + k·1,5707963…}      |
| V147  | `.résoudre sqrt(x-2)*cos(x)=0`    | S = {2 ; π/2 + kπ}                       |
| V148  | `.résoudre tan(x-1)*sin(2x-2)=0`  | S = {1 + kπ/2}                           |
| V149  | `.résoudre sin(x)/x=0`            | S = {π}                                  |
| V150  | `.résoudre abs(1/x)=2`            | « Je n'ai pas su lire cette expression » |
| V197  | `.résoudre 1/(x^3-3x+1)>0`        | bornes à 16 chiffres                     |
| V198  | `.variations sin(x^2)`            | 3 points critiques sur ℝ                 |

Cas voisins déjà justes (repères) : `.résoudre sqrt(x)=a` → S = {a²}, si a ≥ 0 ; `.résoudre a*x=1` →
« Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. »

## Phase 0

Questions posées le 2026-12-06 (réponses à recopier ici) :

- **V164 et socle du module de signe — validé par David le 2026-12-06** : dans ce lot,
  (1) signe lu facteur par facteur quand un facteur d'un produit ou d'un quotient résiste aux
  règles (au lieu d'échantillonner le produit entier, dont les valeurs passent sous 10⁻¹⁰) ;
  (2) brancher `signOfSum` (écrit, jamais appelé : `interval-sign.ts` rend « inconnu » pour toute
  somme) ; (3) ajouter « positif ou nul / négatif ou nul » en interne, pour que x⁴ + eˣ > 0 se
  démontre sans les zéros ; (4) règles affine (signe de a à droite de la racine) et trinôme (signe
  de a hors des racines, Δ < 0 : partout).
- **Chantier à part, validé le 2026-12-06** (phase 0 propre, exemples d'étapes à valider) : étapes
  « comme en classe » dans `pedagogical-solve/` pour le produit par une exponentielle, le tableau
  de signes d'un produit de facteurs, « somme de positifs ». Fonctions bornées (2 + sin x) :
  plus tard, aucun cas d'élève.
- Questions 2 à 11 (V141, V142, V145 à V150, V197, V198) : **sans réponse**, à reposer.

## Journal
