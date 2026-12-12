# Chantier `points-modele-chapitre` — relier un modèle de chapitre aux points du programme

## Reprendre ici

_Mis à jour le 2026-12-12, après #3894. Chantier clos, journal archivé._

- **État** : livré. #3894 mergée ; `db:migrate` joué (2 migrations) ; en prod, les 14 modèles T_SPE ont
  leurs 326 points (14, 23, 31, 24, 22, 25, 21, 32, 26, 19, 13, 20, 30, 26) · **Prochaine action** :
  aucune ; rien à déployer pour la table, mais le bloc de la page du modèle n'arrive qu'au prochain
  `deploy:prod` (demandé par David) · **En attente de David** : rien · **Pièges en cours** : garde
  d'appelant de `curriculum_point_reference_counts` (hors chantier, cf. revues) · **Worktree / branche** :
  retirés.

---

## Origine

Option (a) choisie par David le 2026-12-12 dans `terminale-spe` : les points du programme doivent **baliser**
les modèles de chapitre par un vrai lien dans l'appli. La répartition des 326 points `T_SPE` entre les 14
modèles (journal `terminale-spe-progress.md`, § « Répartition des points du programme ») fait foi en attendant.

## Existant (lu dans le code le 2026-12-12)

- `chapter_templates` : aucun lien vers les points (titre, description, `grades`, statut). Lu par son auteur
  (prof) et l'admin seulement ; **aucun élève** ne lit un modèle.
- Trois liens « contenu ↔ points » existent déjà, même forme (deux colonnes, clé primaire double, cascade) :
  `question_template_points`, `exercise_curriculum_points`, `journal_entry_points`. Le plus proche :
  `exercise_curriculum_points` + `/api/teacher/curriculum/exercise-tags` (GET/POST/DELETE, refus d'un point
  archivé, ajout idempotent) + le bloc de la page d'un exercice.
