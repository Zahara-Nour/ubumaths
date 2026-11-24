# Présentation pour les élèves — journal du chantier

## Reprendre ici

_Mis à jour le 2026-11-19, ouverture du chantier._

- **État** : phase 0, relevé de la page fait, questions de l'élève listées · **Prochaine action** : trancher le point 1 avec David, puis les suivants un par un · **En attente de David** : point 1 · **Pièges en cours** : aucun · **Worktree / branche** : `../ubumaths-wt-presentation-eleves`, `feat/presentation-eleves`

## Cadre

- Suite du chantier `presentation-parents` (clos le 2026-11-18, journal `docs/archive/wip/presentation-parents-progress.md`) : **même méthode**, les questions du public une par une ; pour chacune, enlever, préciser, modifier, ajouter.
- Contenu de la page : `STUDENT_VIEW` dans `src/lib/kingdom-tour/views.ts` ; lieux repris de `PLACES` (`src/lib/kingdom-tour/tour.ts`). Rendu : `AudienceView.svelte`.
- Décisions antérieures : `docs/wip/roue-des-publics-progress.md` (2026-10-11) — peu de texte, des phrases directes ; élèves **tutoyés** ; lien vers `/royaume` depuis la vue élève ; jamais « gratuit » seul.
- Invariants : `docs/systeme/carte-des-fonctionnalites.md` § La roue des publics.

## Relevé de la page actuelle (`/eleves`, 2026-11-19)

- **Surtitre** : « Pour les élèves ».
- **Titre** : « Bienvenue dans le Royaume, Galopin ! »
- **Chapô** : « Ici, les maths se cachent dans le royaume du Père Ubu. Du CM1 à la Terminale. Entre tout de suite. »
- **Bloc « Sans compte, tout de suite »** : quatre cartes (Automaths, l'Atelier, le Cabinet Noir de Turingrad, les Jeux), lien « Voir Chiphre en action » (`/demo`).
- **Bloc « Un essai ? »** : démo du chiffre de César en direct.
- **Bloc « Avec ton code de classe »** : quatre cartes — Ton Cabinet ; Père Ubu, tuteur ; Réviser au bon moment ; Gidouilles, énigmes, tournois (« défie les autres au Démineur »).
- **Bloc « Le Royaume en détail »** : « Six Provinces, leurs capitales et leurs gouverneurs », lien `/royaume`.
- **Boutons** : « J'ai un code de classe » (`/auth/register`), « Me connecter ».
- Pas de FAQ.

## Les questions de l'élève

1. C'est quoi, en une phrase ? (titre, chapô)
2. Qu'est-ce que je peux faire tout de suite, sans compte ?
3. Un essai sur la page (la démo César) : on le garde ?
4. Mon prof m'a donné un code : qu'est-ce que j'y gagne à créer un compte ?
5. Si je bloque, qui m'aide ?
6. Est-ce que c'est amusant ? (gidouilles, jeux, énigmes, tournois)
7. Avec qui je peux parler ? (absent de la page aujourd'hui)
8. C'est quoi, ce Royaume ? (lien `/royaume`)
9. Comment je commence ? Et si je n'ai pas de code ?

## Décisions de David

### 2026-11-19

- **Point 1, consigne** : titre et chapô à revoir complètement. Le **titre** montre qu'on est dans un royaume un peu spécial ; le **chapô** montre qu'on peut **progresser en maths** dans un environnement **riche et amusant**. Écrire **dans la tête d'un élève**. (Ma proposition « Tu t'entraînes, tu te trompes… » calquée sur les parents : écartée.)

### 2026-11-24 (les questions de l'élève, revues par David)

- **Deux questions seulement** dans la tête de l'élève : (1) **le site peut-il m'aider en maths, et comment ?** (2) **est-ce qu'il est « chiant » comme les autres sites, ou différent ?**
- **Trois profils d'élèves** : le **motivé et à l'aise**, qui veut en apprendre le plus possible ; le **sérieux en difficulté**, qui veut progresser ; celui qui veut **en faire le moins possible**.
- **Contraintes** : l'élève ne veut pas passer des heures sur le site → ergonomique, bien présenté, **il retrouve vite ce dont il a besoin** ; il doit **voir ses progrès** pour rester motivé.
- La liste des 9 questions ci-dessus est remplacée par ces deux questions et ces trois profils.
- Fait vérifié : « Ma progression » existe dans le Cabinet (`/dashboard/student/progression`, onglets notions et compétences).
