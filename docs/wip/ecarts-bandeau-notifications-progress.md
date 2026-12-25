---
title: Lot d'écarts bandeau-notifications (V384)
date: 2026-12-25
status: phase 0, question posée à David
---

# Lot `bandeau-notifications` : V384

## Reprendre ici

_Mis à jour le 2026-12-25, avant toute PR._

- **État** : V384 vérifié à l'écran, toujours vrai. Aucun code écrit.
- **Prochaine action** : après la réponse de David, test de vérif rouge dans `e2e/verifs/pages-paquet8.spec.ts` (à côté de V376), puis `NotificationBanner.svelte`.
- **En attente de David** : disposition au téléphone, A (la croix seule) ou B (tous les boutons).
- **Pièges en cours** : `[data-hors-capture]` existe ailleurs dans la page, viser `main [data-hors-capture].sticky.border-b` ; décor sans écrire en base : intercepter `**/api/notifications/unread?**`.
- **Worktree / branche** : `../ubumaths-wt-ecarts-bandeau-notifications`, `fix/ecarts-bandeau-notifications`.

## Mesures (2026-12-25, Chromium, trois notifications, lien « Voir l'exercice »)

| Largeur | Constat                                                                                                 |
| ------- | ------------------------------------------------------------------------------------------------------- |
| 390 px  | bandeau haut de 260 px ; « Marquer comme lue » de 367 à 506 px, « Fermer » de 514 à 546 px : hors écran |
| 320 px  | mêmes positions : « Voir l'exercice » (253 à 359 px) est coupé aussi                                    |
| 768 px  | tout tient (« Fermer » finit à 752 px)                                                                  |

« Marquer comme lue » et « Fermer » appellent la même fonction (`handleDismiss`).

## Phase 0 : deux maquettes

- **A** : texte et croix en haut ; dessous, flèches à gauche et lien à droite. « Marquer comme lue » n'est plus montré au téléphone. Hauteur 137 px.
- **B** : comme A, avec « Marquer comme lue » gardé ; une ligne de plus. Hauteur 177 px.

Dans les deux cas, l'ordinateur ne change pas.
