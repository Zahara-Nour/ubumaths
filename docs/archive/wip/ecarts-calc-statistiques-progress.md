# Lot d'écarts `calc-statistiques` — journal

> Lot de [`ecarts-lots.md`](../../wip/ecarts-lots.md), ouvert le 2026-12-06 par `pnpm ecarts lancer`. Écart : L150.

## Reprendre ici

_Mis à jour le 2026-12-06, après #3701 : lot fini, journal archivé._

- **État** : L150 reproduit (case `(((…1…)))` à 150 niveaux → `SecurityError AST depth 151` hors de
  `runStatistics`), corrigé : la case est marquée « Écris un nombre. », comme toute case illisible.
  · **Prochaine action** : PR, merge, clore le lot. · **En attente de David** : rien.
  · **Pièges en cours** : aucun. · **Worktree / branche** : `../ubumaths-wt-ecarts-calc-statistiques`,
  `fix/ecarts-calc-statistiques`.

---

## L150 — Statistiques : `SecurityError` non attrapée

- Vérifié le 2026-12-06 : réel. La garde de profondeur du parseur (100) lève `SecurityError` ;
  Fonctions et Tableau l'attrapent (`runTable`, `runCurveTool`), Statistiques non : la grille
  plantait au lieu de répondre.
- Sans décision nouvelle : le refus existant d'une case illisible s'applique (case marquée,
  « Écris un nombre. »). `executeStats` attrape l'erreur à la pose de la ligne `.stats`,
  `readsAsValue` la compte comme « ne se lit pas » quand `unreadableCell` cherche la case.
- Test : `statistiques.test.ts`, « une case trop imbriquée… (L150) », rouge avant (SecurityError),
  vert après ; colonne Valeur et colonne Effectif.
- Revue `code-reviewer` (Sonnet) : correctif juste ; docblock de `unreadableCell` déplacé par
  l'insertion, remis en place ; case de test ramenée sous la limite de 200 caractères
  (`-` × 150 puis `1`), revérifiée rouge sans le correctif, verte avec.
- Rendu non vu à l'écran : le refus passe par le même affichage que « 3− » (case marquée), déjà
  en place ; seul le cœur (`runStatistics`) changeait.
