---
title: Lot d'écarts cahier-2 (E107, L192)
date: 2026-12-19
status: en cours
---

# Lot d'écarts `cahier-2`

## Reprendre ici

- **État** : lot ouvert par `pnpm ecarts lancer` le 2026-12-19. L192 vérifié dans le code : toujours vrai (lecture puis réécriture de toute la liste, sans verrou). E107 : pas encore cherché.
- **Prochaine action** : phase 0 de L192 envoyée à David (comportement attendu + choix de la correction) ; en attendant, chercher E107 (Entrée sans ligne, en suite de tests seulement).
- **En attente de David** : réponse à la phase 0 de L192.
- **Pièges** : E107 ne se reproduit qu'en suite des tests du cahier (jamais seul) ; WebKit interdit dans `test:verifs`. Une correction de L192 en base = migration (question d'accès d'abord).
- **Worktree** : `../ubumaths-wt-ecarts-cahier-2`, branche `fix/ecarts-cahier-2`.

## L192 : deux ajouts simultanés, le premier perdu

Constat dans le code (2026-12-19) : `addWorksheetToJournal` (et ses sœurs `journal-add-*.ts`) lit
la liste de la séance (`getHomeworkForEntry`), y ajoute la ligne, puis réécrit toute la liste
(`writeList` → RPC `set_journal_entry_homework`). Deux ajouts qui lisent avant que l'autre écrive :
le second réécrit la liste sans la ligne du premier. Même risque pour la remise en arrière après
échec d'ouverture (`writeList(before)`) et pour `relinkEntry`.

## E107 : Entrée en fin de texte sans ligne

À chercher.
