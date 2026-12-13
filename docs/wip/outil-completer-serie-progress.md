---
title: Lot d'outils completer-serie (n° 123)
date: 2026-12-13
status: phase 0 envoyée, en attente de David
---

# Lot `completer-serie` — outil n° 123

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture du lot._

- **État** : lot réservé, worktree créé, phase 0 de l'outil 123 envoyée à David · **Prochaine action** : après
  sa réponse, tests rouges dans `scripts/__tests__/series-chapitre.test.ts`, puis le script ·
  **En attente de David** : réponse à la phase 0 (ci-dessous) · **Pièges en cours** : une série utilisée par une
  évaluation est verrouillée en base (code `UBS01`), l'écriture y sera refusée · **Worktree / branche** :
  `../ubumaths-wt-outil-completer-serie`, `feat/outil-completer-serie`.

---

## Outil 123 : compléter une série déjà enregistrée depuis le fichier du chapitre

Ligne d'`outils-manquants.md` : `creer-series-chapitre.ts` ajoute des modèles (en tête, ou à une place donnée) à
une série de Préparation déjà en base, au lieu de signaler l'écart ; écriture en prod par David, simulation
d'abord. Décidé par David le 2026-12-13 : le fichier reste la référence, pas de retouche dans l'appli.

Aujourd'hui : une série déjà enregistrée n'est jamais modifiée ; un écart de composition est signalé
(`⚠️ … la base diffère du fichier (items)`), à corriger dans l'appli.

### Phase 0 (envoyée le 2026-12-13)

Proposition : pas de syntaxe neuve. On ajoute les modèles dans la liste `items` du fichier, à la place voulue
(en tête ou ailleurs) ; le script compare la base au fichier.

- **Nominal** : la série en base a les modèles B, C ; le fichier dit A, B, C. Simulation : « à compléter :
  - 1 modèle en tête (A) ». Avec `--publier` : la série est réécrite A, B, C. Les élèves qui la lancent ensuite
    ont une question de plus ; un résultat déjà obtenu reste.
- **Limite** : ajout au milieu (B, A, C) ou à la fin : accepté de même, la place est celle du fichier.
- **Refus (rien n'est écrit pour cette série, l'écart reste signalé)** : un modèle de la base absent du fichier,
  ordre des modèles de la base changé, réglages d'un modèle de la base changés (nombre, délai, variations) — ce
  sont des retraits ou des retouches, pas des ajouts ; série verrouillée par une évaluation.

Questions posées : (1) seulement les séries de Préparation, ou toutes ? (2) les titres, types, notions restent
seulement signalés ?
