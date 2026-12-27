---
title: Lot d'écarts accents-interface-3 (V420)
date: 2026-12-27
status: clos, #4700 mergée le 2026-12-27
---

# Lot d'écarts `accents-interface-3`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : lot fini, V420 clos, #4700 mergée
- **Prochaine action** : aucune (restes inscrits : V421, V422)
- **En attente de David** : rien
- **Pièges** : aucun
- **Worktree / branche** : retirés au merge

## V420

- Tous les composants et pages `.svelte` de l'appli (84), au-delà de la liste de l'écart : recherche
  par extraction des textes visibles, comparés aux mots accentués du dépôt.
- Tests adaptés : lecteur de constructions, fiches, éditeur de questions, image-attributes ; et
  « Gestion des Récompenses » (`base-locale-paquet9.spec.ts`), périmé depuis `accents-interface-2`.
- Laissés dehors, inscrits au registre (V421, V422) : pages `aide-ecriture/geometrie` et messages du serveur
  (`.ts`). Les pages `/dev` ne sont pas reprises.
- `e2e/exercises/image-attributes.spec.ts` adaptée mais pas jouée (hors CI, demande un `.env.test`).
- Vérifié à l'écran : fiches et inventaire (élève), notebooks et cours (prof).
