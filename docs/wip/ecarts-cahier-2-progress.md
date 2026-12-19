---
title: Lot d'écarts cahier-2 (E107, L192)
date: 2026-12-19
status: en cours
---

# Lot d'écarts `cahier-2`

## Reprendre ici

- **État** : L192 vérifié dans le code, toujours vrai ; phase 0 posée à David. E107 : trace de la nuit lue (Entrée ne change rien au DOM, même pas une ligne retirée aussitôt), voir § E107.
- **Prochaine action** : E107, instrumenter et rejouer la suite des tests du cahier sur Android ; L192 selon la réponse de David.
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

Lu le 2026-12-19 dans la trace de la nuit du 19 (Android,
`~/.local/state/nuit/sorties/verifs/cahier-pastilles-auto-une--96404-…/trace.zip`) :

- texte de la séance tout simple (« Travail en groupes sur un problème ouvert. », une ligne,
  curseur @42 à la fin), aucune console d'erreur, aucun menu ouvert dans l'instantané ;
- dix boucles clic → Ctrl+A → flèche droite → Entrée : l'instantané DOM d'après Entrée est
  **identique** à celui d'avant, à chaque fois (pas de ligne insérée puis retirée : rien du tout) ;
- prosemirror-view 1.42.9 sur Chrome Android ignore le `keydown` Entrée et laisse le navigateur
  insérer la ligne (puis rejoue Entrée par les extensions). DOM inchangé = l'insertion du
  navigateur elle-même n'a pas eu lieu, ou a été empêchée (`preventDefault` ailleurs que dans
  ProseMirror ?).
- Écartés à la lecture : les `handleKeyDown` de mention, hashtag, modèles (flèches seules) ; le
  menu de suggestions ne prend Entrée que s'il a des propositions (aucun menu à l'écran).

Prochaine piste : instrumenter (journal console de qui reçoit / empêche Entrée) et rejouer la suite
des tests du cahier sur Android jusqu'au rouge.
