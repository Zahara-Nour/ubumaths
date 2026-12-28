# Chantier `nuit-epinglages` — journal

## Reprendre ici

_Mis à jour le 2026-12-28._

- **État** : chantier d'une seule PR, clos à son merge.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : un épinglage exact dans `overrides` ne protège pas de `pnpm audit --fix`, qui ajoute une clé `paquet@intervalle` à côté.
- **Durable** : `docs/pratiques/tache-de-nuit.md` (étape Failles), `docs/pratiques/failles-de-dependances.md` § Historique.

## Récit

La PR #4746 (nuit du 2026-12-28) relevait `parse5` 7.2.1 → 8.1.1 malgré son épinglage. `parse5` 8 n'existe qu'en ESM et `jsdom` 26 le charge par `require` : risque de panne sur Vercel, invisible en CI. PR fermée sans merge (accord de David). La nuit garde désormais les épinglages exacts et les nomme au bilan (« épinglé, à trier »).
