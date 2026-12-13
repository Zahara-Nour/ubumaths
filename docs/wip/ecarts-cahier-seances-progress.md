---
title: Lot d'écarts cahier-seances
date: 2026-12-13
status: en cours
---

# Lot `cahier-seances`

## Reprendre ici

_Mis à jour le 2026-12-13, avant la PR._

- **État** : E105, L161, M66 corrigés sur la branche (tests unitaires verts, `check:incremental` 0) ; L162 et M67 périmés (à clore au registre sans code) ; L188 en phase 0.
- **Prochaine action** : réponse de David sur L188 → migration + tests d'intégration + refus dans `open-worksheet` et `journal-add-worksheet.ts` ; puis vérif à l'écran de E105, revue (`code-reviewer` + `security-auditor`), PR.
- **En attente de David** : L188, la question d'accès et le comportement (voir § L188).
- **Pièges en cours** : lecture prod par MCP refusée (jeton absent) — pas de comptage des échéances hors jour de cours en prod.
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
