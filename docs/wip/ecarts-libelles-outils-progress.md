---
title: Lot d'écarts libelles-outils — journal
date: 2026-12-19
status: phase 0 posée, en attente de David
---

# Lot `libelles-outils` (V295, V302, V314)

## Reprendre ici

- **État** : écarts vérifiés dans le code (tous encore vrais, 2026-12-19). Phase 0 posée à David, rien codé.
- **Prochaine action** : lire les réponses de David (section Phase 0), puis tests rouges → corrections → une PR.
- **En attente de David** : questions 1 à 5 de la phase 0.
- **Pièges** : noms des modèles du tableau blanc et thèmes du dictionnaire sont des **données en base** (prod comprise) : les renommer = migration de données (`UPDATE`), pas du code.
- **Worktree** : `../ubumaths-wt-ecarts-libelles-outils`, branche `fix/ecarts-libelles-outils`.

## Vérification des écarts (2026-12-19)

- V295 : « Saisie dans Calcul » (`AtelierSettings.svelte:115`), « historique de Calcul » (`history-import.ts:36`), « Convertir » grisé (`actions.ts`, `NOT_YET_REASON`) : présents. La console s'appelle aujourd'hui « Console ».
- V302 : « Whiteboard » (`public-nav-items.ts:92`), titre d'onglet (`whiteboard/+page.svelte:23`), accents (`FloatingToolbar`, `WhiteboardToolbar`, `TemplatePickerModal`, `ColorPicker`), « Feutre » (barres) / « Marqueur » (`document.ts:782`), `Page {i}/{pageCount}` (`Whiteboard.svelte:949`), `prompt()` (`FileDrawer.svelte:675`) : présents. Noms des modèles (« Papier pointe », « Papier ligne », « Repere orthonorme », « Papier isometrique ») : lignes `whiteboard_templates` en base.
- V314 : thèmes = colonne `tags` de `dictionary_entries` ; trois mal écrits : `operations` (41 entrées), `calcul-littéral` (38), `racines-carrees` (5). « Niveau : » sans `whitespace-nowrap` (`glossaire/+page.svelte:229`).

## Phase 0

Voir le message à David du 2026-12-19 (questions 1 à 5).
