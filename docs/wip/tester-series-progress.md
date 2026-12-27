# Chantier `tester-series` — tester une série comme un élève, aperçu fidèle

## Reprendre ici

_Mis à jour le 2026-12-27, après #4703 ; PR 2 ouverte._

- **État** : PR 1 (#4703, séries) mergée. PR 2 (exercices, fiches, objectifs de l'aperçu) relue, vérifiée à l'écran, en CI.
- **Prochaine action** : au merge de la PR 2, clore le chantier (archiver ce journal).
- **En attente de David** : rien.
- **Pièges** : les pages `dashboard/student/**` refusent un prof (`+layout.server.ts`) ; la page élève d'un exercice écrit (`view`, `complete`), celle d'une fiche aussi (maîtrise, signalements, réglages du PDF) : l'aperçu ne doit rien écrire.
- **Worktree / branche** : PR 2 `../ubumaths-wt-apercu-fidele`, `feat/apercu-modele-fidele` (partie de la branche de la PR 1).

## Demande de David (2026-12-27)

Dans « Je vérifie que j'ai compris » d'un modèle de chapitre, le prof ne peut pas tester les séries, ni
dans l'éditeur ni dans « Voir comme un élève », qui ouvre la page de modification. « Voir comme un
élève doit se comporter exactement comme l'interface de l'élève. »

Cette demande **remplace** la réponse Q1 = (b) du chantier `apercu-modele-chapitre` (2026-12-03).

## Découpage

1. **Séries** (PR 1) : lancement depuis l'aperçu, l'éditeur (modèle et chapitre de classe) et la page
   de la série ; « Quitter » ramène à la page de départ ; maîtrise à zéro sur les cartes.
2. **Le reste de l'aperçu** (PR 2) : un exercice et une fiche s'ouvrent comme chez l'élève, sans rien
   enregistrer ; les objectifs montrent leurs cases.

## Phase 0 de la PR 2 (validée par David le 2026-12-27, choix (a) pour les fiches)

**Nominal**

1. Un exercice de l'aperçu ouvre `…/templates/<id>/apercu/exercice/<exerciseId>` : le même écran que
   la page élève (même composant). « Marquer comme complété » bascule à l'écran, sans rien enregistrer.
2. Une fiche se montre par la même carte que chez l'élève et ouvre `…/apercu/fiche/<worksheetId>` : la
   page élève de la fiche (même composant), **comme distribuée sans rien régler** : pas de date limite,
   aucune correction visible, guidage par défaut, dernière version prête, fiche commune.
   Maîtrise : bascule à l'écran, sans rien enregistrer. Signalements : liste vide, rien ne part.
3. Les objectifs montrent les cases et la barre de l'élève, et l'indicateur de progression du chapitre
   suit ; cocher ne vaut que pour l'écran.
4. Toutes ces pages portent le bandeau « Aperçu… Rien n'est enregistré. » et reviennent à l'aperçu.

**Limites et erreurs**

5. Aucune écriture : ni `view`, ni `complete`, ni maîtrise, ni signalement, ni réglage de PDF.
6. Modèle d'un autre prof, ressource absente du modèle ou retirée, fiche en brouillon : 404.
7. Le bouton de révision du chapitre reste absent : son paquet n'existe que pour le chapitre d'une classe.

**Accès** : personne ne lit rien de neuf. Le prof lit déjà les exercices et fiches de ses modèles ; aucun
élève n'atteint ces pages. Pas de migration.

## Journal

- 2026-12-27 : PR 1. Parcours joué dans un navigateur (aperçu et modèle → série → « Quitter ») : aucune
  écriture. `code-reviewer` sans bloquant, trois remarques mineures corrigées.
- 2026-12-27 : PR 1, un test de page dépassait 5 s en CI (chargement compté dans le premier test) : pages chargées dans un `beforeAll`.
- 2026-12-27 : PR 2. Écrans élève extraits en composants partagés (`StudentExerciseScreen`,
  `StudentWorksheetScreen`), calcul de la fiche partagé (`student-sheet-content.ts`). Parcours joué dans
  un navigateur : aperçu, case cochée, exercice « complété », fiche, exercice de la fiche ; aucune
  écriture. `security-auditor` et `code-reviewer` sans bloquant ; corrigé : la carte d'une fiche à
  plusieurs déclinaisons comptait trop d'exercices. Écarts assumés avec l'élève : pas de bouton de
  révision ni de nom de classe, tuteur remplacé par une phrase, signalement d'erreur non envoyé,
  « Un souci ? » actif.
