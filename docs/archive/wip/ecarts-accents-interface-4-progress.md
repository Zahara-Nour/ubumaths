---
title: Lot d'écarts accents-interface-4 (V421, V422)
date: 2026-12-27
status: clos, #4705 mergée le 2026-12-27
---

# Lot d'écarts `accents-interface-4`

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : lot fini, V421 et V422 clos, #4705 mergée
- **Prochaine action** : aucune (restes inscrits : L278, lot `mathast-accents` ; V424, lot
  `accents-styles-fiche`)
- **En attente de David** : rien
- **Pièges** : ne jamais accentuer les noms du langage de figures (`symetrie()`, `"degres"`), les
  requêtes PostgREST (`theme:exercise_themes`) ni les alias de niveaux (`grades.ts`)
- **Worktree / branche** : retirés au merge

## V421

- Toutes les pages de `aide-ecriture/geometrie` : titres, descriptions, textes affichés dans les
  figures et commentaires des exemples. Les noms du langage restent sans accent.

## V422

- Messages du serveur, des API, des schémas Zod, des stores, du worker Python, d'Evoland, des modèles
  PDF, et erreurs du langage de figures.
- Laissés dehors : les textes de `src/lib/mathAST` (L278, lot `mathast-accents`) ; les descriptions
  de cinq styles de fiche, écrites aussi en base (`worksheet_styles`) et tenues égales au code par
  `tests/integration/styles-de-fiche.test.ts` : il faut une migration de données (V424).
