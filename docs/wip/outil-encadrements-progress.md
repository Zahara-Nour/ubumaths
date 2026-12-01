---
title: Lot d'outils « encadrements » (n° 81, puis 80)
date: 2026-12-01
status: outil 81 livré (#3518) ; outil 80 à faire
---

# Lot `encadrements` — journal

## Reprendre ici

_Mis à jour le 2026-12-01, après #3518._

- **État** : outil 81 livré (#3518, mergé) ; outil 80 (règle de validation sur deux cases) pas commencé.
- **Prochaine action** : nouveau worktree `../ubumaths-wt-outil-encadrements` depuis `origin/main`
  (l'ancien est retiré), vérifier que le 80 manque encore, puis phase 0 → `pnpm prevenir question`.
- **En attente de David** : rien.
- **Pièges en cours** : lot mathAST (règle 1 d'`outils-lots.md`) ; `isRelationChain` est une
  garde de type : sa négation réduit un `RelationNode` à `never`.
- **Worktree / branche** : à recréer, `feat/outil-encadrements-80`.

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

### Phase 0 validée (David, 2026-12-01)

« je valide » : `3 ⩾ x > −2` juste ; `3 > x > −2` faux avec le message de l'erreur prévue
`−2 < x < 3` ; `3 ⩽ x < −2` faux ; `x > −2 et x ⩽ 3` **non** (pas lu).

### Code

Cause mesurée : la valeur de `3 ⩾ x` était déjà jugée juste (`MIRRORED_RELATION`), c'est la
comparaison d'écriture de `checkForm` (attendue = modèle de forme) qui refusait ; pour la chaîne,
`relationsEquivalent` comparait membre à membre l'arbre imbriqué, sans retournement global.

- `mathAST/comparison-backwards.ts` : la comparaison lue de droite à gauche ;
- `relationsEquivalent` : chaîne comparée à plat, à l'endroit ou retournée (corrige au passage
  `x > −2 ⩽ 3`, accepté jusque-là pour `−2 < x ⩽ 3`) ;
- `checkForm` : la réponse retournée qui s'écrit comme l'attendue passe la forme.

### Livré

#3518 mergé le 2026-12-01 (revue Opus : chaînes d'égalités et d'implications laissées à la
comparaison maillon par maillon, corrigé avant la PR).
