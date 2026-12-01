---
title: Chantier ecarts-mathast-trigo — journal
date: 2026-11-29
status: en cours
---

# Chantier `ecarts-mathast-trigo`

## Reprendre ici

_Mis à jour le 2026-12-01, phase 0 close._

- **État** : lot réservé ([ecarts-lots](ecarts-lots.md)), écarts V88, V89, V90, V91, L64, L69 · **Prochaine action** : coder dès les réponses de phase 0 (tests d'abord) · **En attente de David** : rien (phase 0 tranchée, voir Historique) · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-trigo`, `fix/ecarts-mathast-trigo`

## Écarts du lot

- L64 · simplifier cot x
- L69 · simplifier cos(0,5π)x donne 0 sans aucune étape
- V88 · sin(−(π/6)) s'arrête sur −sin((π/6)) avec une double parenthèse, sans donner −1/2
- V89 · sin(π/3) + cos(π/6) + tan(7π/3) : période de tan faite dans l'étape des valeurs de sin et cos, étape suivante répétée
- V90 · cos(30° + 30°) s'arrête sur cos(60°) au lieu de 1/2
- V91 · cos(π/5)x = 1 : « On divise par cos(1/5 π) » au lieu de cos(π/5)

## Historique

### 2026-11-29 — vérification et phase 0

Les six écarts sont encore vrais (sondes par `runInput`) :

- V88 : `sin(−(π/6))` → une étape « sin est impaire », puis s'arrête sur `−sin((π/6))`.
- V89 : la 1re étape (valeurs de sin et cos) fait déjà `tan(7π/3) → tan(π/3)` ; l'étape « tan est π-périodique » montre la même ligne.
- V90 : `cos(30° + 30°)` → étape « on met au propre » vers `cos(60°)`, puis rien (la sortie texte dit pourtant 1/2).
- V91 : titre « On divise les deux membres par cos(1/5 π) ».
- L64 : `cot(x) sin(x)` reste tel quel, sans bouton (`cos x / sin x · sin x` a, lui, un bouton « cos x, pour sin x ≠ 0 »).
- L69 : `cos(0,5π)x` → 0 sans étape (`cos(π/2)x` en a deux).

Phase 0 posée à David (message de la session), réponses à recopier ici.

Réponses de David (2026-12-01), une question à la fois :

- **V88** (cas de revue, sans élève) : **(a)** corriger. « sin est impaire » → `−sin(π/6)` (une seule parenthèse), puis valeur remarquable → `−1/2`.
- **V89** : chaque étape ne fait que ce que dit son titre, ordre d'aujourd'hui : valeurs de sin et cos (tan intact) → « tan est π-périodique » → valeur de tan → on regroupe.
- **V90** : « on met au propre » → `cos(60°)`, puis « valeur remarquable : cos(60°) = 1/2 » → `1/2` ; degrés gardés, pas de passage par π/3.
- **V91** : `cos(π/5)` partout dans l'étape de division (titre et diviseur bleu), plus de `1/5 π`.
- **L64** : **(a)** même bouton que `cos(x)/sin(x) · sin(x)` : « cos(x), pour sin(x) ≠ 0 ».
- **L69** : trois étapes : 0,5π écrit en fraction → `cos(π/2)x` ; valeur remarquable → `0x` ; on met au propre → `0`.

Phase 0 close : les six écarts sont tranchés.
