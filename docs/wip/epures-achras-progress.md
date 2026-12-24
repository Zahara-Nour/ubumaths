# Les Épures d'Achras — journal

## Reprendre ici

_Mis à jour le 2026-12-24, lot 3 : outil et modèles en prod (0.176.0), modèles créés en brouillon._

- **État** : étapes 1 à 4 finies, récréation mergée (#4519), le jeu `/games/epures` est en prod
  (0.174.0). Lot 2 : juge prêt (#4521, #4523), 3 modèles dans `scripts/questions/epures-lot2` (§ Les modèles du
  lot 2), **publiés** en prod (2026-12-24), ajoutés à `MODELES_DU_JOUR`. Épure du jour et classement : en prod (0.175.0).
- **Prochaine action** : lot 3, brouillons créés en prod ; rangement (`20261224174305`) à jouer au merge ; puis David relit et
  publie. Les figures n'entrent dans l'épure du jour qu'au `deploy:prod` suivant (liste `MODELES_DU_JOUR`).
- **En attente de David** : relire les 4 brouillons dans `/dev/modeles`, puis
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/epures-lot3 --publier` ; ensuite un `deploy:prod`.
- **Pièges** : ne pas nommer un trait `e` (nombre d'Euler) ; nommer la droite de la figure `BC`, pas `d`
  (les messages du juge la citent) ; points cachés non comptés comme départ ; tout point dont la solution se
  sert doit être dans la fenêtre ; centre d'un cercle : `c = cercle_circonscrit(A, B, D)`, jamais un centre
  O caché (« déjà dans la figure »).
- **Worktree** : `ubumaths-wt-epures-achras-lot3-suite`, branche `feat/epures-achras-lot3-suite`.

Démarche : [nouveau-defi.md](../pratiques/nouveau-defi.md) · piste 3 de
[jeux-mathematiques-idees.md](jeux-mathematiques-idees.md).

## Le relevé (2026-12-21)

Ce que la figure à compléter (` ```figure-a-completer `, case `figure`) fait déjà :

- instruments sur papier uni : règle (droite), équerre, compas, report, rapporteur, règle
  graduée ; `outils:` restreint la palette ;
- aimantation : un toucher va à un point nommé, sinon à une intersection de deux traits, sinon
  sur un trait ; un point qui n'est rien de cela est « placé à l'œil », **faux même s'il est bien
  placé** ; une droite doit passer par deux points construits ;
- juge par positions (1e-9), tout ou rien, `judgeConstruction`
  (`src/lib/questions/construction/judge.ts`) ;
- sur papier uni, constructions jugées : médiatrice, milieu par la médiatrice, bissectrice,
  cercle circonscrit, symétriques, image par rotation, homothétie, translation, triangles,
  programmes de construction.

Ce qui manque pour une épure :

- compter les gestes, un budget, les étoiles ;
- des constructions pas encore jugées sur papier uni (voir le relevé ci-dessous) ;
- un marqueur qui dit « défi » au tirage des jeux de classe (Q2).

### Relevé des outils de géométrie (2026-12-21, demandé par David avant ses réponses)

Trois moteurs, un seul langage de figures :

