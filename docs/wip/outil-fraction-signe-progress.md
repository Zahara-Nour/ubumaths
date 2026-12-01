---
title: Lot d'outils fraction-signe (outil n° 113)
date: 2026-12-02
status: phase 0 de l'outil 113 posée, en attente de David
---

# Lot `fraction-signe`

## Reprendre ici

_Mis à jour le 2026-12-02, ouverture du lot._

- **État** : phase 0 de l'outil 113 envoyée à David (§ 1) · **Prochaine action** : sa réponse, puis tests rouges
- **En attente de David** : les 4 questions du § 1
- **Pièges en cours** : aucun
- **Worktree / branche** : `../ubumaths-wt-outil-fraction-signe`, `feat/outil-fraction-signe`

## 1. Outil 113 : fraction irréductible, signe devant, décimal refusé (2026-12-02)

Ligne d'`outils-manquants.md` § 1 ; origine : revue du lot `automatismes-lycee-geometrie` (journal
archivé § 6), modèles 2-249 `a692569a` v8 et 5-047 `d4f38d30` v6.

Sonde du 2026-12-02 (`judgeRequiredForm`), outil toujours manquant :

| Réponse          | `exactReduced`   | `fraction`                                   |
| ---------------- | ---------------- | -------------------------------------------- |
| `-\frac{12}{5}`  | juste            | **refusé** (signe devant = pas une division) |
| `\frac{-12}{5}`  | juste            | juste                                        |
| `\frac{12}{-5}`  | refusé (calcul)  | juste                                        |
| `-2{,}4`         | **juste**        | refusé                                       |
| `-\frac{24}{10}` | refusé (réduire) | refusé                                       |
| `-2-\frac{2}{5}` | refusé (calcul)  | refusé                                       |

Aucune des deux ne fait « fraction irréductible, quel que soit le signe, décimal refusé ».

Proposition (phase 0) : nouvelle forme exigée `reducedFraction`, éditeur « Fraction irréductible »,
fichier `questions/reduced-fraction-form.ts` ; `fraction` et `exactReduced` inchangées. Les modèles
2-249 v8 et 5-047 v6 ne font pas partie du lot (règle de la skill).

Questions posées à David : voir le message du 2026-12-02 (signe au dénominateur, entier, parenthèses,
message du décimal).
