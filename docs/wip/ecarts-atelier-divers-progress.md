---
title: Lot d'écarts atelier-divers
date: 2026-12-18
status: en cours — phase 0 des bugs visibles posée, en attente de David
---

# Lot `atelier-divers`

## Reprendre ici

- **État** : lot pris (2026-12-18, `pnpm ecarts lancer`). Les 12 écarts revérifiés : tous se
  reproduisent (sondes `pnpm math` ci-dessous). Rien codé.
- **Prochaine action** : réponses de David à la phase 0 (V253/V268, V257, V258, V266) ; en attendant, rien. Puis tests rouges → correctifs → une PR.
- **En attente de David** : les quatre questions du 2026-12-18 (§ Phase 0).
- **Pièges** : V253 et V268 sont le même défaut (`src/lib/conduite/line.ts` ~l. 2064 : le
  refus PARAMETER_DEPENDS n'est transmis que pour solve / integrate).
- **Worktree** : `../ubumaths-wt-ecarts-atelier-divers`, branche `fix/ecarts-atelier-divers`.

## Écarts du lot

V253, V268, V257, V258, V266, L166, L179, M69, M75, C50, C53, C56.

## Vérification (2026-12-18)

`pnpm math` sur la branche :

- `.asymptotes a/x`, `.asymptotes 1/x+a`, `.tangente a x^2 en 1` → « Je n’ai pas su lire cette
  expression » (V253, V268 confirmés).
- `x/x avec x ≠ 0` → `x/x` (L179 confirmé).
- `w = 3 ; 4` puis `w(x) = x` → `w = x`, puis `w` → « w est une liste » ; idem avec `w = 5`
  (V257 confirmé, les deux cas).
- `20°C` → `20C°` ; `20 °C` → `20 °C` (V258 confirmé).
- V266 : la barre réelle a 4 boutons à droite (Console, Partager, Réglages, Plein écran), la
  silhouette en compte 3.

## Phase 0 (posée le 2026-12-18)

1. V253/V268 : `.asymptotes a/x` dit « Le résultat dépend de a… » (le refus du moteur), comme
   `.résoudre`.
2. V257 : liste `w` redéfinie en fonction (`w(x) = x`) → refus comme entre nombre et fonction ;
   et `w = 5` ?
3. V258 : `20°C` collé → `20 °C`, comme écrit avec espace.
4. V266 : silhouette à 4 boutons à droite.

C56 : plus rien à trancher, `vars` / `fns` servent à `.valeurs` / `.fonctions`
(`line.ts:1755-1756`, vérifié à la sonde) → on les garde, seul le commentaire d'expand est faux.
