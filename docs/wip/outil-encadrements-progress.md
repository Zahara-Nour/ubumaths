---
title: Lot d'outils « encadrements » (n° 81, puis 80)
date: 2026-12-01
status: phase 0 de l'outil 81 envoyée, en attente de David
---

# Lot `encadrements` — journal

## Reprendre ici

_Mis à jour le 2026-12-01, à l'ouverture._

- **État** : outil 81 (encadrement à l'envers) vérifié manquant ; phase 0 envoyée à David.
- **Prochaine action** : réponse de David → tests rouges → code (mathAST, équivalence des inégalités).
- **En attente de David** : phase 0 du 81 (voir § Outil 81).
- **Pièges en cours** : lot mathAST (règle 1 d'`outils-lots.md`).
- **Worktree / branche** : `../ubumaths-wt-outil-encadrements` · `feat/outil-encadrements`.

## Lot

Outils de [outils-manquants.md](outils-manquants.md) : 81 (encadrement écrit à l'envers, modèle
b720edd7 v5), puis 80 (règle de validation sur deux cases, modèle 7d411132). Décision d'origine :
[journal idees-format archivé](../archive/wip/idees-format/idees-format-progress.md) § Passe 2
tranchée (« plus tard » le 2026-11-28, repris par la décision du 2026-11-30 : tout faire).

## Outil 81 — encadrement écrit à l'envers

Mesure du 2026-12-01 (`validateAnswer`, réponse attendue `-2<x\leqslant 3`) :

| Réponse tapée     | Verdict aujourd'hui |
| ----------------- | ------------------- |
| `-2<x\leqslant 3` | juste               |
| `3\geqslant x>-2` | **refusée**         |
| `3>x>-2`          | refusée (attendu)   |
| `-2<x<3`          | refusée (attendu)   |

Même chose pour une inégalité simple : attendu `x\leqslant 3`, `3\geqslant x` est **refusée**.
