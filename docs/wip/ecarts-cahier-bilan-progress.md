---
title: Écarts, lot cahier-bilan (V277, V278, L183, D52) — journal
date: 2026-12-18
status: en cours
---

## Reprendre ici

_Mis à jour le 2026-12-18, ouverture._

- **État** : phase 0 validée par David (ci-dessous) ; L183 en cours · **Prochaine action** : L183, puis D52, V278, V277 · **En attente de David** : rien · **Pièges** : la pastille est rendue par Tiptap (`curriculum-point-extension.ts`, `reference-points-extension.ts`), le bilan par `ProgrammePointLabel` (InlineMarkdown) · **Worktree / branche** : `../ubumaths-wt-ecarts-cahier-bilan`, `fix/ecarts-cahier-bilan`

---

## Phase 0 (David, 2026-12-18)

- **D52** : la pastille garde le **début et la fin** de l'intitulé (« Succession de deux épreuv… par un arbre »), même longueur qu'aujourd'hui.
- **V277, pastilles** : les **formules rendues** (MathLive) ; la coupe compte les caractères visibles et ne coupe jamais au milieu d'une formule.
- **V277, bilan** : le point s'affiche avec ses formules, pas « Notations : , , , ».
- **V278** : une référence au libellé en partie en gras (« **Ex** 3 ») donne sa pastille automatique, comme sans gras.
- **L183** (latent, comportement écrit au registre) : une fiche citée illisible est ignorée seule ; le reste du bilan se calcule.
