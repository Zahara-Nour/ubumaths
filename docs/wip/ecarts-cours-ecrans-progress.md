# Chantier `ecarts-cours-ecrans`

## Reprendre ici

_Mis à jour le 2026-12-31, PR de V434._

- **État** : V434 corrigé (ligne des chapitres par #4881, autre session ; en-tête ici), PR à merger.
  M85 vérifié dans le code, rien codé
- **Prochaine action** : poser Q2 (M85) à David, puis tests d'abord
- **En attente de David** : Q2
- **Pièges** : la base locale contient des classes au nom de prénoms ; regarder l'écran sur « Seconde
  Locale » (`44444444-4444-4444-8444-444444444444`) seulement
- **Worktree / branche** : `../ubumaths-wt-ecarts-cours-ecrans`, `fix/ecarts-cours-ecrans`, port 5176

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
lycée a cours à la même heure, laquelle proposer ? Réponse : _pas encore posée_.

## Journal

- 2026-12-31, V434 : #4881 avait déjà rendu le titre lisible et les boutons visibles au doigt. Restait
  l'en-tête (« Nouveau chapitre » finissait à 596 px pour 390) : boutons sous le nom de la classe.
  Test `e2e/verifs/cours-classe-telephone.spec.ts`, rouge avant, vert après (Chrome, Android) ;
  rendu iPhone regardé par `pnpm voir`.
