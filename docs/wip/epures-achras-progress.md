# Les Épures d'Achras — journal

## Reprendre ici

_Mis à jour le 2026-12-22, PR #4459 (étape 1)._

- **État** : étape 1 (le bloc : `gestes:`, `tracer:`) livrée par la PR #4459, D1 à D4 tranchées.
  L'étape 3 (épures hors des jeux de classe) est dans la même PR.
- **Prochaine action** : étape 2, les modèles du lot 1 (médiatrice, milieu, bissectrice,
  perpendiculaire, parallèle, triangle équilatéral) : proposer à David les niveaux et les variations.
- **En attente de David** : mise en prod du bloc (`pnpm deploy:prod`) avant de publier un modèle.
- **Pièges** : ne pas nommer un trait `e` (nombre d'Euler) ; la clé `solution:` existe déjà (`solution: oui`, corrigé des automatismes) : autre
  nom pour les gestes de l'auteur ; points cachés comptés comme points de départ par le juge ; instruction imbriquée
  (`perpendiculaire(A, droite(O, A))`) : la droite attendue lue est l'intérieure (§ Les deux
  vérifications) — à corriger avant le lot 2 ; la case `figure` reste dans les jeux de classe
  (seule l'épure en sort).
- **Worktree** : retiré au merge de #4459 ; en ouvrir un neuf pour l'étape 2.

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
