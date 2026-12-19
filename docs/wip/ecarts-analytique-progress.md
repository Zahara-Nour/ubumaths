---
title: Lot d'écarts analytique — journal
date: 2026-12-19
status: en cours
---

# Lot d'écarts `analytique`

## Reprendre ici

- **État** : V298 corrigé sur la branche (numéro commun à la page, fenêtres, onglet Erreurs,
  Surveillance, export masqué en projection), vu à l'écran dans Chrome, revues code + sécurité
  faites, PR ouverte. V299 : phase 0 posée à David (tableau de libellés, vous, Bataillon).
- **Prochaine action** : merger la PR V298 quand la CI est verte ; puis V299 selon la réponse.
- **En attente de David** : (1) phase 0 de V299 ; (2) ordre des numéros en projection
  (alphabétique, donc devinable, ou tiré au hasard) — finding de l'audit sécurité.
- **Pièges** : la page de test vit dans `analytics/__tests__/projection-page.svelte.test.ts` ;
  en local, Surveillance et Top des observables sont vides (couverts par les tests seulement).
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

## Revues de V298 (2026-12-19)

- `code-reviewer` : aucune fuite ; demandé un test de page (fait : rouge sans le branchement,
  vérifié par mutation) ; repli de la Surveillance sans numéros → « Galopin ? » (fait).
- `security-auditor` : aucun bloquant. Bouton « Exporter les compétences » visible en projection
  → masqué (fait). Numéros dans l'ordre alphabétique, donc devinables par la classe (déjà vrai
  avant, l'option A l'étend) → question posée à David.
