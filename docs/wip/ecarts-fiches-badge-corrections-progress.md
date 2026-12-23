# Lot ecarts-fiches-badge-corrections — le badge « Corrections disponibles » dit vrai

## Reprendre ici

_Mis à jour le 2026-12-23 : L239 corrigé, PR ouverte._

- **État** : code, tests (route, intégration), doc et revues faits. Rendu vérifié en local, élève fictif, carte et page.
- **Prochaine action** : merger la PR une fois la CI verte, barrer L239, clore le lot, archiver ce journal.
- **En attente de David** : rien. B1 à B5 validés le 2026-12-23, B4 compris.
- **Pièges** : `show_corrections` de l'aperçu du prof (`…/preview/+server.ts`) reste son interrupteur, hors de ce lot.
- **Worktree / branche** : `../ubumaths-wt-ecarts-fiches-badge-corrections`, `fix/ecarts-fiches-badge-corrections`.

## Constat (lu dans le code, 2026-12-23)

- Les deux routes élève (`/api/student/worksheets` et `/api/student/worksheets/[assignmentId]`) rendent la colonne
  `show_corrections` telle quelle ; la carte et l'en-tête affichent le badge dessus.
- Les corrections elles-mêmes suivent `getCorrectionVisibilityMap` : interrupteur, puis moment, puis réglage par
  exercice. Aucune fuite : seul l'affichage est faux.
- L'état s'atteint à la création : la case « Activer la consultation en ligne » écrit `show_corrections`, en mode manuel
  sans date. Le mode « Programme » avant sa date donne le même faux badge ; `after_due` (déprécié) se comporte comme
  le manuel.
- Autre conséquence de la même fausse information : le bouton PDF propose « Avec réponses » et « Avec corrigé ».
- Défaut voisin, côté prof (case mal nommée, « Visibles » affiché à tort) : inscrit au registre, hors de ce lot.

## Comportements attendus (validés par David le 2026-12-23)

- **B1** Corrections pas encore publiées (mode manuel) : pas de badge, ni sur la carte ni sur la page.
- **B2** Corrections programmées : pas de badge avant la date, badge après.
- **B3** Corrections publiées, ou mode immédiat : badge, comme aujourd'hui.
- **B4** Corrections publiées mais masquées pour tous les exercices : pas de badge.
- **B5** Sans badge, le bouton PDF télécharge la fiche directement ; avec badge, il propose les trois choix.

## Piste

- Route de détail : `show_corrections` = au moins un exercice visible dans la carte de visibilité déjà calculée.
- Route de liste : même règle, lue en lot pour toutes les affectations (pas une série de requêtes par fiche), sur la
  version ET la déclinaison que lit l'élève. Une lecture en panne : pas de badge.
- Tests : routes (B1 à B4, panne) et composants (badge, fenêtre du PDF). Revue : `code-reviewer` + `security-auditor`
  (API, données d'élèves).
- Doc : `docs/systeme/fiches-et-pdf.md`, « Correction visible ».

## Revues (2026-12-23)

- `code-reviewer` et `security-auditor` : rien de bloquant.
- Laissé : au-delà de 1 000 lignes lues d'un coup, un badge peut être faux (affichage seul ; 12 distributions en prod).
- Défaut d'avant ce lot, inscrit au registre : ancien membre, correction masquée, puis changement de version.
