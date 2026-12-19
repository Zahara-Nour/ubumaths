---
title: Lot d'écarts analytique — journal
date: 2026-12-19
status: en cours
---

# Lot d'écarts `analytique`

## Reprendre ici

- **État** : V298 mergé (#4275). Numéros de projection tirés au hasard + lignes rangées par
  numéro : PR #4279 ouverte (revues code + sécurité faites, vu dans Chrome), `pr:merger` lancé.
  V299 : décidé par David (tableau « Décisions de David après #4275 »), rien codé.
- **Prochaine action** : vérifier que #4279 est mergée (`gh pr view 4279`) ; sinon
  `pnpm pr:merger 4279`. Puis V299 sur une branche neuve `fix/ecarts-analytique-v299`
  (worktree `../ubumaths-wt-ecarts-analytique`), tests de rendu d'abord, libellés du tableau,
  vous et Bataillon partout. Ensuite clore le lot (skill `prendre-lot` § 7).
- **En attente de David** : rien.
- **Pièges** : test de page `analytics/__tests__/projection-page.svelte.test.ts` (props `as never`,
  `Math.random` fixé) ; en local, Surveillance et Top des observables sont vides ; V299 touche
  aussi `students/[studentId]/+page.svelte` (« l'Galopin », « Réessaie »).
- **Worktree** : retiré par `pr:merger` après le merge de #4279 ; en recréer un depuis `origin/main`.

## Écarts du lot

- **V298** (bug visible, données d'élèves) : vrais noms à l'écran en mode projection.
- **V299** (bug visible) : libellés et jargon de l'analytique et du suivi d'un élève.

## V298 — vérification dans le code (2026-12-19)

Toutes confirmées :

1. Liste « Choisir un Galopin » (`analytics/+page.svelte`) : les choix et le choix affiché sont
   les vrais noms, projection ou non ; seul le titre de la courbe est anonymisé.
2. Infobulle des cases de `ClassCurriculumPointGrid.svelte` : `student.display_name` en dur.
3. `TopCurriculumPointsToRemediate` et `TopObservablesToConsolidate` ne reçoivent pas
   `anonymized` ; leurs fenêtres (`PointDetailsModal`, `AnalyticsModal`) affichent
   `display_name`.
4. `AntiFraudFlagsList.svelte` : la confirmation et la fenêtre de détails appellent
   `displayName(flag, 0)`, donc « Galopin 1 » pour tout élève en projection.

## Phase 0 de V298 (posée le 2026-12-19)

Proposé : en projection, aucun vrai nom à l'écran (survol et fenêtres compris) ; liste « Choisir
un Galopin » numérotée ; Surveillance numérotée par élève, plus « Galopin 1 » pour tous. Question :
**A** un même numéro pour un même élève sur toute la page, ou **B** chaque bloc garde le sien.

Réponse de David (2026-12-19) : « je suis tes recos » → **A**, et liste **numérotée** (les deux
propositions de la question).

Numérotation : l'ordre de la liste des élèves de la page (membres actifs, triés par nom), la
même que celle des API.

Défaut de Claude, non tranché par David : l'onglet « Erreurs » de la fenêtre du Top des points
(sixième fuite, absente du registre) n'affiche en projection que le nombre d'élèves, pas de
numéro (les groupes d'erreurs n'ont que des noms, pas d'identifiants).

## Revues de V298 (2026-12-19)

- `code-reviewer` : aucune fuite ; demandé un test de page (fait : rouge sans le branchement,
  vérifié par mutation) ; repli de la Surveillance sans numéros → « Galopin ? » (fait).
- `security-auditor` : aucun bloquant. Bouton « Exporter les compétences » visible en projection
  → masqué (fait). Numéros dans l'ordre alphabétique, donc devinables par la classe (déjà vrai
  avant, l'option A l'étend) → question posée à David.

## Décisions de David après #4275 (2026-12-19)

Réponse « je suis tes recos » aux deux questions posées :

1. **Ordre des numéros en projection : B, tiré au hasard** à chaque activation de la
   projection, et lignes de chaque bloc rangées par numéro (l'ordre alphabétique trahissait
   qui est qui).
2. **V299 : le tableau de libellés proposé, tel quel ; « vous » et « Bataillon » partout** dans
   le texte de l'écran du prof. Tableau :
   - titre « Analytics — X » → « Acquisition — X » ; « l'Galopin » → « le Galopin » ;
   - « État actuel agrégé via FSRS-6 » → « Où en est chaque Galopin sur chaque point, d'après ses
     révisions. » ;
   - courbe : « Retrievability moyenne » → « Mémoire moyenne » ; « R̄ = 0.82 (5 reviews) » →
     « mémoire 82 % (5 révisions) » ; « reviews » → « révisions » ;
   - Surveillance : « flags » → « signalements » ; « anti-fraud SRS » → « détection des
     révisions suspectes » ; « breakdown » → « le détail » ; « Flag marqué comme OK » →
     « Signalement marqué comme vu » ;
   - motifs : « Trop de Easy » → « Presque toujours « Réussi » » ; « Aucune Again » → « Jamais
     « Pas réussi » » ; « Reviews trop rapides » → « Révisions trop rapides » ; « Rafale de
     reviews » → « Rafale de révisions » ; « Écart SRS vs Monde 1 » → « Écart entre révisions et
     Monde 1 » ;
   - « Observables famille B » → « Observables des compétences » ; « en minus » → « observés en
     difficulté » ; « % de moins » → « % en difficulté » ;
   - « 75 % des Galopins concernés (3 Galopins) » → « 75 % des Galopins (3 sur 4) » ;
   - « Cliquez sur « Voir détails » » → « Cliquez sur « Détails » » ;
   - légende des icônes sous le titre de la grille des points ;
   - compétences : « Non saisi » → case vide avec « – ».
