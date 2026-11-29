---
title: Écarts — lot mathast-second-degre
date: 2026-11-29
status: en cours
---

# Écarts — lot `mathast-second-degre`

## Reprendre ici

_Mis à jour le 2026-11-29, à l'ouverture du lot._

- **État** : preuves rejouées (8 rouges, aucune périmée) ; phase 0 validée par David ; correctifs en cours.
- **Écarts (8)** : V40, V93, V94, V95, V96, L70, L71, L120.
- **Prochaine action** : corriger les 8 écarts (agent `mathast-expert`), revue `code-reviewer` Opus, PR.
- **En attente de David** : rien pour l'instant.
- **Pièges en cours** : sondes par le chemin de l'Atelier (`runInput`), jamais `pnpm math` ; un seul lot mathAST à la fois.
- **Worktree / branche** : `../ubumaths-wt-ecarts-mathast-second-degre` · `fix/ecarts-mathast-second-degre`.

## Historique

- 2026-11-29 : lot pris, worktree ouvert.
- 2026-11-29 : preuves rejouées, toutes rouges (L70 : commande de preuve en échec).
- 2026-11-29 : **phase 0 validée par David** (« je valide ») :
  - V93 : `x² − 4α = 0` → « S = {2√α ; −2√α} si α ⩾ 0 » (comme `x² − 4a = 0`).
  - V94 : `x² + a = 0` → « S = {√(−a) ; −√(−a)} si a ⩽ 0 ».
  - V95 : `x³ + a²x = 0` → « S = {0} », sans condition.
  - V96 : seulement quand le paramètre contient a, b ou c, les étapes écrivent « coefficient de x² : 1, coefficient de x : 0, terme constant : −ab » (discriminant écrit avec ces valeurs) ; sinon « a = …, b = …, c = … » inchangé.
