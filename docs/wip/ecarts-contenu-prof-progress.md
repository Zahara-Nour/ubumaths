---
title: Lot d'écarts contenu-prof — journal
date: 2026-12-05
status: D41 en revue, D43 à faire
---

# Lot `contenu-prof` (D41, D43)

## Reprendre ici

_Mis à jour le 2026-12-05 (PR D41 en préparation)._

- **État** : phase 0 de D41 et D43 validée par David (« je valide », 2026-12-05). D41 codé sur la
  branche (bloc « Notions » de la page d'un exercice, API `/api/exercises/[id]/notions`, filtre
  « non rangées » de la liste), tests verts, écran vu ; revues faites (aucun bloquant), corrections à faire. D43 pas commencé.
- **Prochaine action** : corriger les findings des deux revues (§ Revue D41, ci-dessous ; revues
  faites, ne pas les relancer), relancer les tests touchés, puis PR → `pnpm pr:merger`. Puis D43, nouvelle branche depuis `origin/main` :
  migration (garde `dictionary_entries_keep_version` et les 4 policies `is_admin()` →
  `is_teacher()`), page et API sous l'espace prof, `load.ts` (lecture fraîche pour le prof), menu,
  tests (`dictionnaire-admin`, `dictionnaire-en-base`, route), `e2e/verifs/base-locale-paquet9`,
  `docs/systeme/dictionnaire.md`, ADR 0022 amendé.
- **Serveur de dev** : arrêté (relancer sur 5176 dans ce worktree au besoin).
- **En attente de David** : rien.
- **Pièges en cours** : D41 n'a **pas** besoin de migration (policies « prof ET auteur » déjà là,
  `20261007120000`). Un exercice dont l'auteur n'est pas le compte prof ne se range pas (ni par
  l'écran, ni par la base) : compte des non rangés par auteur en prod non lu (MCP Supabase refusé,
  jeton). Une seule personne a le rôle prof : dans un test, l'« autre auteur » est l'admin.
- **Worktree / branche** : `../ubumaths-wt-ecarts-contenu-prof` · `fix/ecarts-contenu-prof`.

## Constats (2026-12-05)

### D41 — exercices non rangés

- `exercise_classifications` (plusieurs notions par exercice, une principale au plus) : policies
  d'écriture « prof ET auteur » déjà en base (`20261007120000`, § 8 ; lu d'abord à tort comme
  absentes) ; aucun code n'y écrivait hors migrations.
- Page d'édition d'un exercice (`teacher/contenu/exercices/[id]`) : non rangé → « n'est rangée dans
  aucune notion : aucun point du programme… » ; les points ne se taguent que sur ses notions.
- Modèle à suivre : les fiches (`WorksheetNotionsEditor`, `worksheet-classification.ts`, ADR 0041).
- Tags de points d'exercice : `is_teacher_or_admin()`.

### D43 — dictionnaire au prof

- Page `dashboard/admin/dictionnaire` + API `api/admin/dictionnaire` : `requireAdmin` ; policies
  `is_admin()` (insert, update, lecture des masqués, historique) ; ADR 0022.
- Précédent : `20261024120100_constructions_ecriture_prof_seul.sql` (`is_teacher()`, l'admin
  n'écrit plus).
- Cartes VIP : restent à l'admin (décision du 2026-11-24).

## Décisions (2026-12-05, « je valide »)

- **D41** : bloc « Notions » sur la page d'un exercice (plusieurs notions, une principale, la
  première ajoutée ; retirer la principale passe l'étoile à la suivante ; retrait refusé si un point
  coché en dépend, le point nommé) ; exercice sans notion permis (hors programme) ; filtre « non
  rangées » dans la liste. Accès : prof seul (en fait prof **et** auteur, déjà en base).
- **D43** : dictionnaire dans l'espace prof sans élévation ; page admin retirée ; l'admin perd
  écriture, lecture des masqués et de l'historique ; le prof les gagne ; élèves et visiteurs
  inchangés ; cartes VIP à l'admin ; ADR 0022 amendé. Deux PR, D41 d'abord.

## D41 (2026-12-05)

- `src/lib/server/exercise-notions.ts` (lecture des lignes rendues à chaque écriture ; 23514 du
  retrait → 409 avec le code du point lu dans le message de la garde, sans accent donc lisible par
  PostgREST) ; route `src/routes/api/exercises/[id]/notions/+server.ts` (prof, auteur, Zod strict) ;
  `ExerciseNotionsEditor.svelte` (`refreshAll()` après chaque geste) ; `getTeacherExercises` lit
  `exercise_classifications(node_id)`, rend `ranked`, filtre `unranked` par
  `.filter('exercise_classifications', 'is', null)` (prouvé en intégration).
- Tests : `tests/integration/exercice-notions.test.ts` (7, verts), test de route (11, verts).
- Écran vu (Playwright, base locale, compte prof) : filtre (105 non rangées en local), ajout de deux
  notions, étoile, retrait, points du programme qui apparaissent.
- Docs : `docs/systeme/exercices.md`, `docs/systeme/cours-et-chapitres.md`.

## Revue D41 (`code-reviewer`, 2026-12-05) — à corriger avant la PR

Aucun bloquant. À faire, sans migration :

1. `addExerciseNotion` : un 23505 peut venir de l'index « une principale » (deux onglets sur un
   exercice vide) → relire ; `nodeId` absent → réessayer une fois avec `is_primary: false`.
2. Bascule de principale en deux écritures (setPrimary, promotion après retrait) : un exercice peut
   rester sans principale → auto-réparation dans `done` (liste non vide sans principale → promouvoir
   la première) et `is_primary` à l'ajout sur « aucune principale » plutôt que « liste vide ».
3. `setPrimary` : zéro ligne au retrait de l'ancienne principale ≠ refus de droits → relire, 409
   « l'exercice a changé, rechargez ».
4. `done` / `listExerciseNotions` qui lèvent après une écriture réussie → try/catch, 500 qui le dit.
5. `ExerciseNotionsEditor.svelte` : `res.json()` non typé → `unknown` + garde.
6. Nit : deux commentaires « Rangement » à la suite dans `exercices/[id]/+page.server.ts`.
7. Nit : libellé « Seulement les {lore}s » (pluriel en dur ; chercher un pluriel dans `lore.ts`).

`security-auditor` (Opus, 2026-12-05) : **aucun bloquant, personne ne gagne ni ne perd d'accès**
(route = prédicat RLS « prof ET auteur », Zod strict, CSRF, aucun message brut renvoyé, `node_id`
jamais envoyé au navigateur). Il recoupe 1 et 2 ci-dessus ; en plus :

8. `removeExerciseNotion` : zéro ligne supprimée ET notion encore dans la liste relue → `REFUSED`
   (aujourd'hui sans effet, la route garde l'accès ; protège un appel futur sans garde).
9. Test de route : refus d'un élève / de l'admin (`requireRole` qui lève 403) non fixé par un test.
