---
title: Lot d'écarts cahier-2 (E107, L192)
date: 2026-12-19
status: en veille (E107, attend un rouge de nuit)
---

# Lot d'écarts `cahier-2`

## Reprendre ici

- **État** : en veille depuis le 2026-12-26, le lot ne compte plus parmi les lots en cours. L192 fini, #4274 mergée le 2026-12-19, barré au registre. E107 ouvert : relevé d'Entrée dans `newLineAtEnd` (même PR), cinq passes Android vertes, pas reproduit.
- **Prochaine action** : E107, attendre un rouge de nuit de `cahier-*` avec « Entrée : … » dans le message, puis lire où Entrée se perd (`keydown` empêché ? pas de `beforeinput` ?).
- **En attente de David** : rien. Migration `20261219061129` en prod le 2026-12-19 (passée par le `db:migrate` de `ecarts-rls-lecture`, vérifiée par `supabase migration list --linked`).
- **Pièges** : E107 ne se reproduit qu'en suite (jamais seul) ; WebKit interdit dans `test:verifs`. L'éditeur de séance écrit sans vérification (hors lot, noté en doc).
- **Worktree** : retiré par `pr:merger` ; en reprendre un neuf (`fix/ecarts-cahier-2`) pour E107.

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
- Revues (2026-12-19) appliquées : `undoEntry` passe par `delete_journal_entry_if_empty` (même
  verrou ; le comptage puis l'effacement laissaient une fenêtre) ; pause au hasard entre deux
  essais ; borne de 50 sur `p_expected_ids` ; tests de garde qui lisent le message (rouges sans la
  garde, preuve faite) et cas anon. Non traité, noté en doc : l'éditeur de séance écrit sans
  vérification (hors lot).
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

Fait (2026-12-19) : `watchEnter` dans `e2e/verifs/helpers/editeur-seance.ts` note chaque Entrée
(`keydown` empêché avant / après tout le monde, `beforeinput`, `input`) et le message d'échec
l'écrit (« Entrée : … »). Cinq passes des tests du cahier sur Android : vertes, pas reproduit.
Ancienne piste : instrumenter (journal console de qui reçoit / empêche Entrée) et rejouer la suite
des tests du cahier sur Android jusqu'au rouge.
