---
name: classiques-chapitre
description: Écrire les fiches « Grands classiques » et « Pour aller plus loin » d'un chapitre du lycée, de la liste validée par David aux fiches en brouillon (réservation, plan, rédaction, vérification, script commun, PR). Utiliser quand David tape /classiques-chapitre, dit « fais les grands classiques du chapitre X », « prends un chapitre de classiques », ou quand `pnpm classiques lancer` ouvre la session.
---

# Grands classiques et « Pour aller plus loin » d'un chapitre

Un lot = un chapitre = une session = une PR. [`docs/wip/classiques-lots.md`](../../../docs/wip/classiques-lots.md) fait
foi pour les lots et leurs règles : le lire d'abord. Rédaction, vérification et pièges :
[`docs/pratiques/fiches-exercices.md`](../../../docs/pratiques/fiches-exercices.md). **Modèle à imiter** :
`data/fiches/classiques-1spe-suites/` (pilote validé par David le 2026-12-24).

Argument : le nom du lot (`1spe-derivation`). Sans argument : `pnpm classiques`, puis proposer le premier libre.

## 1. Réserver et ouvrir

- « Pris par » vide → `pnpm classiques reserver <lot>`. Refus du script, lot pris ou fait → le dire à David, s'arrêter.
  **« attend la liste » n'est jamais contourné** : la liste du niveau se valide avant (§ 6).
- Worktree `../ubumaths-wt-classiques-<lot>`, branche `feat/classiques-<lot>` (déjà là si la session vient de
  `pnpm classiques lancer`). Journal `docs/wip/classiques-<lot>-progress.md` avec « Reprendre ici », au premier commit.

## 2. Du chapitre aux mathématiques

1. Lire dans `docs/wip/classiques-liste-<niveau>.md` les classiques et sujets de **ce chapitre**, et eux seuls. Tous
   ceux de la liste s'écrivent ; aucun autre ne s'ajoute sans demander à David.
2. Relever (prod, lecture seule) les exercices du chapitre déjà en base : ne pas refaire, et repérer ceux que la liste
   dit à marquer « grand classique ».
3. Lire le programme du niveau (`src/lib/server/programmes/transcriptions/`), et celui de l'année suivante.
4. Écrire `data/fiches/classiques-<lot>/CONVENTIONS.md` et `PLAN-EXERCICES.md` : les **mathématiques fixées**, exercice par
   exercice (données, questions, résultats), chaque résultat vérifié par le calcul.

**Quelle fiche ?** Les outils du programme suffisent → « Grands classiques » (`classiques/`). Sinon → « Pour aller plus
loin » (`plus-loin/`), en deux sections au plus :

- « Vers la Terminale » (ou « Vers la 1re » en 2de, « Vers le supérieur » en Terminale) ;
- « Au-delà du programme ».

**Une fiche ne contient que des exercices qu'un élève du niveau peut faire seul** (David, 2026-12-24) :

- les outils du niveau suffisent (résoudre cos x = 1/2 en lisant le cercle, en 1re) → points du niveau, rien d'autre ;
- l'exercice fait découvrir une notion de l'année suivante → l'énoncé l'explique **entièrement** avant de s'en servir. Il
  porte ses `points` de l'année suivante et `explique`, la notion en quelques mots : le script pose alors « possible aussi
  en… » au niveau du chapitre. `explique` affirme qu'un élève y arrive sans le cours suivant : relire l'énoncé, chaque
  variante comprise, avant de l'écrire ;
- l'énoncé suppose la notion connue → pas dans une fiche de ce niveau. Le réécrire, ou le laisser à l'année suivante.

Un exercice hors programme porte une `note` (lue par le prof seul) et aucun point ; ses outils s'expliquent de même.
Une fiche vide n'existe pas : ne pas créer son dossier.

## 3. Rédiger

Un agent `pedagogy-expert` (Opus) par fiche, avec `CONVENTIONS.md` et `PLAN-EXERCICES.md`. Il rend `md/ sol/ en/ sol-en/`,
`generic.txt`, `verif/assert_all.py` qui passe, `pnpm check:ubumark <dossier>` à 0 problème, et ses **écarts au plan**, à
relire. Format de `chapitre.json` et des `plan.json` : en-tête de `scripts/classiques/plan.ts`. À remplir en session
principale : nœuds de l'arbre (id **et** nom), thèmes (ADR 0058), points. Le `fiche` du plan est le titre **composé** par
l'application (« Suites · Grands classiques ») ; les `notions` du chapitre le déterminent, la simulation le vérifie.

**Les sources sont écrites dans l'exercice** (David, 2026-12-26) : données réelles ou fait historique → une ligne « Source : … »
sous les données, dans chaque énoncé, deux langues ; au corrigé pour un fait qui n'est que là. Les textes exacts se fixent dans
`PLAN-EXERCICES.md`. Le champ `source` de l'exercice reste réservé à sa provenance (sujet de bac…).

`data/` est ignoré par git : `git add -f data/fiches/classiques-<lot>/…`, avec le `.gitignore` du pilote copié avant.

## 4. Vérifier

1. `pnpm fiche:verifier data/fiches/classiques-<lot>/classiques "<titre>"`, puis `…/plus-loin`, et **relire chaque page**
   (énoncé, corrigé, deux langues).
2. `pnpm classiques:creer data/fiches/classiques-<lot>` : simulation sur la prod, en lecture.
3. `pnpm classiques:creer data/fiches/classiques-<lot> --essai-local` : écrit en local, relit, défait.

Un refus du script se corrige dans les données. Le script lui-même ne se modifie que pour un vrai défaut, test d'abord : les
autres sessions s'en servent.

## 5. Livrer

1. PR (contenu seul : pas de revue de code) → `pnpm pr:merger <n>`.
2. ⛔ **`--publier` : David seul.** Lui donner la commande, précédée de `!`, à lancer depuis le dépôt principal après le
   merge et `git pull` : `! pnpm classiques:creer data/fiches/classiques-<lot> --publier`. La session attend un geste :
   `pnpm prevenir`.
3. Après l'écriture : vérifier en base (nombre d'exercices et de sections, brouillon), puis les PDF par
   `scripts/fiches/regen-depuis-base.ts`.
4. `fait (#PR, AAAA-MM-JJ)` dans « Pris par », ligne `status:` à jour, ids des fiches dans « Notes », journal archivé dans
   `docs/archive/wip/` : commit de doc direct sur `main`.
5. « Bon moment pour `/clear`, puis `pnpm classiques lancer` pour le suivant. » La relecture et la publication des
   brouillons reviennent à David.

**Corriger un texte déjà en base** : le changer dans `data/fiches/classiques-<lot>/` (énoncé et corrigé, chaque variante, deux
langues), PR, puis `pnpm tsx scripts/classiques/corriger.ts --avant <commit d'avant la correction> <dossier>...` (simulation ;
`--publier` : David seul). Le script refuse un exercice retouché dans l'application depuis sa création.

## 6. La liste d'un niveau (avant tout lot)

Une page par niveau, `docs/wip/classiques-liste-<niveau>.md` : tous les chapitres, et pour chacun les classiques à écrire,
ceux déjà en base à marquer, les sujets « Pour aller plus loin » (avec leur section). Vérifier contre toute la banque et
contre les listes des autres niveaux qu'aucun classique n'est rangé deux fois. **David valide la page** ; alors seulement
« attend » disparaît des lignes du niveau.
