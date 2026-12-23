---
title: Écarts, lot rangement-rollback (L245)
date: 2026-12-23
status: en cours
---

# Lot `rangement-rollback`

## Reprendre ici

_Mis à jour le 2026-12-23, avant la PR._

- **État** : L245 vérifié dans le code (vrai), test puis correctif sur la branche.
- **Prochaine action** : PR, CI, merge ; puis clore L245 au registre et le lot dans `ecarts-lots.md`.
- **En attente de David** : rien (lot sans décision).
- **Pièges** : le défaut ne se voit que si le tag reste permis sur le nouveau nœud (point posé sur la
  notion, modèle déplacé dans cette notion) ; sinon le trigger des tags refuse le déplacement.
- **Worktree / branche** : `../ubumaths-wt-ecarts-rangement-rollback`, `fix/ecarts-rangement-rollback`.

## L245

Le rollback écrit par `scripts/lib/migration-rangement.ts` retirait les tags d'un brouillon en ne
regardant que son statut, alors que le retrait du nœud vérifie aussi que le modèle est encore sur le
nœud posé. Un brouillon déplacé à la main gardait donc son nœud et perdait son tag.

Correctif : le retrait des tags d'un modèle rangé porte la même garde de nœud. Les tags **ajoutés** à
un modèle déjà rangé gardent leur règle (statut seul) : la migration n'a pas posé leur nœud.
Les migrations déjà écrites ne changent pas (leur rollback est un commentaire, au besoin à relire).
