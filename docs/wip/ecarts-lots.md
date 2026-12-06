---
title: Écarts ouverts — la seule liste de travail
date: 2026-12-04
status: 3 lots en cours (atelier-lois, editeur-apercu, mathast-integrales-3)
---

# Écarts ouverts : la seule liste de travail

**Une liste, une commande** (David, 2026-12-04). Le [registre](../ecarts/registre.md) dit _quels_
écarts existent ; ce fichier dit _qui s'en occupe_. Chaque écart ouvert du registre est ici à
**une seule place** :

1. **dans un lot** (à corriger par une session) ;
2. **dans « Portés par un chantier »** (un chantier en cours le corrige dans son propre fil) ;
3. **dans « Attend David »** (un geste de David, rien à coder avant) ;
4. **dans « Suspendus ou reportés »** (décision prise de ne pas y toucher pour l'instant) ;
5. **dans « À ranger »** : écart neuf que personne n'a encore classé.

**Pour traiter les écarts, David tape `/prendre-lot`**, toujours, quel que soit le type d'écart
(V, L, M, C, D, T ou E : ceux des vérifications à l'écran vont dans les lots comme les autres). La
session range d'abord ce qui est « À ranger », puis prend le premier lot libre. La skill
[`prendre-lot`](../../.claude/skills/prendre-lot/SKILL.md) dit comment. **Plusieurs lots à la
fois : `pnpm ecarts lancer`** (range, réserve, ouvre une session tmux par lot ;
[registre-des-ecarts.md](../pratiques/registre-des-ecarts.md#pnpm-ecarts-lancer--plusieurs-lots-en-parallèle)).

Un écart neuf (`pnpm ecarts ajouter`, tâche de nuit, revue) n'a pas besoin d'être écrit ici à son
inscription : la commande de la skill le trouve toute seule (ouvert au registre, absent d'ici).
Chaque identifiant s'écrit **en entier** (`V145, V146`, jamais `V145 à V149`) : c'est ce que la
commande cherche.

## Règles

1. **Au plus six lots en cours à la fois (David, 2026-12-05), dont un seul lot mathAST** (même bibliothèque, même
   fichier de preuves `tests/ecarts/mathast.test.ts`). Typecheck et pile de test : un à la fois,
   exit 2 = attendre.
2. **Prendre un lot** : depuis le dépôt principal, `git pull --rebase`, écrire dans « Pris par »
   `ecarts-<lot> (date)`, commiter ce seul fichier, pousser **avant** tout travail. Un lot pris ne
   se prend pas.
3. **Un lot = un chantier** : sujet `ecarts-<lot>`, worktree `ubumaths-wt-ecarts-<lot>`, journal
   `docs/wip/ecarts-<lot>-progress.md` avec son bloc « Reprendre ici ». Une PR = une session ;
   après un merge, `/clear` puis `/reprendre ecarts-<lot>`.
4. **Vérifier chaque écart avant de le corriger** : une ligne peut être périmée ou déjà corrigée
   → la clore au registre en le disant, sans code.
5. **Décisions** : un lot « sans décision » se fait sans question. Dans les autres, chaque bug
   visible commence par sa phase 0 (comportements en français, attendre la réponse). Pas de
   chasse aux cas voisins : un cas voisin n'entre au registre que s'il vient d'un cas réel.
6. **Clore un lot** : barrer ses lignes au registre, écrire `fait (#PR, date)` dans « Pris par »,
   archiver son journal. Écart laissé → le déplacer dans la bonne section, avec la raison.
   Commits de doc directs sur `main`, toujours `-- <ses fichiers>`.

## Lots

Ordre de prise : de haut en bas. « Pris par » : vide = libre ; `ecarts-<lot> (date)` = en cours ;
`fait (#PR, date)` = fini.

| Lot                      | Écarts                                                               | Pris par                               | Notes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ------------------------ | -------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `lois`                   | V187, V191                                                           | fait (#3642, 2026-12-04)               | **À prendre en premier** (David, 2026-12-03) : `E(X)` tapé seul répond `EX`. Touche le code de l'Atelier que modifie `registre-reference` : lire son « Reprendre ici » avant.                                                                                                                                                                                                                                                                                                                                 |
| `a-clore`                | V165, V166, V189, V190                                               | fait (sans PR, 2026-12-04)             | V166, V189, V190 clos au registre (corrigés par #3600 et #3635, vérifiés à la sonde). V165 confié à `registre-reference` (C9).                                                                                                                                                                                                                                                                                                                                                                                |
| `lois-2`                 | V202                                                                 | fait (#3646, 2026-12-04)               | Atelier : `X = 5` après une loi sur `X` accepté sans rien dire (suite de #3642).                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `variations`             | V200, V201                                                           |                                        | `.variations` (minimum global sur une borne, `x^x`). Code de `.variations` que modifie `registre-reference` (C10b) : **attend la fin de C10b**.                                                                                                                                                                                                                                                                                                                                                               |
| `ecran-blocs`            | E93, E94, E99, D40                                                   | fait (#3649, 2026-12-04)               | Blocs à l'écran (solide, schéma en barres) ; D40 tranché le 2026-11-24 : accepter `-2,5` quand il y a aussi un point-virgule.                                                                                                                                                                                                                                                                                                                                                                                 |
| `questions-correction`   | E95, V137, L87, V156                                                 | fait (#3661, 2026-12-05)               | Correction des réponses des modèles. V156 passe par mathAST (forme factorisée) : pas en même temps qu'un lot mathAST.                                                                                                                                                                                                                                                                                                                                                                                         |
| `atelier-suites`         | V161, V167, V176, V177                                               | fait (#3652, 2026-12-04)               | Cartes de suites. Code de l'Atelier que modifie `registre-reference` : lire son « Reprendre ici » avant.                                                                                                                                                                                                                                                                                                                                                                                                      |
| `atelier-saisie`         | V136, V179, V180, V181, V182, V183, V184, V185, V186, E96, E97, V211 | fait (#3655, 2026-12-04)               | E96, E97 clos sans code (périmés). Vus à la revue, non inscrits (pas de cas réel) : `2 3^n` lu `23^n` ; `(-1)^n 2^n` sur la ligne de calcul.                                                                                                                                                                                                                                                                                                                                                                  |
| `messagerie-2`           | L128, L129, L130, L136                                               | fait (#3658, 2026-12-05)               | Relevés à la relecture du 2026-11-26, non revérifiés ; preuves à écrire.                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `messagerie-3`           | V215                                                                 | fait (#3671, 2026-12-05)               | Compteur « Messages non lus » du menu à 0 à l'arrivée (`loadUnreadCount` appelé trop tard) ; suite de #3658.                                                                                                                                                                                                                                                                                                                                                                                                  |
| `divers`                 | V140, L141, L142, L143, E98, T35                                     | fait (#3664, #3669, #3673, 2026-12-05) | Petits défauts sans zone commune (modales, cache, courriel de bienvenue, modération, carnet, purge). T35 clos sans code (faux : purge C11 en place depuis le 2026-10-11).                                                                                                                                                                                                                                                                                                                                     |
| `fiches-2`               | T38, L140, L144, L145, L146                                          | fait (#3665, #3672, 2026-12-05)        | Fiches PDF, relevés par `security-auditor` le 2026-11-28. L144 : exercice supprimé alors qu'une fiche publiée le cite (revue de #3650). L145 : ancien membre de classe et exception « correction visible » (policy par `can_access_assignment`) ; voisin de la PR 2c-1 de `versions-fiches` (chantier clos ; journal `docs/archive/wip/versions-fiches-progress.md`, § Journal de la 2c-1). L146 : policy INSERT de `worksheet_assignments` sans contrôle de la fiche visée (migration, tests d'intégration). |
| `evaluations`            | D22, D23                                                             | fait (#3666, 2026-12-05)               | Tranchés le 2026-11-24 : bouton « Archiver » ; contrôle donné à un ou plusieurs élèves.                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `carnet-notifications-2` | D37, D38, D39                                                        | fait (#3680, 2026-12-05)               | Tranchés le 2026-11-24.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `constructions-2`        | V139, D27, D28                                                       | fait (#3684, 2026-12-05)               | Moteur de géométrie ; agent `geometry-expert`. D27 : le triangle équilatéral d'abord.                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `contenu-prof`           | D41, D43                                                             | fait (#3686, #3688, 2026-12-05)        | Tranchés le 2026-11-24 : écran de rangement des exercices ; dictionnaire au prof.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `divers-2`               | L147, L148                                                           | fait (#3677, #3682, 2026-12-05)        | Petits défauts sans zone commune. L147 : RPC `get_teacher_classes_with_students` sans filtre sur le statut des membres (migration, tests d'intégration). L148 : en-tête `Referrer-Policy: strict-origin` sur les pages à jeton (relevé par `security-auditor` sur la PR de E98). Revue `security-auditor`.                                                                                                                                                                                                    |
| `atelier-conduite`       | V218, L149                                                           | fait (#3699, 2026-12-06)               | Relevés au chantier `calculatrice` (B1). V218 : `f^{\prime}` écrit par le champ MathLive non lu comme f′ (`calcTextOf`, `src/lib/atelier/natural-input.ts`). L149 : l'aperçu (`previewInput`, `src/lib/conduite/line.ts`) ne rend pas la conversion du vrai passage. `calculatrice` (B2) travaille aussi sur la conduite : lire son « Reprendre ici » avant.                                                                                                                                                  |
| `calc-statistiques`      | L150                                                                 | fait (#3701, 2026-12-06)               | Calculatrice, onglet Statistiques : une case trop imbriquée fait remonter `SecurityError` (`runStatistics` ne l'attrape pas, Fonctions et Tableau refusent « Cette valeur ne se lit pas. »). Vu à la revue de #3698. `calculatrice` (K12) travaille sur la calculatrice : lire son « Reprendre ici » avant.                                                                                                                                                                                                   |
| `atelier-lois`           | L151                                                                 | ecarts-atelier-lois (2026-12-06)       | Atelier et calculatrice : une ligne de loi avec une option à comparaison tapée au champ (`binomiale X 10 0,3 ; P(X\le4)`, `seuil P(X>k)\le 0,05`) est refusée (`calcTextOf`). Vu à la revue de K12a. `calculatrice` (K12c) travaille sur les lois : lire son « Reprendre ici » avant.                                                                                                                                                                                                                         |
| `editeur-apercu`         | E101                                                                 | ecarts-editeur-apercu (2026-12-06)     | Éditeur de modèles : l'aperçu ne suit pas une bonne réponse changée seule (`buildTemplate` dans `QuestionTemplateForm.svelte`, `QuestionPreview`). Trouvé par la nuit du 2026-12-06 (#1816 #1822), reproduit sous Chrome processeur ralenti ×8.                                                                                                                                                                                                                                                               |
| `formatdate`             | M55                                                                  |                                        | `formatDate` recopiée 82 fois, touche tous les fichiers : **seul, en dernier**, quand aucun autre lot n'est en cours.                                                                                                                                                                                                                                                                                                                                                                                         |

### Lots mathAST (un seul à la fois, dans cet ordre)

Chaque bug visible y demande un choix de forme : phase 0 avec David. Sondes par le chemin de
l'Atelier (`runInput`), jamais `pnpm math`. Agent `mathast-expert`, revue `code-reviewer` en Opus.
`registre-reference` travaille aussi dans `mathAST/cli` : lire son « Reprendre ici » avant.

| Lot                     | Écarts                                                                     | Pris par                                 | Notes                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ----------------------- | -------------------------------------------------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `mathast-accolades`     | E100, V209                                                                 | fait (#3696, 2026-12-05)                 | **En premier** : régression de C10b-3 (#3648), #1333 grapheur rouge chaque nuit. `toCustom` écrit `3{x^2}/(x^3-2)`, que la ligne du registre refuse (aire, et sans doute zéros, tangente, asymptotes de la vue Graphe). V209 (accolades dans le texte d'une réponse, `toCustom`) vient de `mathast-divers` : même écriture. Code de `registre-reference` (vue Graphe, `mathAST/cli`) : lire son « Reprendre ici » avant.      |
| `mathast-integrales`    | V17, V64, V98, V99, V100, V101, V205, V206, V210                           | fait (#3700, 2026-12-06)                 | Intégrales et primitives. V205 : aire de la partie entière (saut pris pour une singularité). V206 : `e^(-x^2)/sqrt(x)` sur [0 ; 1] dit « diverge ». V210 : `1/sqrt(abs(x-1.3))` de 1 à 2 refusée (même famille).                                                                                                                                                                                                              |
| `mathast-integrales-2`  | V219, V220, V221                                                           | fait (#3702, 2026-12-06)                 | Suite de `mathast-integrales` (#3700). V219 : saut collé à une borne où f est définie dit « pas définie » au lieu de « pas continue » (`refusalAt`, `singularity.ts`). V220 : `.intégrer` refuse une partie de la famille eᵃˣ·sin/cos(bx) (IPP cyclique). V221 : `.intégrer eˣ sin x + x` laisse la réponse développée, le « Comment ? » factorise.                                                                           |
| `mathast-integrales-3`  | V222                                                                       | ecarts-mathast-integrales-3 (2026-12-06) | Suite de `mathast-integrales-2` (#3702). « Comment ? » de l'IPP cyclique : parité non montrée (`cos(−2x)` → `cos(2x)` sans étape), « On sort le signe − » sans moins tapé (`pipeline.ts`, branche `extractExpTrigPattern`).                                                                                                                                                                                                   |
| `mathast-solveur`       | V141, V142, V145, V146, V147, V148, V149, V150, V164, V197, V198           |                                          | Solveur et domaine. V164 en premier (David, 2026-12-01).                                                                                                                                                                                                                                                                                                                                                                      |
| `mathast-refus-valeurs` | V168, V169, V170, V171, V172, V173, V174, V175, V193, V213, V214           |                                          | Calcul hors du domaine non refusé, valeurs approchées fausses, `mod`. V213 : fonction d'un complexe qui perd sa partie imaginaire (`exp(i)` → e). V214 : refus manqué quand le calcul exact simplifie d'abord (`=0*ln(0)` → 0). Inscrits par `registre-reference` (C10c), antérieurs, non portés par lui.                                                                                                                     |
| `mathast-commandes`     | V151, V152, V153, V154, V157, L137, L138, L139, V204, V208, V216, V217     |                                          | `avec x > 0`, phrases des commandes, lecture sans parenthèses. V204 : `g'(3)` sur \|x − 2\| dit « sans définition » au lieu du refus de dériver. V208 : `.tangente abs(x) en -3` approchée (même refus de dériver). V216 : `.résoudre 2+2` répond « Je n’ai pas su lire cette expression » au lieu de « L’entrée doit être une équation ». V217 : `.dériver` tapé seul, même phrase de lecture ratée (même famille que V216). |
| `mathast-decisions`     | D31, D32, D34, D36                                                         |                                          | Tranchés le 2026-11-24 (D31 : ℝ privé de 1/2).                                                                                                                                                                                                                                                                                                                                                                                |
| `mathast-limites-2`     | V212                                                                       |                                          | Limites de lycée non conclues (`arctan` en ±∞, `x e^(1/x) - x`, `ln(1+e^x) - x`…) ; `.asymptotes` se replie sur une approchée.                                                                                                                                                                                                                                                                                                |
| `mathast-equivalence`   | V199                                                                       |                                          | Racines n-ièmes (n ≥ 3) d'une fraction : écritures égales non jugées équivalentes.                                                                                                                                                                                                                                                                                                                                            |
| `mathast-divers`        | V34, V78, V79, V83, V86, V87, V97, V102, L15, L25, L66, L67, L68, L72, M39 |                                          | À recouper en deux si la session s'étire. L66 : aucune saisie ne le déclenche. V209 passé dans `mathast-accolades`.                                                                                                                                                                                                                                                                                                           |

## Portés par un chantier

| Écarts     | Chantier             | Où                                                                                                                |
| ---------- | -------------------- | ----------------------------------------------------------------------------------------------------------------- |
| V194, V195 | `registre-reference` | PR C10b (questions du dessin : extremums, asymptotes)                                                             |
| V207       | `registre-reference` | prochaine action (`.tangente sin(x) en pi/4`, π refusé), avant C10b-4                                             |
| V196       | `registre-reference` | PR C10c (grille)                                                                                                  |
| D30, V203  | `registre-reference` | l'étape D (`pnpm math` répond comme l'Atelier)                                                                    |
| V165       | `registre-reference` | C9 (retrait du sac : `a := 2` puis `f(3)` sans contexte ; l'Atelier, `pnpm math` et le contexte répondent déjà 6) |
| V188       | `calculatrice`       | K11b (réponse rangée de `.ajustement`)                                                                            |

Un chantier qui finit sans corriger un de ses écarts le remet dans un lot.

## Attend David

| Écarts   | Ce que David doit faire                                                                                                                                   |
| -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| E21      | Publier des énigmes (contenu ; le code est prêt).                                                                                                         |
| V117     | Les 4 images des cartes VIP de Mathémo (consignes : `~/Downloads/consignes-cartes-vip-mathemo.md`) ; ensuite `/reprendre ecarts-interface-eleve` vérifie. |
| T13, T19 | Conformité, sur papier avec lui : registre des sous-traitants (Groq), essai de restauration.                                                              |
| T14      | Identité de l'éditeur, statut, directeur de publication (mentions légales).                                                                               |
| T15      | Ranger les 6 DPA dans son Drive, relire `conformite/violation-de-donnees.md`.                                                                             |
| D42      | Relire trois passages des programmes.                                                                                                                     |
| C13      | Relire les récits du chiffrement, puis archivage du journal.                                                                                              |
| L148     | `deploy:prod` (#3677, #3682) ; ensuite une session vérifie l'en-tête en prod (`curl -sI`) et barre la ligne.                                              |
| M4       | Migration destructive (table `worksheet_instances`) : explication à David, `db:migrate` lancé par lui.                                                    |

## Suspendus ou reportés

- **Tuteur IA suspendu** (D21, 2026-11-03) : V31, V112, V113, V114, V115, L32, L33, L94, L95,
  L96, L97, L98, L99, L100, L101, L102, L103, L104, L105, L106, L107, M46, T24, C35, C36, D25.
- **Reportés par David** : D6 (formes de points du grapheur), D33 (chantier SEO), D35 (bascule au
  fil des relectures), D46 (carte `f′`, conception à part), V48 (attend le sélecteur résumé /
  détaillé de l'Atelier).
- **Connus, non corrigés** : E13 et E88 (rendu de MathLive lui-même), E64 (aucun contenu touché
  en base, à reprendre si un auteur en a besoin), L126 (à faire avant de rallumer l'anti-triche).

## À ranger

Rien.

## Lots finis (avant le 2026-12-04)

`commentaires` (#3258) · `morts-utilitaires` (#3259) · `morts-routes` (#3261) ·
`morts-interface` (#3260, #3268) · `fiches` (#3267, #3275) · `blocs` (#3266, #3270) ·
`geometrie` (#3271) · `constructions` (#3284, #3317) · `cache` (#3277, #3280) ·
`interface-prof` (#3276) · `interface-eleve` (#3288, #3325, #3330 ; reste V117, qui attend
David) · `cours-evaluations` (#3291, #3300) · `carnet-notifications` (#3333, #3339) ·
`moderation-surveillance` (#3320, #3324, #3327, #3332) · `messagerie` (#3328) ·
`mathast-limites` (#3338) · `mathast-second-degre` (#3417) · `mathast-ln` (#3432) ·
`mathast-trigo` (#3554). Leurs notes détaillées : `git show 09a6c7b7ae:docs/wip/ecarts-lots.md`.

Avant le 2026-12-04, les écarts passaient par quatre chemins (`/prendre-lot`, le chantier
`ecarts-a-trier` pour les E, le dossier `ecarts-tri/`, et des écarts rangés nulle part) : le
chantier et le dossier sont archivés dans `docs/archive/wip/`.
