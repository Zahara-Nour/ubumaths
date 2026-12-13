---
title: Lot d'écarts cahier-seances
date: 2026-12-13
status: en cours
---

# Lot `cahier-seances`

## Reprendre ici

_Mis à jour le 2026-12-13, à l'ouverture de la PR._

- **État** : tous les écarts traités sur la branche (E105, L161, M66, L188 corrigés ; L162, M67 périmés). Revues `code-reviewer` + `security-auditor` faites (aucun bloquant, suites appliquées). Migration `20261213093307` (additive) : 4 conditions de `db:migrate` réunies.
- **Prochaine action** : PR → CI verte → merge → `db:migrate` depuis le dépôt principal (après `migration list --linked`) → clore le lot (registre, `ecarts-lots.md`, archiver ce journal).
- **En attente de David** : rien pour ce lot ; D53 (suite de L188) rangé dans « Attend David ».
- **Pièges en cours** : lecture prod par MCP refusée (jeton absent). `cahier-pastilles` (test de nuit) rouge en local : une pastille laissée dans la séance de 1re spé par un essai interrompu, sans lien avec la branche.
- **Worktree / branche** : `../ubumaths-wt-ecarts-cahier-seances` · `fix/ecarts-cahier-seances`.

## Écarts du lot

| Écart | Constat à la vérification                                                                                                                                                                                                    | Suite                                                                                                                                                                         |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| E105  | Vrai : `resolveHomeworkItems` rejuge toutes les échéances.                                                                                                                                                                   | Corrigé : une échéance en base inchangée (même id de ligne de la séance, même date) est gardée et renvoyée en avertissement (toast) ; neuve ou modifiée, refusée comme avant. |
| L161  | Moitié périmée : `curriculum-coverage.ts` vérifie déjà (`.select()` et relecture). Vrai pour `revokeShareToken` (`journal-share-tokens.ts`).                                                                                 | Corrigé : relecture après l'`update` ; un lien encore actif → erreur.                                                                                                         |
| M66   | Vrai. La migration `20261106164230_cahier_texte_conversion_ubumark` refusait de finir s'il restait une ligne HTML : plus aucun contenu HTML en base.                                                                         | `isContentEmpty` = texte fait de blancs ; commentaire « TRANSITOIRE » retiré.                                                                                                 |
| L162  | Périmé : le menu des séries (`.limit(500)`) a été retiré avec les menus « Activités » (1b87c29d5d, PR 6 du cahier).                                                                                                          | À clore au registre.                                                                                                                                                          |
| M67   | Périmé : `journal-activities.ts` supprimé par le même commit.                                                                                                                                                                | À clore au registre.                                                                                                                                                          |
| L188  | Vrai : `open-worksheet` et le raccourci « Ajouter au cahier de texte » ne regardent que le type de la fiche. L'heure d'ouverture d'un sujet (`assessment_release_at`) n'est lisible par aucun client : migration nécessaire. | Phase 0 posée à David.                                                                                                                                                        |

## L188 — phase 0

Proposé : une fonction de la base, réservée au prof et à l'admin, qui répond seulement « cette fiche est-elle un sujet d'évaluation pas encore ouvert ? » (oui/non) ; refus dans « L'ouvrir à la classe » et dans le raccourci tant que la réponse est oui ; après l'évaluation, l'ouverture redevient possible.

Réponse de David (2026-12-13) : « oui » (accès et comportement).

## Vérifications

- Tests unitaires et de composant verts ; intégration : `sujet-evaluation-pas-encore-passe`, `mon-travail-raccourci`, `cahier-sujets-evaluation`, `garde-fonctions-security-definer`, `journal-entry-homework` (84 verts) ; rouges sans la migration (vérifié).
- À l'écran (Chrome, base locale, séance réelle du 2026-12-10 dont l'échéance du 11 n'est plus un jour de cours) : « Enregistrer » passe, toast « L’échéance du vendredi 11 décembre ne tombe plus un jour où la classe a cours : elle a été gardée. »
- Tests de nuit `cahier-encadres`, `cahier-pastilles-auto` verts ; `cahier-pastilles` rouge sur son état de départ (pastille laissée en base locale), sans lien.
- Refus L188 à l'écran : vu par le test de composant `CitedWorksheets` (toast du message du serveur), pas dans un navigateur.
