---
title: Lot d'écarts cahier-2 (E107, L192)
date: 2026-12-19
status: en cours
---

# Lot d'écarts `cahier-2`

## Reprendre ici

- **État** : L192 codé (migration `20261219061129` additive, `appendLine`/`removeLine` communs aux sept raccourcis, test d'intégration rouge sans la migration). E107 : trace lue, cause pas trouvée.
- **Prochaine action** : L192 : `db:types`, typecheck, revues (`code-reviewer` + `security-auditor`), PR, `db:migrate` au merge. Puis E107 (instrumenter, rejouer la suite Android).
- **En attente de David** : rien.
- **Pièges** : E107 ne se reproduit qu'en suite des tests du cahier (jamais seul) ; WebKit interdit dans `test:verifs`. Une correction de L192 en base = migration (question d'accès d'abord).
- **Worktree** : `../ubumaths-wt-ecarts-cahier-2`, branche `fix/ecarts-cahier-2`.

## L192 : deux ajouts simultanés, le premier perdu

Constat dans le code (2026-12-19) : `addWorksheetToJournal` (et ses sœurs `journal-add-*.ts`) lit
la liste de la séance (`getHomeworkForEntry`), y ajoute la ligne, puis réécrit toute la liste
(`writeList` → RPC `set_journal_entry_homework`). Deux ajouts qui lisent avant que l'autre écrive :
le second réécrit la liste sans la ligne du premier. Même risque pour la remise en arrière après
échec d'ouverture (`writeList(before)`) et pour `relinkEntry`.

### Décision (David, 2026-12-19)

Comportement validé : normal, les deux lignes écrites ; limite, séance pleine → « Cette séance a
déjà N travaux à faire » ; erreur, liste changée à chaque essai (3) → « La ligne n'a pas été
ajoutée », jamais de perte silencieuse. Correction choisie : **vérifier la liste** (fonction
`set_journal_entry_homework_checked`, refus `40001` si les lignes ne sont plus celles lues ; le
serveur relit et recommence). Question d'accès : personne ne gagne de lecture.

### Fait

- Migration `20261219061129_travaux_seance_ecriture_verifiee.sql` (additive, rollback en
  commentaire) : verrou consultatif par séance, comparaison, puis `set_journal_entry_homework`.
- `journal-homework.ts` : `setHomeworkForEntryChecked`. `journal-add-worksheet.ts` : `appendLine`,
  `removeLine`, `relinkEntry` vérifiés (`rewriteList`, 3 essais) ; `undoEntry` n'efface plus une
  séance créée qui a reçu des lignes entre-temps. Les six autres raccourcis passent par `appendLine`
  / `removeLine`.
- Test `tests/integration/journal-homework-concurrence.test.ts` : 5 rouges sur 6 sans la migration.
- Constat : cinq ajouts à la même seconde, 3 essais ne suffisent pas à tous (un gagnant par tour) ;
  les perdants répondent « non ajoutée » (comportement validé). Le test le dit.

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
