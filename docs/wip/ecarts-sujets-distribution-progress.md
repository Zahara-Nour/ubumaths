---
title: Lot d'écarts sujets-distribution (L190, L191)
date: 2026-12-18
status: PR ouverte
---

# Lot `sujets-distribution`

## Reprendre ici

_Mis à jour le 2026-12-18, PR ouverte._

- **État** : L190 et L191 corrigés sur la branche, phase 0 validée (« oui », 2026-12-18) ; revues faites, PR ouverte · **Prochaine action** : CI verte → merge (`pnpm pr:merger`), barrer L190 et L191 au registre, clore le lot (skill `prendre-lot` § 7) · **En attente de David** : rien · **Pièges en cours** : la garde L188 d'`open-worksheet` et `journal-add-worksheet` reste en amont de celle de `distributeWorksheetToClass` (double appel, voulu) · **Worktree / branche** : `../ubumaths-wt-ecarts-sujets-distribution`, `fix/ecarts-sujets-distribution`

## Vérification des écarts

| Écart | Constat à la vérification                                                                                                                                                                                                                                    | Suite                                                                           |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------- |
| L190  | Vrai : `POST api/worksheets/[id]/assignments` ne regarde que le statut « publiée » de la fiche ; `PATCH api/worksheets/assignments/[assignmentId]` passe un brouillon en `active` sans rien regarder. Vaut aussi pour une distribution à des élèves choisis. | Corrigé : garde dans le POST (statut actif) et dans le PATCH (passage à actif). |
| L191  | Vrai : `setContentPublication` → `ensureWorksheetDistributed` → `distributeWorksheetToClass`, aucune garde.                                                                                                                                                  | Phase 0.                                                                        |

## Phase 0 (posée le 2026-12-18)

Exemple : la fiche ordinaire « Contrôle Pythagore » est citée dans un encadré Évaluation de la séance de jeudi de la 4e B.

Proposé, même règle et même message que L188 (« Cette fiche est le sujet d’une évaluation pas encore passée : elle pourra être ouverte après. ») :

1. Mardi, « Distribuer » à la 4e A, à la 4e B ou à des élèves choisis : refusé, rien n'est créé.
2. « Distribuer » en **brouillon** : permis (un brouillon n'atteint personne) ; l'**activer** avant la fin du cours de jeudi : refusé.
3. Publier la fiche dans un chapitre : refusé, elle reste non publiée (toast du message).
4. Après la fin du cours de jeudi : tout redevient possible.

Question : une **évaluation en ligne** programmée (« Distribuer » à la 4e B, disponible jeudi 10 h) est refusée elle aussi par cette règle. Proposé : refuser quand même ; pour une évaluation en ligne, ne pas citer la fiche dans un encadré Évaluation.

Réponse de David (2026-12-18) : « oui » (les quatre points, et le refus de l'évaluation en ligne programmée).

## Correctif

- `isUnreleasedAssessmentWorksheet` appelée dans le POST de « Distribuer » (statut `active`), dans le PATCH (passage à `active` d'une distribution qui ne l'est pas : brouillon, terminée, annulée), et dans `distributeWorksheetToClass` après le test d'idempotence (`UnreleasedAssessmentError`, message montré par l'action `setPublication`). Lecture en échec → refus.
- Tests : `sujet-evaluation.test.ts` des deux routes, `chapters-publication.test.ts`, intégration `chapter-worksheet-publish-distributes.test.ts` (rouge sans la garde, vérifié).
- À l'écran (Chromium, base locale, sujet d'essai rattaché à un chapitre de 1SPE 2, séance dans 45 jours) : « Publier et distribuer » → toast du refus, fiche toujours « Préparé », aucune affectation créée. Données d'essai effacées.
- Revues : `code-reviewer` (Sonnet) sans bloquant, cas terminé/annulé → actif ajouté ; `security-auditor` (Opus) sans bloquant. Notés pour David, non corrigés : la garde est côté serveur seulement (un prof peut écrire par PostgREST directement : pas une élévation) ; une distribution déjà active programmée avant que la fiche soit désignée comme sujet s'ouvre à sa date (famille D53).
