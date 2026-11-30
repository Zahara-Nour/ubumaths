---
title: Lot d'outils barres-echelles (outil 36)
date: 2026-11-30
status: fait, outil 36 livré (#3469)
---

# Lot `barres-echelles` : outil 36

## Reprendre ici

_Mis à jour le 2026-11-30, après #3469._

- **État** : outil 36 livré (#3469), lot fini ; `outils-lots.md` et `outils-manquants.md` à jour. · **Prochaine
  action** : aucune dans ce lot ; retouche des modèles CM1-135 et CM2-121 (grandes échelles) à faire par le chantier
  des modèles. · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** : retirés.

## Revue (2026-11-30)

`code-reviewer` (Sonnet) : rien de bloquant. Mineurs laissés : une barre posée à un pas fin (347 avec l'échelle 10)
reste telle quand l'élève passe à une échelle au pas plus gros (100) ; elle est fausse de toute façon et ▲ ▼ la
recalent. Choisir 10 avec des données > 100 donne un pas de 1 ; l'échelle est déjà comptée fausse.

## Phase 0 (validée le 2026-11-30)

Outil 36 d'`outils-manquants.md` : échelles 20, 25, 50, 100 de ` ```barres ` `axe: à choisir` (CM1-135, CM2-121).

- Boutons selon les données : toutes ≤ 100 → **1 · 2 · 5 · 10** (inchangé, modèles CE2 en prod identiques) ; une
  donnée > 100 → **10 · 20 · 25 · 50 · 100**. Données jusqu'à 1 000.
- Pas de ▲ ▼ et de l'aimant selon l'échelle : 1, 2, 5, 10 → 1 ; 20 → 2 ; 25 → 5 ; 50 → 5 ; 100 → 10. Données
  multiples du pas de l'échelle juste, sinon erreur d'aperçu.
- Phrases de la correction inchangées ; syntaxe d'auteur inchangée ; axe écrit + `placer:` reste ≤ 100 ; PDF inchangé.
- Précision prise en codant : quand l'élève choisit une échelle plus grande que la juste (100 au lieu de 50), le pas
  reste celui de l'échelle juste s'il est plus fin (min des deux) : sinon une barre à 345 serait inatteignable et la
  barre compterait faux en plus de l'échelle.
