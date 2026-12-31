# Chantier `ecarts-cours-ecrans`

## Reprendre ici

_Mis à jour le 2027-01-01, après #4970._

- **État** : lot **clos**. V434 (#4881, #4967) et M85 (#4970) mergés, M85 essayé par David sur son
  téléphone. Le durable est dans `docs/systeme/cours-et-chapitres.md` (`findCurrentClass`)
- **En attente de David** : `pnpm deploy:prod`, à sa demande
- **Worktree / branche** : aucun

## Constats (2026-12-30)

**V434**, `src/routes/(protected)/dashboard/teacher/cours/[classId]/+page.svelte`, vu par `pnpm voir`
(iPhone, compte prof) :

- titre et description du chapitre absents, numéro écrasé : les boutons gardent leur place ;
- ces boutons (œil, modifier, supprimer, « Gérer le contenu ») sont en `opacity-0` hors survol
  (`group-hover`) : invisibles sur un téléphone, alors qu'ils prennent toute la place ;
- en-tête : « Nouveau chapitre » est hors de l'écran, à droite de « Depuis un modèle ».

**M85** : trois écrans cherchent la classe en cours, tous dans `class_schedules` seulement :

- tableau de bord, `TeacherDashboard.svelte` (`handleFindCurrentClass`), par `utils/timeMatching.ts` ;
  il s'arrête avant de chercher si le jour est chômé ou si aucune classe n'a d'emploi du temps ;
- tiroir du tableau blanc, `FileDrawer.svelte` (`/api/whiteboard/classes-for-drawer`) ;
- envoi vers Classroom, `ExportToClassroomDialog.svelte` (`/api/whiteboard/classes-with-course`), avec
  sa propre copie de la recherche.

Les cours datés (`class_lessons`) sont à l'heure de Paris (`parisNow`), la grille à l'heure de
l'appareil. Un cours annulé ou sauté (`status`) ne compte pas.

## Phase 0

**Q1 (V434), posée le 2026-12-30.** Sur téléphone : le titre du chapitre s'affiche en entier, sur
plusieurs lignes s'il le faut, numéro rond à gauche ; les boutons passent dessous, toujours
visibles ; les deux boutons de l'en-tête passent sous le nom de la classe. Sur ordinateur à la
souris : rien ne change. Réponse (2026-12-31) : **oui**.

**Q2 (M85), à poser après Q1.** Pendant un cours daté, sa classe est proposée sur les trois écrans,
samedi et dimanche compris ; cours annulé ou sauté : non proposé. À trancher : si une classe du
lycée a cours à la même heure, laquelle proposer ? Réponse (2026-12-31) : **oui**, et le
cours particulier passe d'abord.

## Journal

- 2026-12-31, V434 : #4881 avait déjà rendu le titre lisible et les boutons visibles au doigt. Restait
  l'en-tête (« Nouveau chapitre » finissait à 596 px pour 390) : boutons sous le nom de la classe.
  Test `e2e/verifs/cours-classe-telephone.spec.ts`, rouge avant, vert après (Chrome, Android) ;
  rendu iPhone regardé par `pnpm voir`.
- 2026-12-31, M85 : une route, `GET /api/teacher/current-lesson`, lue par les trois écrans avant
  l'emploi du temps (`findCurrentClass`). Classe absente de la liste de l'écran, ou lecture en panne :
  rien n'est proposé (relevé par les deux revues : la classe du lycée serait la mauvaise). Essai à
  l'écran un samedi simulé : `e2e/verifs/classe-en-cours-particulier.spec.ts`.
- 2027-01-01 : #4970 bloquée deux fois par un test d'intégration rouge au hasard (L289, sans rapport) ;
  corrigé dans la même PR, texte repris de `feat/fiches-entre-eleves`. Lot clos.
