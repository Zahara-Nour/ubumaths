---
title: Chantier outil-duree-composee — case « durée composée » en jours, semaines, mois, années (outil 69)
date: 2026-11-30
status: phase 0 envoyée à David, en attente
---

# Chantier outil-duree-composee

## Reprendre ici

_Mis à jour le 2026-11-30, à l'ouverture._

- **État** : lot réservé (`pnpm outils lancer`), phase 0 de l'outil 69 envoyée · **Prochaine action** : tests
  rouges dès la réponse de David · **En attente de David** : questions A à D de la phase 0 ci-dessous ·
  **Pièges en cours** : dans `mathAST/units/definitions.ts`, `mois` = 30 j et `an` = 365 j, donc 3 ans ≠ 36 mois
  par le chemin ordinaire · **Worktree / branche** : `../ubumaths-wt-outil-duree-composee`, `feat/outil-duree-composee`

## Outil 69

Ligne d'`outils-manquants.md` : la case à unité lit `2 h 15 min` (`units/composite-duration.ts`, h, min, s
seulement) ; `2 j 5 h`, `6 semaines 3 j`, `3 ans 5 mois` ne se lisent pas. Besoin : 6-159, modèle N3 du chantier
`idees-6e-durees` (journal archivé, Q2 : une case par unité en attendant cet outil).

Constat dans le code (2026-11-30) : le parseur d'unités connaît déjà `j`, `semaine`, `mois` (30 j), `an` (365 j)
et les pluriels `jours`, `semaines`, `ans` ; c'est la lecture en plusieurs termes et le jugement de la forme qui
manquent, et les touches du clavier (seulement s, min, h).

## Phase 0 (envoyée le 2026-11-30)

Voir le message à David ; réponses à recopier ici.
