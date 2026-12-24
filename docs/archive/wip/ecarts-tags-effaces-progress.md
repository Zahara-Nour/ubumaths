---
title: Écarts, lot tags-effaces
date: 2026-12-24
status: clos
---

# Écarts, lot `tags-effaces` (L251)

## Reprendre ici

_Mis à jour le 2026-12-24, lot clos (#4551)._

- **État** : lot clos, L251 barré au registre ; en ligne au prochain `deploy:prod`.
- **Prochaine action** : aucune. Défaut voisin inscrit : L252.
- **Worktree / branche** : retirés.

## Journal

- **2026-12-24** : quand `resolve_tag_ids` échoue, `resolveUnifiedTagIds` rendait `[]` ; `syncResourceTags`
  supprimait alors tous les liens puis s'arrêtait sans erreur. Correctif : l'erreur est levée, avant
  toute suppression. Une liste vide voulue efface toujours les tags. Revue `code-reviewer` : rien de
  bloquant. Quatre créations (fiche, copie de fiche, construction, presque-évaluation) ne protègent
  pas l'appel : erreur 500 alors que la ligne existe, donc doublon au nouvel essai. Déjà vrai avant
  pour un échec de suppression ou d'écriture ; inscrit au registre, hors de ce lot.
