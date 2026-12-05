---
title: Lot d'écarts contenu-prof — journal
date: 2026-12-05
status: D41 mergé (#3686), D43 en PR
---

# Lot `contenu-prof` (D41, D43)

## Reprendre ici

_Mis à jour le 2026-12-05, D43 en PR #3688._

- **État** : D41 mergé (#3686). D43 fait sur `fix/ecarts-contenu-prof-d43` (migration
  `20261205155549_dictionnaire_au_prof`, page et API sous l'espace prof) ; PR #3688 ouverte, CI en cours.
- **Prochaine action** : `pnpm pr:merger 3688` (attend la CI, merge) ; PR mergée → `db:migrate` depuis la branche mergée (migration additive :
  4 conditions réunies, cf. § D43), puis « Reprendre ici » et clôture du lot (versement).
- **En attente de David** : rien. Entre `db:migrate` et le prochain `deploy:prod`, ni l'admin ni le
  prof n'éditent le dictionnaire en prod (ancienne page admin refusée par la RLS, nouvelle pas livrée).
- **Pièges en cours** : une seule personne a le rôle prof (l'« autre auteur » des tests est l'admin).
- **Worktree / branche** : `../ubumaths-wt-ecarts-contenu-prof-d43` · `fix/ecarts-contenu-prof-d43`.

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

### Suite (2026-12-05) : findings corrigés

- 1 : 23505 à l'ajout → relecture ; notion absente → un essai de plus sans principale ; encore 23505 → 409.
- 2 : `done` répare un exercice rangé sans principale (la première le devient) ; l'ajout pose la
  principale quand il n'y en a **aucune** (plus « liste vide »). La promotion après retrait passe
  par cette réparation (code dédié retiré).
- 3 : zéro ligne au retrait de l'ancienne principale → relecture : encore une principale → 409
  « l'exercice a changé, rechargez » ; plus aucune → on poursuit. 23505 à la pose → 409.
- 4 : relectures sans lever (`readNotions`) → 500 « n'a pas pu être relu ».
- 5 : `errorOf(body: unknown)` dans l'éditeur. 6 : commentaires fusionnés.
- 7 : gardé — `lore.ts` n'a pas de pluriel, toute la page écrit `{exercise}s`.
- 8 : zéro ligne supprimée et notion encore lue → 403. Test d'intégration sur un exercice **public**
  de l'admin (la lecture des rangements suit la lecture de l'exercice : privé, la notion n'est pas
  lue, le retrait passe pour « déjà retiré »).
- 9 : test de route, `requireRole` qui lève 403 → rien lu ni écrit, appelé avec `'teacher'`
  (égalité stricte du rôle : l'admin est refusé).
- Tests d'intégration neufs : retrait refusé (8), réparation sans principale, ajout sans principale.

## D43 (2026-12-05)

- Question d'accès : déjà tranchée (§ Décisions, D43). Mesure prod (MCP lecture seule) : 675 entrées,
  66 versions, toutes sans auteur (migrations) ; 0 masquée ; policies en prod = les 5 attendues.
- Migration `20261205155549_dictionnaire_au_prof.sql` : 4 policies `is_admin()` → `is_teacher()`
  (renommées « Teacher can … »), garde du trigger `dictionary_entries_keep_version` idem ; rollback
  en commentaire ; aucune donnée touchée.
- Code : `server/dictionary/admin.ts` → `editor.ts` (`loadEditorDictionary`) ; routes
  `api/teacher/dictionnaire/**` (`requireRole(locals, 'teacher')` + `locals.supabase`) ; page
  `dashboard/teacher/contenu/dictionnaire` (onglet de « Mes contenus ») ; lien du menu admin retiré ;
  `isDictionaryEditor` (prof) remplace `isDictionaryAdmin` ; historique : auteur inconnu → « un auteur ».
  `admin-draft.ts` / `AdminDictionaryRow` gardent leur nom (renommage cosmétique laissé).
- Tests : intégration **rouges sans la migration (16)**, verts avec (57, dont `dictionnaire-lecture`
  et la garde SECURITY DEFINER, qui accepte maintenant `is_teacher()`) ; route (vraie `requireRole`,
  le prof élevé écrit avec SON client) ; nav ; `?frais` réservé au prof ; e2e `base-locale-paquet9`
  (dictionnaire vu par le prof).
- Écran (Playwright, base locale) : prof → masquer, réafficher, historique ; admin → ancienne page
  404, page du prof 403, API 403.
- Docs : `dictionnaire.md`, `exercices.md`, `base-de-donnees.md`, `tableaux-de-bord-et-navigation.md`,
  `comptes-classes-ecoles.md`, `CONTEXT.md`, ADR 0022 amendé (titre, index).
- Revue `code-reviewer` : aucun bloquant ; doc corrigée (CONTEXT, titre ADR, index).
- `security-auditor` (Opus) : aucun bloquant ; personne d'autre ne gagne d'accès (policies prod
  relues, `is_teacher()` exacte, rôle prof non auto-attribuable), `loadVersions` sans fuite, Zod et
  CSRF en place. Corrigé : rollback de la fonction écrit en entier. Noté : le contenu rendu aux
  élèves est maintenant écrit par le prof (contraintes image / « Voir aussi » toujours actives).
- Conditions de `db:migrate` : (1) accès tranché, (2) rouge sans migration prouvé, (3) audit sans
  bloquant, (4) additive + rollback → réunies.
