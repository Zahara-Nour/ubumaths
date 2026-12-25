---
title: Lot d'écarts bandeau-notifications (V384)
date: 2026-12-25
status: V384 corrigé, PR à merger
---

# Lot `bandeau-notifications` : V384

## Reprendre ici

_Mis à jour le 2026-12-25, avant toute PR._

- **État** : V384 corrigé (choix A de David, 2026-12-25), tests V384 verts, rendu vu à 390 px et sur ordinateur.
- **Prochaine action** : PR verte → merger, puis clore le lot (registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien.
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

## Décision et correction (2026-12-25)

David suit la recommandation : **A**. Sous 768 px (`md`), la rangée se replie : texte et croix, puis flèches et lien ; « Marquer comme lue » masqué. À 768 px, positions identiques à avant. Tests « V384 » dans `e2e/verifs/pages-paquet8.spec.ts` (390 et 320 px rouges avant, ordinateur en témoin). Pas de revue : correctif d'UI court, sans logique.