- Garde de suppression d'un point : `curriculum_point_reference_counts` compte ce qu'une suppression
  emporterait (modèles de questions, exercices, cahier de texte, états d'élèves…).

## Phase 0 — comportements proposés

### Nominal

1. Sur la page d'un modèle de chapitre, un bloc **« Points du programme »** liste les points reliés, rangés
   dans l'ordre du programme (code + intitulé).
2. Le prof ajoute un point en le choisissant parmi les points des **niveaux du modèle** (T_SPE pour les 14
   modèles de Terminale), et en retire un d'un clic.
3. Les 14 modèles `T_SPE` reçoivent leurs points d'après la répartition validée, **par une migration de
   données** (326 liens), sans geste de David dans l'éditeur SQL.
4. Le skill `series-chapitre` lit les points du chapitre dans l'appli (plus dans le journal) ; la section
   « Répartition » de `terminale-spe` renvoie au lien.

### Limites

5. Un point peut être relié à **plusieurs** modèles (un autre prof, une autre progression) ; le lien ne
   l'interdit pas.
6. Un point **archivé** reste relié et s'affiche grisé ; on ne peut plus l'ajouter, on peut le retirer.
7. Un modèle sans niveau : le choix des points propose tous les niveaux.
8. Ajouter deux fois le même point : sans effet, pas d'erreur.

### Erreurs

9. Un prof ne relie ni ne voit les points d'un modèle qui n'est pas à lui (sauf admin) : refus.
10. Identifiants invalides, point inconnu : refus (400), rien d'écrit.
11. Supprimer le modèle (non relié à un chapitre) emporte ses liens ; supprimer un point relié à un modèle
    est compté par la garde de suppression (on l'archive plutôt).

## Questions à David

**Q1 — Question d'accès** (obligatoire avant le SQL) : _qui pourra lire quoi, qu'il ne pouvait pas lire
avant ?_ Proposition : **personne ne gagne rien**. Les liens d'un modèle se lisent exactement comme le
modèle : son auteur et l'admin. Aucun élève, aucun autre prof, aucun lien de consultation. D'accord ?

**Q2 — Le chapitre d'une classe** relié au modèle affiche-t-il ces points (en lecture, pour le prof) ?
Exemple : dans « Mon cours », chapitre « Continuité » de la TS1, une ligne « 12 points du programme ».
Recommandation : **pas dans ce chantier** (le balisage sert d'abord à composer les séries) ; à rouvrir si
besoin.

**Q3 — Suivi du programme** : relier un point à un modèle le compte-t-il comme **vu** dans le suivi
programme de la classe ? Recommandation : **non**. Le balisage dit « ce chapitre traite ce point », pas
« la classe l'a fait » ; le suivi reste nourri par le cahier de texte.

**Q4 — Un point dans plusieurs modèles** (comportement 5) : on laisse faire, ou on signale « ce point est
déjà dans le chapitre 3 » à l'ajout ? Recommandation : **laisser faire, avec la mention** (utile pour les
points cités dans deux chapitres, comme TSPE-391).

**Q5 — Remplissage des 14 modèles T_SPE** par migration de données (comportement 3), dans la même PR que la
table ? Recommandation : **oui, même PR** (sinon le skill n'a rien à lire).

**Q6 — Ordre affiché** : ordre du programme (code TSPE-xxx, rubrique) ou ordre choisi par le prof (glisser) ?
Recommandation : **ordre du programme**, sans glisser.

## Décisions de David (2026-12-12)

« Je te suis. OK pour le reste » : Q1 personne ne gagne d'accès (auteur du modèle et admin seulement) ;
Q2 rien sur le chapitre de classe ; Q3 aucun effet sur le suivi ; Q4 plusieurs modèles permis, avec la
mention ; Q5 remplissage T_SPE dans la même PR ; Q6 ordre du programme. → ADR 0055.

## Plan (après validation)

| Étape | Contenu                                                                                     | Qui                            |
| ----- | ------------------------------------------------------------------------------------------- | ------------------------------ |
| 1     | ADR (lien modèle ↔ points, ce qu'il ne fait pas : suivi, élèves)                            | session                        |
| 2     | Tests d'intégration rouges : RLS (auteur, autre prof, élève, admin), cascade, garde         | session                        |
| 3     | Migration `chapter_template_points` + RLS + garde de suppression ; `pnpm db:types`          | session                        |
| 4     | API `/api/teacher/chapter-templates/[id]/points` (Zod, refus d'un point archivé)            | `backend-developer` (sonnet)   |
| 5     | Bloc « Points du programme » de la page du modèle                                           | `frontend-developer` (sonnet)  |
| 6     | Migration de données : 326 liens T_SPE ; mise à jour du skill `series-chapitre`, CONTEXT.md | session                        |
| 7     | Revue `code-reviewer` + `security-auditor` (RLS, API) ; rendu vu à l'écran                  | agents (opus pour la sécurité) |

## Journal

### 2026-12-12 — code, une PR

- **Preuve rouge** : tests d'intégration sans la migration → 11 rouges sur 14 (« Could not find the table
  public.chapter_template_points ») ; les 3 verts sont les refus de l'API (point inconnu, autre auteur,
  élève), qui ne lisent pas la table. Avec la migration : 14 verts.
- **Remplissage T_SPE** : répartition rejouée en lecture seule sur la prod (14 chapitres, 326 points,
  aucun sans chapitre), puis migration rejouée sur la pile de test avec 14 faux modèles aux bons
  identifiants, dans une transaction annulée : « 326 points relies aux 14 modeles ».
- **À l'écran** (`pnpm voir --compte prof`, puis script Playwright jetable) : bloc « Points du
  programme » sous « Informations », compte par branche et par notion (totaux = 326), code TSPE,
  « Aussi dans : … », clic → point relié et gardé au rechargement ; 0 erreur de console.
- Modèle sans niveau (1 sur 20 en prod) : tous les niveaux sont proposés (comportement 7).
- Garde de suppression : `curriculum_point_reference_counts` compte aussi `chapter_templates` (la
  fonction n'a plus d'appelant dans l'appli ; tenue à jour quand même).

### 2026-12-12 — revues

- `code-reviewer` : aucun bloquant. Corrigé : retrait d'un lien déjà absent = 200 `removed: false` (un
  404 se confondait avec « modèle introuvable ») ; clic ignoré pendant la requête du même point ; la
  migration de données cite les points sans chapitre si elle échoue. Admin : pas d'écran (comme tout le
  contenu d'un modèle, `requireOwnedTemplate`), sa policy sert aux écritures par la base.
- `security-auditor` (Opus) : aucun bloquant, question d'accès tenue. Corrigé : `revoke update` (les
  droits par défaut le donnaient), tests anon et UPDATE ajoutés (17 verts). **Reste, hors PR** :
  `curriculum_point_reference_counts` (SECURITY DEFINER, déjà sur `main`) n'a pas de garde d'appelant ;
  un élève peut lire des compteurs anonymes (aucune identité, aucun titre) → garde `is_teacher_or_admin()`
  possible dans un autre chantier.
