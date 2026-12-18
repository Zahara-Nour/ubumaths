---
title: Lot d'écarts sujets-distribution (L190, L191)
date: 2026-12-18
status: phase 0 posée
---

# Lot `sujets-distribution`

## Reprendre ici

_Mis à jour le 2026-12-18, ouverture du lot._

- **État** : L190 et L191 vérifiés, vrais tous les deux. Phase 0 posée à David (ci-dessous), rien codé · **Prochaine action** : à la réponse, tests rouges (unitaires des deux routes, `chapters-publication`), puis la garde · **En attente de David** : réponse à la phase 0 · **Pièges en cours** : la garde L188 existe déjà dans `open-worksheet` et `journal-add-worksheet` ; les deux passent aussi par `distributeWorksheetToClass` · **Worktree / branche** : `../ubumaths-wt-ecarts-sujets-distribution`, `fix/ecarts-sujets-distribution`

## Vérification des écarts

| Écart | Constat à la vérification                                                                                                                                                                                                                                    | Suite    |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| L190  | Vrai : `POST api/worksheets/[id]/assignments` ne regarde que le statut « publiée » de la fiche ; `PATCH api/worksheets/assignments/[assignmentId]` passe un brouillon en `active` sans rien regarder. Vaut aussi pour une distribution à des élèves choisis. | Phase 0. |
| L191  | Vrai : `setContentPublication` → `ensureWorksheetDistributed` → `distributeWorksheetToClass`, aucune garde.                                                                                                                                                  | Phase 0. |

## Phase 0 (posée le 2026-12-18)

Exemple : la fiche ordinaire « Contrôle Pythagore » est citée dans un encadré Évaluation de la séance de jeudi de la 4e B.

Proposé, même règle et même message que L188 (« Cette fiche est le sujet d’une évaluation pas encore passée : elle pourra être ouverte après. ») :

1. Mardi, « Distribuer » à la 4e A, à la 4e B ou à des élèves choisis : refusé, rien n'est créé.
2. « Distribuer » en **brouillon** : permis (un brouillon n'atteint personne) ; l'**activer** avant la fin du cours de jeudi : refusé.
3. Publier la fiche dans un chapitre : refusé, elle reste non publiée (toast du message).
4. Après la fin du cours de jeudi : tout redevient possible.

Question : une **évaluation en ligne** programmée (« Distribuer » à la 4e B, disponible jeudi 10 h) est refusée elle aussi par cette règle. Proposé : refuser quand même ; pour une évaluation en ligne, ne pas citer la fiche dans un encadré Évaluation.
