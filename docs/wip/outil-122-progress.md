# Chantier `outil-122` — étapes de `.simplifier` pour un calcul de nombres

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture du chantier._

- **État** : phase 0 écrite (§ 2), aucun code · **Prochaine action** : réponse de David à la phase 0, puis tests rouges · **En attente de David** : validation des comportements du § 2 et du découpage (§ 3) · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-outil-122`, `feat/outil-122`

## 1. L'outil

`docs/wip/outils-manquants.md` n° 122 (décision de David du 2026-12-13, `fusion-moteurs-progress.md` § 3.4 et 3.9) : sans étape du moteur pédagogique, `.simplifier` montre le nombre d'un calcul sans lettre, mais sans rien expliquer (`pedagogical-simplify/without-steps.ts`). L'outil : les étapes de ces calculs.

Mesuré le 2026-12-13 (`generatePedagogicalSimplifySteps`, `intent: 'auto'`, lycée) : **0 étape** pour `arctan(1)`, `arcsin(1/2)`, `1/(√2 − 1)`, `10!/6!`, `5!`, `binom(10, 2)`, `(3 + i)/(2 − i)`, `1/i`. Existe déjà : `cos(π/3)` → `1/2` (`cos-remarkable-value`), `1/√2` → `√2/2` (`tidy-terms`), `(3 + i)(2 + i)` → `5 + 5i` (3 étapes de développement). `rationalize-conjugate` a un libellé (`descriptions-fr.ts`, `intent-rules.ts`) mais aucune règle du moteur pédagogique ne l'émet.

Réponses actuelles (sans étape) : `arcsin(2)` et `arctan(2)` restent écrits ; `20!` reste écrit ; `binom(2, 5)` → `0` ; `(1 + i)/(1 − 2i)` → `−1/5 + 3/5 i` ; `1/∛2` reste écrit ; `1/(√3 − √2)` → `√2 + √3` ; `arccos(−1/2)` → `2π/3`.

## 2. Phase 0 (proposée le 2026-12-13, en attente)

Voir le message à David du 2026-12-13 ; copié ici après sa réponse.

## 3. Découpage

À valider.

## Historique

- 2026-12-13 : lot réservé (`d6c7edf44d`), worktree ouvert, mesure du § 1.
