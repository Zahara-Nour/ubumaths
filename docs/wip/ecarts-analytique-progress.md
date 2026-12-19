---
title: Lot d'écarts analytique — journal
date: 2026-12-19
status: en cours
---

# Lot d'écarts `analytique`

## Reprendre ici

- **État** : lot pris (V298, V299), worktree ouvert. V298 vérifié dans le code : les cinq fuites
  de noms en mode projection sont réelles. Phase 0 de V298 posée à David, rien codé.
- **Prochaine action** : selon la réponse de David, tests rouges puis correction de V298 ;
  ensuite phase 0 de V299 (libellés et jargon).
- **En attente de David** : réponse à la phase 0 de V298 (ci-dessous).
- **Pièges** : chaque bloc numérote les élèves anonymes dans son propre ordre (« Galopin 3 » de
  la grille points ≠ « Galopin 3 » de la grille compétences) ; données d'élèves → revue
  `code-reviewer` + `security-auditor`.
- **Worktree** : `../ubumaths-wt-ecarts-analytique`, branche `fix/ecarts-analytique`.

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
