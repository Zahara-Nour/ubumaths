---
title: Écarts, lot tags-effaces
date: 2026-12-24
status: en cours
---

# Écarts, lot `tags-effaces` (L251)

## Reprendre ici

_Mis à jour le 2026-12-24, à l'ouverture._

- **État** : L251 vérifié (vrai), test rouge puis correctif dans `src/lib/server/resource-tags.ts`.
- **Prochaine action** : PR, `pnpm pr:merger <n>`, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-tags-effaces`, `fix/ecarts-tags-effaces`.

## Journal

- **2026-12-24** : quand `resolve_tag_ids` échoue, `resolveUnifiedTagIds` rendait `[]` ; `syncResourceTags`
  supprimait alors tous les liens puis s'arrêtait sans erreur. Correctif : l'erreur est levée, avant
  toute suppression. Une liste vide voulue efface toujours les tags. Revue `code-reviewer` : rien de
  bloquant. Quatre créations (fiche, copie de fiche, construction, presque-évaluation) ne protègent
  pas l'appel : erreur 500 alors que la ligne existe, donc doublon au nouvel essai. Déjà vrai avant
  pour un échec de suppression ou d'écriture ; inscrit au registre, hors de ce lot.