- `geometry-core` (~37 000 lignes) : le langage de figures (93 instructions), la `Figure` et son
  graphe de dépendances ; dessine le bloc ` ```figure `, les figures stockées, l'Atelier.
- `constructions-v2` (~11 000 lignes) : les constructions animées (`/constructions`). Voies
  `@euclide` déjà écrites : médiatrice, bissectrice, perpendiculaire, parallèle, cercle
  circonscrit, report d'angle (`transporte`), triangle équilatéral, report de longueur.
  Bibliothèque : 86 constructions classiques (lots 1 à 4 : compas seul, tangentes, polygones
  réguliers…).
- `questions/construction` (~16 000 lignes) : la case `figure` de l'élève. `constructionOf`
  (`instruments.ts`) refait la construction de proche en proche à partir des coordonnées : point
  construit = point de départ ou intersection de deux traits construits ; exceptions voulues
  (compas piqué n'importe où sur un axe, deux cercles de même rayon pris à l'œil, équerre sur un
  point quelconque d'un côté).

Ce qui en découle pour les épures :

- **Pas besoin d'un juge « on déforme »** : `constructionOf` refuse déjà tout ce qui n'est pas
  construit.
- **La réponse ne garde que la figure finale** (20 objets au plus, `answer.ts`) ; « Effacer »
  retire le dernier objet sans trace. Compter les gestes = compter les traits gardés, sauf à
  ajouter un historique à la réponse.
- **La graine existe** : les variables `{{…}}` d'un modèle passent dans la figure ; le serveur
  sait refaire la question.
- **Perpendiculaire et parallèle** sont jugées, mais l'auteur doit mettre l'équerre dans
  `outils:` sur papier uni ; au compas seul, le juge les accepterait probablement (à prouver par
  un test).
- **Pas encore jugés** : centre d'un cercle donné, tangente, carré au compas, report d'angle.
  Piste : ouvrir `point/droite/cercle X = <expression>` à n'importe quelle expression du langage
  sur papier uni pour une épure (à vérifier : pourquoi la liste est fermée aujourd'hui).
- **Descente** : la liste blanche (`figure` seul, nom exact) écarte déjà `figure-a-completer`.
  **Jeux de classe** : la figure à compléter n'est pas écartée (Q2).

### Les deux vérifications (2026-12-21, essai jetable, non commité)

Test lancé sur le vrai juge (`judgeConstruction`), figure (d) oblique, A hors de (d) :

| Essai                                                                     | Résultat                                                                                                                                                               |
| ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Perpendiculaire au compas seul, `outils: droite, compas`                  | **refusée à l'écriture** : « la perpendiculaire se trace à l'équerre » (`construction-parser.ts`)                                                                      |
| Même tracé, équerre dans la palette mais pas utilisée                     | **juste** (4 gestes : 3 cercles, 1 droite)                                                                                                                             |
| Même chose en 3 gestes (cercles centrés sur les points **cachés** de (d)) | **juste** : un point caché compte comme point de départ (piège pour une épure)                                                                                         |
| Droite bien placée, à l'œil                                               | faux, « tracée à l'œil »                                                                                                                                               |
| Tangente : `droite t = perpendiculaire(A, droite(O, A))`                  | **attendu faux** : le juge prend la droite intérieure (OA) pour l'attendu (le nom interne est posé sur l'appel imbriqué, comme pour `distance`) ; (OA) est jugée juste |
| Tangente par une droite cachée de la figure, `perpendiculaire(A, oa)`     | juste au compas (5 gestes), (OA) refusée ; mais la garde d'auteur refuse (« oa n'est pas tracée, l'élève ne peut pas y poser l'équerre »)                              |

Pourquoi la liste des droites est fermée (`assertLines`, `line.ts` ; journal archivé
`controles-figure-progress.md`) : **pas le juge**, qui est générique (« une droite construite qui
recouvre l'attendue »). Ce sont les **gardes de faisabilité** propres à chaque construction (la
médiatrice a 2 unités dans la fenêtre, les cercles s'y coupent…), les **messages sur mesure** et le
**dessin du corrigé**. Une expression quelconque n'a aucune garde qui dise si l'élève peut la
construire dans la fenêtre.

Piste qui en découle : **l'épure porte sa solution** (les gestes de la plus courte construction
connue, écrits par l'auteur) ; la garde la fait passer au juge (preuve qu'elle est faisable dans la
fenêtre), son nombre de traits donne le budget, et elle sert de corrigé.

## Phase 0 de l'étape 1 (le bloc)

Questions posées à David le 2026-12-21 (voir la conversation) :

- **Q1** : nouveau bloc ou réglage du bloc existant ?
- **Q2** : comment les jeux de classe reconnaissent une épure ?
- **Q3** : qu'est-ce qu'un geste ?
- **Q4** : budget de gestes dans une série : note, ou seulement indication ?
- **Q5** : instruments permis (règle et compas seuls, ou aussi l'équerre) ?
- **Q6** : les premières épures (liste et niveaux) ?
- ~~**Q7**~~ : retirée (les variables `{{…}}` donnent déjà une figure par élève ; pas de juge « on déforme »).
- **Q8** : l'épure porte-t-elle sa solution, écrite par l'auteur (preuve de faisabilité, budget, corrigé) ?

Réponses de David :

Toutes le 2026-12-22 (Q2 de sa main, les autres en validant mes recommandations) :

- **Q1** : un réglage du bloc existant `figure-a-completer` (ex. `gestes: 4`), pas de nouveau bloc.
- **Q2** : une épure est **écartée des jeux de classe** (trop longue, la rapidité y compte).
- **Q2 bis** : les constructions ordinaires (sans budget) **restent** dans les jeux de classe.
- **Q3** : un geste = un trait encore là à la fin (droite, cercle, report) ; un trait effacé ne compte pas.
- **Q4** : en série, juste mais trop long = juste, avec « construite en 5 gestes, on peut en 4 » ;
  dans le défi (récréation), tenir le budget fait la réussite.
- **Q5** : épure = règle et compas seuls ; l'équerre reste aux figures ordinaires (6e).
- **Q6** : lot 1 = classiques (médiatrice, milieu, bissectrice, perpendiculaire et parallèle au
  compas, triangle équilatéral) écrits avec leur solution ; lot 2 = constructions libres
  (tangente, centre d'un cercle, carré…), après correction des deux pièges.
- **Q8** : oui, l'épure porte sa solution écrite par l'auteur : passée au juge à l'écriture
  (preuve de faisabilité), son nombre de traits = budget, elle sert de corrigé.

## Découpage de l'étape 1 (validé par David le 2026-12-22)

**Nominal**

1. `gestes: 3` dans `figure-a-completer` fait de la figure une épure ; sans lui, rien ne change.
2. L'auteur écrit sa solution, trait par trait ; elle passe au juge à l'écriture et sert de corrigé.
3. Construction juste, dans le budget : « juste ».
4. Juste mais trop longue : « juste », avec « Construite en 5 gestes, on peut en 4. »
5. Palette : règle et compas seulement (droite, segment, compas, report, point).
6. Perpendiculaire et parallèle au compas acceptées dans une épure.
7. Une question qui contient une épure n'est jamais tirée dans un jeu de classe ; les autres
   figures à compléter y restent.

**Limite**

8. Un trait effacé ne compte pas ; un point placé non plus ; un segment compte comme une droite.
9. Moins de gestes que l'auteur : « juste », sans message.
10. Trait inutile laissé sur la figure : il compte.
11. Point caché de la figure : ne sert pas de point de départ dans une épure.
12. Figure à variables : la solution est vérifiée pour les valeurs tirées, pas pour un seul exemple.

**Erreur**

13. Construction fausse : message habituel du juge, rien sur les gestes.
14. Tracé à l'œil : faux, comme aujourd'hui.
15. Refusé à l'écriture, message en français : solution absente, solution jugée fausse, nombre de
    traits différent de `gestes:`, équerre / rapporteur / règle graduée dans `outils:`, budget hors
    de 1 à 20, `gestes:` dans une figure de travail ou sur quadrillage.

**Lot 1** : médiatrice, milieu, bissectrice, perpendiculaire, parallèle, triangle équilatéral.

**Réponses de David (2026-12-22)** : D1, le budget n'est **pas** montré pendant la recherche en
série, seulement après Valider (la récréation l'affichera) · D2, l'outil Report est permis, 1 geste ·
D3, les points cachés ne servent pas de départ, dans les épures seulement.

## Revue de l'étape 1 (2026-12-22)

Syntaxe retenue : `gestes: 3` et une ligne `tracer: c = cercle(A, passant=B)` par trait ;
`tracer: P = intersection(c, d, 1)` nomme un croisement et ne compte pas.

- **D4 (David, 2026-12-22)** : dans une épure, la perpendiculaire et la parallèle admettent un compas
  piqué en un point construit et ouvert **au hasard** : ses croisements avec une droite construite sont
  construits. Pas pour le triangle. Garde : un croisement libre posé pile sur la droite cherchée ne
  compte pas (sinon un point placé à l'œil passerait).
- Corrigés : deux triangles au corrigé (C de l'autre côté), tests du corrigé PDF, rapporteur forgé,
  20 gestes avec un point à placer (19 au plus), nom de `tracer:` déjà pris.
- Pas fait : regarder un PDF compilé (seul le code Typst est testé).

## Étape 2 : les modèles du lot 1 (2026-12-23)

Validé par David le 2026-12-23 : 7 modèles, leurs niveaux et leurs variations.

| Modèle                        | Niveau | Point | Gestes   | Variations                                       |
| ----------------------------- | ------ | ----- | -------- | ------------------------------------------------ |
| Médiatrice                    | 6e, 5  | 6-166 | 3        | horizontal, oblique, côté d'un triangle          |
| Milieu                        | 6e, 4  | 6-167 | 3        | les mêmes                                        |
| Triangle équilatéral          | 6e, 2  | 6-173 | 4        | horizontal, oblique, vertical                    |
| Bissectrice                   | 6e, 3  | 6-172 | 4        | aigu, obtus, angle d'un triangle                 |
| Perpendiculaire passant par A | 6e, 5  | 6-167 | 3 puis 4 | A hors de la droite, A sur la droite             |
| Hauteur                       | 5e, 8  | 5-131 | 3        | angles aigus, [BC] oblique, angle obtus          |
| Parallèle passant par A       | 5e, 8  | 5-133 | 3        | presque horizontale, oblique, côté d'un triangle |

- **Énoncé** : « À la règle et au compas, construis …, avec le moins de traits possible. » Le nombre visé
  n'y est pas (D1).
- **Modèles publiés voisins** (relevé en prod le 2026-12-23) : `ed444b1d` (médiatrice) et `03bf0d26`
  (bissectrice) se font déjà au compas en 6e, sans budget ; `9dc37ad2` (hauteur) à l'équerre sur
  quadrillage. Les épures n'ajoutent que le budget, et sortent des jeux de classe.
- **Choix de points à relire par David** : milieu et perpendiculaire sur 6-167 (problèmes sur la
  propriété de la médiatrice), parallèle sur 5-133 (parallélogramme par ses côtés).
- **Preuves** : 71 specs vertes, réponses calculées en Python sans le moteur ; 300 tirages par
  variation, la solution de l'auteur jugée à chacun ; écran 390 px (énoncé et corrigé des 20 variations,
  médiatrice juste, trop longue et fausse).

## État des lieux des réponses (2026-12-23, demandé par David)

Principe posé par David : un élève connecté qui répond à un modèle lié à un point du programme, **où que
ce soit**, doit voir sa réponse traitée (révisions, suivi des acquis). Il refuse « seul le premier essai
compte ». Lu dans le code ; chiffres de prod du jour.

**Une réponse enregistrée** = fiche de révision (FSRS), trace `skill_attempts`, suivi du point par trigger,
entrée au paquet Programme. Deux cœurs : `recordStudentAttempt` et `recordSeriesReviews` ; la révision
écrit la sienne (`recordSrsReviewAttempt`).

| Où l'élève répond à un modèle                          | Pris en compte                                 |
| ------------------------------------------------------ | ---------------------------------------------- |
| Saisie, Flash-cards, Contrôle blanc, Course (libres)   | oui, juste et faux                             |
| « Revoir » les ratées (Saisie, Flash-cards)            | **non**, premier tour seulement                |
| Contrôle envoyé à l'heure                              | oui                                            |
| Contrôle en retard, ou commencé et jamais envoyé       | **non**                                        |
| Révision d'un paquet ou d'un chapitre                  | oui                                            |
| Bataille contre le Czar, Grand Prix                    | oui, sans garder la réponse tapée              |
| Descente (aucun lien n'y mène)                         | oui                                            |
| Comptes de Mère Ubu (bloc `rayer`, modèle non cité)    | **non** ; 4 des 6 modèles `rayer` ont un point |
| En classe (écran du prof), fiche imprimée, sans compte | non, pas d'élève identifié                     |

**Hors modèles** : les exercices ont des points (`exercise_curriculum_points`) mais une maîtrise à part, qui
n'alimente pas le suivi des points ; Python et Blockly, corrigés par l'appli, n'ont aucun point.

**Plusieurs essais le même jour : trois règles.**

- Série d'un chapitre (`series-mastery.ts`) : dernière réponse du jour, juste sur les deux derniers jours.
- Suivi d'un point (`update_student_point_state`) : les 3 dernières réponses (5 en `fluence`), **sans
  regarder le jour** ; un point peut être acquis en une soirée.
- Révisions : meilleur du jour pour Flash-cards, cartes de cours et révision d'un chapitre ; **chaque
  réponse** pour tout le reste (Saisie, Contrôle blanc, Course, contrôle, jeux, paquets).

**Modèles publiés** : 4 898, dont 430 cartes de cours, 4 347 avec un point, **121 sans point** (ni suivi ni
paquet Programme ; la fiche de révision et la trace existent). Les 7 épures ont un point.

Déjà décidé ([ADR 0038](../adr/0038-contenu-d-une-trace.md)) : une trace par essai ; jamais le tracé d'une figure.

### Règle générale (2026-12-23)

- **Validé par David** : toute réponse d'un élève connecté à un modèle est enregistrée, juste ou fausse,
  **récréation comprise** (remplace « la récréation ne compte pas comme du travail », 2026-12-19). Les
  Épures la suivent dès le départ ; les Comptes de Mère Ubu sont à corriger ensuite.
- **Demandé par David** : une règle commune pour les essais du même jour, acquis **et** révisions.
- **Validé par David (2026-12-23)** : acquis (série et point) = dernière réponse du jour par modèle, réussites
  sur deux jours différents ; révisions = chaque réponse compte partout (fin du « meilleur du jour »,
  [ADR 0016](../adr/0016-auto-evaluation-meilleur-resultat-du-jour.md)).
- **Simulé sur le vrai moteur FSRS** (prochaine révision, question revue à 46 jours) : juste 163 j ; 10 justes
  le même jour 163 j ; ratée 3 j ; ratée puis juste 3 j ; 3 ratées puis juste 1 j ; ratée puis juste au
  « meilleur du jour » 163 j. L'abus qui motivait l'ADR 0016 (se déclarer juste plusieurs fois pour
  repousser) ne marche plus depuis la correction de l'algorithme du 2026-11-15.
- **Existant en prod** : 16 points acquis, dont 13 en un seul jour (7 élèves). David : on les **recalcule**.
- **À reprendre dans le code** : `update_student_point_state`, `reviewBestOfDay` et ses appels ; `isPointLost`
  (Mathoux) croirait « perdu » un point réussi un seul jour et endormirait le Mathou.

## Étape 4 : la récréation (2026-12-23)

**Tranché par David (« je valide », 2026-12-23)** :

- **Q1** compte comme du travail : oui ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)).
- **Q2** jouable sans compte ; gains (et classement, plus tard) réservés aux élèves connectés.
- **Q3** campagne de 20 épures, les 20 variations des 7 modèles publiés ; avancement dans le navigateur.
- **Q4** épure du jour et classement de l'école : **après le lot 2** (7 constructions, la même reviendrait chaque semaine).
- **Q5** une gidouille par jour, à la première épure réussie, rejugée par le serveur.
- **Juste mais trop longue** : pas gagnée, aucun gain, mais réponse enregistrée **juste**, comme en série.

### Phase 0 (validée par David le 2026-12-23, accès aux données et ajouts compris)

**Nominal**

1. Carte « Les Épures d'Achras » dans « Jeux », page publique `/games/epures`.
2. 20 épures numérotées, les mêmes figures pour tous : médiatrice (1 à 3), milieu (4 à 6), triangle équilatéral
   (7 à 9), bissectrice (10 à 12), perpendiculaire (13 et 14), hauteur (15 à 17), parallèle (18 à 20).
3. L'énoncé est celui du modèle, sans décor. Le nombre de gestes visé et le nombre de gestes tracés sont affichés.
4. Juste et dans le budget : épure gagnée, la suivante s'ouvre. Moins de gestes que l'auteur : gagnée aussi.
5. Juste mais trop longue : « Juste, mais en 5 gestes : on peut en 3. » Pas gagnée ; **la suivante s'ouvre quand même**.
   L'élève peut effacer et recommencer.
6. Élève connecté : chaque construction vérifiée, juste ou fausse, compte comme une réponse au modèle.
7. Première épure gagnée du jour : 1 gidouille. Valeur pour le bonus de la semaine : 2 (épures 1 à 6), 3 (7 à 12),
   4 (13 et 14), 5 (15 à 20).

**Limite**

8. Sans compte, prof ou parent : tout se joue, rien n'est enregistré ni gagné.
9. Élève sans consentement parental : pareil, avec le message habituel.
10. Élève sans école : la réponse compte, pas de gidouille.
11. Épure déjà gagnée : elle se rejoue, la réponse compte, pas de seconde gidouille le même jour.
12. Autre appareil ou navigateur effacé : on repart de l'épure 1.
13. Même construction revérifiée sans rien changer : une seule réponse.
14. Ni indice ni corrigé dans le jeu.

**Erreur**

15. Construction fausse ou tracée à l'œil : message habituel du juge, rien d'effacé.
16. Envoi forgé (épure inconnue, construction illisible) : 400, rien d'enregistré ni versé.
17. Serveur en panne : l'épure reste gagnée à l'écran, « Gidouille non enregistrée, réessaie plus tard ».
18. Réponse non enregistrée : la gidouille est versée quand même, l'erreur est journalisée.
19. Modèle dépublié : l'épure est dite indisponible et ne bloque pas la suivante.

**Base et accès** : une migration additive, le type `epures` dans la liste blanche de `credit_daily_game_reward`. Aucune
table. **Personne ne lit rien de plus qu'avant.**

**Compendium** : une ligne à la fiche du Professeur Achras.

**Ajouts de Claude, validés avec le reste** : la suivante s'ouvre après une épure juste mais trop longue (5), les
valeurs du bonus de la semaine (7), ni indice ni corrigé (14).

### Écriture (2026-12-23)

- `src/lib/games/epures/` (campagne, juge, avancement), `src/lib/server/games/epures-modeles.ts` (variation + graine
  8100 + n), `epures.ts`, route `POST /api/games/epures`, `EpurePartie.svelte`, page, catalogue, plan du site.
- Épure indisponible → 404 `epure_indisponible` ; construction illisible → 400.
- Intégration rouge sans la migration (gidouille en échec, libellés absents), verte avec.
- Vu à l'écran (téléphone, 390 px) : les 20 figures ; médiatrice fausse, trop longue, gagnée au toucher
  (`e2e/verifs/epures-achras.spec.ts`).
- Revues sans finding bloquant (code, sécurité). Corrigé : figure pleine annoncée, épure changée depuis l'ouverture
  de la page dite sans « Réessayer », envoi perdu qui repart. Gardé : page sans cache (20 tirages, 11 à 46 ms).

## Lot 2 : les expressions imbriquées, puis la phase 0 (2026-12-24)

**Corrigé** : l'objet attendu est celui que vaut l'expression, plus le premier objet étiqueté ; dans une épure,
`droite` et `point` admettent toute expression (la solution prouve la faisabilité) ; compas ouvert au hasard
(D4) admis aussi pour `hauteur(…)`, une perpendiculaire, une parallèle ou une bissectrice imbriquées. Revue Opus :
rien de bloquant ; corrigés aussi, points de la solution hors de la fenêtre et droite attendue déjà tracée.
Pas fait : aucune garde contre deux croisements presque confondus (droite et cercle quasi tangents).

**Sonde sur le vrai juge** (une figure par construction) :

| Construction                                    | Gestes de la solution essayée | Garde                                           |
| ----------------------------------------------- | ----------------------------- | ----------------------------------------------- |
| Tangente en A au cercle de centre O (O visible) | 4                             | passe                                           |
| Centre d'un cercle, A et B marqués dessus       | 5                             | passe                                           |
| Carré de côté [AB]                              | -                             | refusé : `carre` n'est pas admis dans une épure |

Ces nombres sont ceux des solutions essayées, pas des minimums prouvés.

**Questions à David** :

- **L1** : l'élève peut-il prendre un point **au hasard sur un cercle** déjà tracé (tangente, centre) ? Le juge
  le comptait « à l'œil ». → **Oui (David, 2026-12-24)**, dans les épures ; codé pour `droite` et `point`
  (`freeOnCircles`), sauf un point posé sur la réponse elle-même.
- **L2** : quelles constructions dans le lot 2, et à quel niveau ? → **Validé par David (2026-12-24)** : centre
  d'un cercle nu (5 gestes, 6e) ; tangente en A, centre donné (4 gestes, 2de) ; tangente en A, centre inconnu
  (3 gestes, 2de, plus difficile). Niveaux vérifiés ensuite : centre confirmé en 6e (cercle
  circonscrit) ; « tangente » à un cercle absente du collège et de la 2de (trouvée en 1re technologique seulement).
- **L2 bis** : niveau des tangentes ? → **4e (David, 2026-12-24)**, énoncé « Trace la droite qui passe par A et qui est
  perpendiculaire au rayon [OA] », le mot tangente en complément. Les 3 gestes à centre inconnu (P quelconque sur le
  cercle ; cercle de centre P passant par A, qui recoupe en B ; cercle de centre A passant par B, qui recoupe le
  premier en C ; droite (AC)) se démontrent par triangles isocèles et somme des angles : 4e possible.
- **L3** : le carré ? → **hors du lot 2 (David, 2026-12-24)**, gardé pour un lot 3 de figures longues (hexagone,
  carré inscrit) ; il faudra étendre l'épure à `carre`.

**Revue Opus de L1 (2026-12-24)** : un bloquant, corrigé. Le croisement d'un trait à l'œil avec un cercle passait
pour un point libre et transmettait la position devinée (diamètres refaits sur leurs bouts : centre à l'œil jugé
juste) ; `carriesEyeballed` le refuse. Corrigé aussi : deux cercles de même rayon ouverts à l'œil jusqu'au point à
placer. **Limite connue** : le juge ne voit que la figure finale ; un trait à l'œil dont on refait les bouts puis
qu'on **efface** ne laisse pas de trace. Il faut le vouloir, et viser une réponse aux coordonnées rondes
(au centième) : dans les modèles, donner au centre des coordonnées non rondes.

### Les modèles du lot 2 (2026-12-24)

| Modèle                   | Niveau | Point | Gestes | Variations                                  |
| ------------------------ | ------ | ----- | ------ | ------------------------------------------- |
| Centre d'un cercle       | 6e, 8  | 6-207 | 5      | cercle nu, cercle circonscrit à un triangle |
| Tangente, centre donné   | 4e, 8  | 4-036 | 4      | A à droite, A en bas                        |
| Tangente, centre inconnu | 4e, 9  | aucun | 3      | A à droite, A en bas                        |

- **Centre donné, solution de 4 gestes** : cercle de centre P (pris sur le cercle) passant par A, droite (OA) qui le
  recoupe en M, droite (MP) qui le recoupe en N, droite (AN). C'est le triangle rectangle inscrit dans un cercle,
  au programme de 4e (4-036).
- **Relevé en l'écrivant** : la construction en 3 gestes du centre inconnu marche aussi quand O est marqué, depuis
  L1. Le budget de 4 est donc battable (jugé juste, sans message) ; **gardé à 4 (David, 2026-12-24)** ; la description ne dit pas « la plus courte connue ».
- **À relire par David** : le point 6-207 (construire le cercle circonscrit) pour le centre ; pas de point pour la
  tangente à centre inconnu (aucun point de 4e ne convient).
- **Preuves** : 34 specs vertes, réponses calculées en Python sans le moteur ; 300 tirages par variation, la solution
  de l'auteur jugée à chacun, croisements dans la fenêtre et séparés d'au moins 0,6 cm ; écran 390 px, énoncé, réponse
  et correction. Vu à l'écran seulement : un `vecteur(...)` passé en argument se dessinait dans la figure (retiré).

## Épure du jour et classement de l'école (2026-12-24)

### Phase 0 (validée par David le 2026-12-24, accès compris)

Même mécanique que le Compte du jour (`comptes_daily_wins`, `comptes_school_leaderboard`), sauf ce qui suit.

**Questions à David**

- **J1** : quelles constructions tombent en épure du jour ? → **Toutes, tangentes de 4e comprises (David, 2026-12-24)**
- **J2** : juste mais trop longue, compte-t-elle au classement ? → **Non (David, 2026-12-24)** : il faut
  tenir le budget ; l'élève peut recommencer toute la journée.
- **J3** (accès) : un élève lit le prénom et le nombre d'épures du jour gagnées ce mois-ci des élèves de **son école**,
  et ses propres réussites ; un prof lit le même classement pour son école, comme pour les Comptes. → **Oui (David, 2026-12-24)**,
  et `db:migrate` après le merge aux conditions habituelles.

**Nominal**

1. Page `/games/epures` : deux boutons, « Campagne » et « Épure du jour » (celle-ci pour les élèves connectés).
2. La même figure pour tous, une nouvelle chaque jour (date de Paris). Les constructions se suivent dans un ordre
   fixe : la même revient tous les 7 jours aujourd'hui, tous les 10 avec le lot 2, avec une autre figure.
3. Gagnée (juste et dans le budget) : une réussite de plus au classement, et la gidouille du jour des Épures si elle
   n'est pas déjà gagnée en campagne (une seule par jour en tout). Valeur pour le bonus de la semaine : 4, comme le
   Compte du jour.
4. Classement de l'école : nombre d'épures du jour gagnées dans le mois ; rang, prénom, nombre, sa ligne repérée.
5. Chaque construction vérifiée compte comme une réponse au modèle, comme en campagne.

**Limite**

6. Déjà gagnée aujourd'hui : elle se rejoue, la réponse compte, le classement ne bouge pas.
7. Épure d'hier vérifiée après minuit : refusée avec « Cette épure était celle d'hier », la réponse compte.
8. Sans compte, prof ou parent : pas d'épure du jour, la campagne reste ouverte. Sans consentement : message habituel.
9. Élève sans école : la réussite est gardée, ni gidouille ni classement.
10. Modèle dépublié ou pas encore publié (lot 2) : la construction suivante de l'ordre prend sa place.

**Erreur**

11. Date forgée ou construction illisible : 400, rien d'enregistré. Aucune épure disponible : la page le dit.
12. Classement illisible : la page le dit, au lieu d'une liste vide.

**Base** : une migration additive, table `epures_daily_wins` (écrite par le serveur seul, ajoutée à l'export RGPD) et
fonction `epures_school_leaderboard`.

### Écriture (2026-12-24)

- Route inchangée pour la campagne ; `{ date }` au lieu de `{ numero }` pour l'épure du jour. Tirage :
  `lireEpureDuJour` (`src/lib/server/games/epures-modeles.ts`), page à deux onglets, export RGPD (`epures_du_jour`).
- Une date plus ancienne qu'hier est dite périmée aussi (page restée ouverte), sans rien enregistrer.
- **Lot 2** : `id` ajoutés à `MODELES_DU_JOUR` (2026-12-24) ; un brouillon est sauté jusqu'à sa publication.
- Publier un modèle change l'épure du jour en cours : la page envoie l'`empreinte` de la figure, et le
  serveur refuse (404, rien de compté) si elle ne correspond plus : « Cette épure a changé ».
- Preuves : un an d'épures tirées, chacune gagnée par la solution de l'auteur ; intégration rouge sans la migration,
  verte avec ; test à l'écran `e2e/verifs/epures-achras.spec.ts` (téléphone).
- Revues (code, sécurité) sans finding bloquant. Laissé, comme pour les Comptes : un élève dont le consentement tombe
  en cours de mois reste au classement jusqu'à la fin du mois (à changer sur les deux classements ensemble, si David
  le veut).

## Lot 3 : les figures longues (2026-12-24)

### Budgets cherchés par calcul

Recherche exhaustive (script jetable, non commité), à partir des seuls points donnés, sans point pris au hasard. Les
côtés se tracent en segments entre deux sommets construits, et comptent comme gestes (comme pour le triangle
équilatéral du lot 1). Aucune construction plus courte n'existe dans ce cadre.

| Figure                                      | Donné          | Construction | Côtés | Gestes |
| ------------------------------------------- | -------------- | ------------ | ----- | ------ |
| Triangle équilatéral inscrit dans un cercle | cercle, O, A   | 2            | 3     | 5      |
| Carré inscrit dans un cercle                | cercle, O, A   | 4            | 4     | 8      |
| Hexagone régulier inscrit dans un cercle    | cercle, O, A   | 3            | 6     | 9      |
| Carré de côté [AB]                          | [AB]           | 5            | 3     | 8      |
| Hexagone régulier de côté [AB]              | [AB]           | 5            | 5     | 10     |
| Carré de diagonale [AB]                     | la droite (AB) | 4            | 4     | 8      |
| Octogone régulier inscrit                   | cercle, O, A   | plus de 5    | 8     | > 13   |

- **Côtés tracés en droites** : parfois plus court (carré inscrit en 7, hexagone inscrit en 8), par des croisements
  avec les côtés prolongés, difficiles à trouver et à justifier.
- **Carré de côté [AB] en 8** : cercles de centres A et B, de rayon AB ; droite par leurs croisements P et Q
  (médiatrice) ; cercle de centre Q et de rayon AB, qui recoupe la médiatrice en K entre P et Q ; cercle de centre K et
  de rayon AB, qui recoupe les deux premiers en D et C. AQKD est un losange, donc (AD) est parallèle à (QK),
  perpendiculaire à (AB).
- **Programme** : construire un carré au compas est nommé en CM1 et CM2 ; triangle équilatéral en 6e ; losange et
  carré définis en 5e ; polygones réguliers à la règle et au compas, et hexagone par les triangles
  équilatéraux, en 3e (prolongements).

### Phase 0 (validée par David le 2026-12-24)

**Nominal**

1. Une épure peut demander un carré, un triangle équilatéral ou un hexagone régulier, sur un côté donné ou inscrit
   dans un cercle donné avec un sommet donné.
2. Juste si chaque sommet est construit et si tous les côtés sont tracés ; les traits de construction restent sans pénalité
   de justesse. Le budget compte construction et côtés.
3. Sur un côté [AB], la figure est acceptée des deux côtés de (AB).

**Limite**

4. Juste mais trop longue : juste, avec le message habituel.
5. Figure juste mais il manque un côté : faux, « Ta figure n’est pas fermée. »
6. Un côté repassé ou tracé en deux morceaux : accepté, chaque trait compte comme un geste.

**Erreur**

7. Sommet placé à l'œil : faux, même bien placé. Autre polygone (rectangle, losange) : faux.
8. À l'écriture : solution de l'auteur fausse, hors de la fenêtre ou d'une autre longueur que `gestes:` : refusée.

**Questions à David**

- **F1** : quelles figures dans le lot 3 ? → **Les quatre conseillées (David, 2026-12-24)** : triangle
  équilatéral, carré et hexagone inscrits dans un cercle, carré de côté [AB].
- **F2** : un côté tracé en droite (qui dépasse) est-il accepté, ou faut-il des segments ? → **Des segments (David,
  2026-12-24)** ; quatre droites par les bons sommets : faux, « Tes côtés dépassent : trace-les avec l’outil Segment. »
  Les droites restent permises pour la construction.
- **F3** : niveau de chaque modèle ? → **Validé (David, 2026-12-24)** : hexagone inscrit 6e, difficulté 8, point 6-173 ;
  triangle équilatéral inscrit 5e, 6, 5-060 ; carré inscrit 5e, 8, 5-072 ; carré de côté [AB] 5e, 9, 5-072.
- **F4** : seulement dans l'épure du jour (comme le lot 2), ou aussi dans la campagne ? → **Épure du jour seulement
  (David, 2026-12-24)**, les figures longues espacées dans la liste. Piste pour plus tard : une deuxième campagne (lots 2 et 3).

### Écriture (2026-12-24)

- **Outil** : vérification `regulier 4 sur A ; B` (côté tracé) ou `regulier 6 dans O ; A` (inscrit), 3, 4 ou 6 côtés, épure
  seulement ; juge `construction/regular.ts`. Le centre doit être visible : caché, il se devinerait par deux cercles égaux.
- **Modèles** : `scripts/questions/epures-lot3` (générateur `docs/wip/questions/lot-epures-3.py`), deux variations chacun ;
  les deux carrés rangés dans « parallélogrammes ».
- **Preuves** : 54 réponses de contrôle calculées en Python, 300 tirages par variation, croisements dans la fenêtre et séparés
  d'au moins 1,2 cm ; `e2e/verifs/epures-longues.spec.ts` joue les quatre modèles au toucher (téléphone).
- **Vu à l'écran seulement** : les côtés manquaient au corrigé (la scène ne porte pas la solution) ; corrigé, test compris.
- **Revue Opus** : rien de bloquant. Corrigé : perpendiculaire « de l'école » au compas ouvert au hasard refusée à tort (D4
  étendue au polygone) ; centre caché devinable ; essai raté de l'autre côté de [AB] qui gâchait le bon carré ; figure dite
  « pas fermée » à cause d'un rayon. Gardé : le corrigé dessine le carré du côté de l'auteur, même si l'élève a pris l'autre.

### Rangement et épure du jour (2026-12-24)

- Brouillons créés par David : `3f736f73`, `847cadc6`, `d452031a`, `f656b992` ; migration `20261224174305` (tags 6-173, 5-060, 5-072).
- `MODELES_DU_JOUR` : 14 constructions, les figures longues aux rangs 4, 8, 11 et 14, trois jours au moins entre deux (test).
