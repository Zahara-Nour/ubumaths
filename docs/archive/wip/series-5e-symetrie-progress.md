# Chantier `series-5e-symetrie` — séries « Je vérifie que j'ai compris », Symétrie centrale (5e)

## Reprendre ici

_Mis à jour le 2026-12-19 : chantier clos._

- **État** : ✅ clos. 19 modèles neufs publiés (#4263, #4267), erreurs prévues de 3 publiés, 16 séries écrites en prod
  (`5-symetrie-centrale.json`, #4272), rattachées au modèle `c1265c44` (0 chapitre de classe lié : rien publié dans
  les classes) · **Prochaine action** : aucune ; chapitre suivant par `/series-chapitre 5` · **En attente de
  David** : rien · **Worktree** : aucun (tous retirés).

---

Skill `series-chapitre`, niveau `5`, chapitre 3 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Faire un demi-tour : la symétrie centrale »**, `c1265c44-be1d-4490-830d-7f29c7c9dfe7`,
  grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 4 points reliés. Arbre (`curriculum_points.node_id`) : 5-054 (définir le demi-tour), 5-055 (propriétés) →
  « Symétrie centrale » (notion, sous Géométrie) ; 5-056 (angles de l'équerre, automatisme) → « Angles » (notion,
  sous Grandeurs et mesures) ; 5-057 (alternes-internes, correspondants) → « perpendiculaires et parallèles »
  (sous-notion de Figures planes, Géométrie).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongements historiques (rosaces, Euclide I.27).
  Automatismes des angles (adjacents, opposés par le sommet, supplémentaires) et de la symétrie axiale → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

6 modèles de 5e publiés, lus variation par variation (export dans le scratchpad) ; rien de 4e ni 3e sur ces nœuds.
**Aucune Méthode** ; Cours : seulement deux choix (017b381a v0, ddf4a07c v2).

| Point | Modèles publiés (id8)                                                                             |
| ----- | ------------------------------------------------------------------------------------------------- |
| 5-054 | 017b381a (définition, choix ; reconnaître parmi 4 points), 0d4760f8 (placer, figure, au compas)   |
| 5-055 | b05fcd29 (longueur, angle conservés ; droite image parallèle)                                     |
| 5-056 | ddf4a07c (angles égaux d'une équerre, troisième angle, quelle équerre)                            |
| 5-057 | a69eb7f7 (angle égal, parallèles ou non, v2 triangle), aac77fdb (reconnaître, 6 positions tirées) |

**Erreurs prévues** (`question:specs --file`, 6/6 code 0, specs vertes) : sans erreur prévue sur une case à saisie :
a69eb7f7 v0 · b05fcd29 v0, v1 · ddf4a07c v0, v1. a69eb7f7 v2 écartée : somme des angles d'un triangle (ch. 6).

Préparation (6e) : d5e7c9f6, 4855cf55, 9e83ea34, ec5f54a1, e9b966de, a12524c2 (symétrie axiale) ; 9afeabba,
c8741112, 816e2b9a (angles).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-symetrie-composition.py`](../../wip/questions/series-5e-symetrie-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/FYNMDJ4wc6oZcJZXAC2QLK (capacité `db`).

| Partie                  | Groupes (rangement) · types                                                                                                                                                              | Séries | À écrire |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La symétrie centrale | Le symétrique d'un point (Symétrie centrale) C M A · Ce que conserve la symétrie centrale (Symétrie centrale) C M A · Centre de symétrie d'une figure (Symétrie centrale) P · Bilan (13) | 8      | 11       |
| 2. Angles et parallèles | Les angles de l'équerre (Angles) C A · Angles alternes-internes et correspondants (perpendiculaires et parallèles) C M A P · Bilan (11, rangé sous « perpendiculaires et parallèles »)   | 7      | 8        |
| Préparation             | Symétrie axiale et angles en 6e : d5e7c9f6 (carte), 4855cf55, 9e83ea34 (v0), ec5f54a1 (carte), e9b966de ×2 (v0, v2), a12524c2, 9afeabba (carte), c8741112 ×2 (v1, v2), 816e2b9a (v1)     | 1      | 0        |

15 séries typées + 1 de Préparation, **70 questions** dans le bloc (compte du script), plus 4 cartes ; **19 modèles
à écrire** (`grades: ['5']`) : 4 cartes (symétrique d'un point, ce que conserve la symétrie centrale, angles de
l'équerre, alternes-internes et correspondants), 3 vrai/faux, 6 Méthodes, 4 Applications (longueurs et milieu ;
rayon, périmètre, aire de l'image ; accoler deux angles d'équerre ; angle supplémentaire), 2 Problèmes (centre de
symétrie ; parallèles en situation).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Bilan de la partie 2 rangé sous « perpendiculaires et parallèles » (« Angles » est sous Grandeurs et mesures :
   pas de nœud commun) ? Recommandation : oui (autre choix : la série « Les angles de l'équerre » dans la partie 1,
   peu naturel).
3. Problèmes « Centre de symétrie d'une figure » (le BO ne nomme pas le centre de symétrie) : on le garde ?
   Recommandation : oui (seuls Problèmes de la partie 1).
4. Préparation « Symétrie axiale et angles en 6e », `niveauxPreparation: ["6"]` ; erreurs prévues des 3 publiés
   repris dans ce chantier ? Recommandation : oui aux deux.

### Réponse de David (2026-12-19)

« je valide », en réponse au message qui reprenait la composition et les quatre recommandations : composition
validée ; **2. oui** (bilan de la partie 2 sous « perpendiculaires et parallèles ») ; **3. oui** (Problèmes « Centre
de symétrie d'une figure » gardés) ; **4. oui** (`niveauxPreparation: ["6"]`, erreurs prévues des 3 publiés repris
dans ce chantier). Page à cocher : aucun verdict enregistré.

## Lot des modèles : phase 0 (proposée le 2026-12-19)

19 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (5-054, 5-055 →
« Symétrie centrale » ; 5-056 → « Angles » ; 5-057 → « perpendiculaires et parallèles » : chaque point est sur ce
nœud). Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part, non évaluable) et 3 vrai/faux, `intent:
course` ; **Méthodes** = choix **simple** sans calcul ou étapes à ranger, `intent: method` ; Applications à saisie
avec figure ; Problèmes en choix. Chaque variation a un coup de pouce. Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou (`$A'B' = ?$ cm`), aucune consigne commune
(chaque énoncé porte des données), `$$…$$` seulement seule ou en fin de phrase. Titres grepés en prod le 2026-12-19 :
aucun pris. Figures : bloc `figure` comme 0d4760f8, b05fcd29 et a69eb7f7 (sécante et parallèles reprises de
a69eb7f7). Erreurs prévues : trois par case à saisie, vérifiées sur tous les tirages (aucune n'égale la bonne réponse
ni une autre erreur de la case, garde `{{if}}` sinon) ; les choix n'en reçoivent pas, le piège de chaque option va
dans la correction. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Le symétrique d'un point** (« Symétrie centrale »)

1. C1 « Cours : le symétrique d'un point par rapport à un point », carte : A' est le symétrique de A par rapport à O
   quand O est le milieu de [AA'] ; c'est un demi-tour autour de O ; A, O, A' alignés et OA = OA' ; le symétrique de O
   est O ; figure. (5-054)
2. C2 « Cours : vrai ou faux sur la symétrie centrale », 4 var. : « si O est le milieu de [AA'], A' est le symétrique
   de A par rapport à O » (vrai) ; « le symétrique de O par rapport à O est O » (vrai) ; « si OA = OA', A' est le
   symétrique de A par rapport à O » (faux : il faut aussi l'alignement) ; « A, O et A' ne sont pas toujours alignés »
   (faux). (5-054)
3. M1 « Méthode : les étapes pour construire le symétrique d'un point par rapport à un point », 3 étapes à ranger
   (tracer la droite (AO) ; tracer le cercle de centre O qui passe par A ; A' est l'autre point d'intersection, de
   l'autre côté de O). (5-054)
4. M2 « Méthode : placer un symétrique par rapport à un point sur quadrillage », choix simple, 2 var. (déplacement de A
   à O tiré : « 3 carreaux à droite et 2 vers le haut ») : refaire le même déplacement à partir de O (pièges : le
   refaire à partir de A ; le faire dans l'autre sens à partir de O ; le symétrique par rapport à la droite
   horizontale qui passe par O). (5-054)
5. A1 « Longueurs et milieu dans une symétrie centrale », figure, 2 var. : OA = a cm (a de 2 à 9), `$AA' = ?$ cm`
   → 2a ; erreurs prévues : a (« OA' = OA, mais AA' = OA + OA' »), a/2 (« partagé au lieu de doubler »). V1 : AA' = b
   cm (b pair de 4 à 18), `$OA' = ?$ cm` → b/2 ; erreurs : b (« OA' n'est que la moitié de AA' »), 2b (« doublé au
   lieu de partagé »). Deux erreurs par case : une troisième ne serait pas une vraie erreur d'élève. (5-054)

**B. Ce que conserve la symétrie centrale** (« Symétrie centrale »)

6. C3 « Cours : ce que conserve la symétrie centrale », carte : longueurs, angles, alignement, aires ; le symétrique
   d'une droite est une droite parallèle ; d'un segment, un segment parallèle de même longueur ; d'un cercle, un
   cercle de même rayon centré au symétrique du centre ; figure. (5-055)
7. C4 « Cours : vrai ou faux sur ce que conserve la symétrie centrale », 4 var. : « un segment et son symétrique par
   rapport à O ont la même longueur » (vrai) ; « le symétrique d'une droite par rapport à O lui est perpendiculaire »
   (faux) ; « le symétrique d'un cercle de rayon r cm est un cercle de rayon 2r cm » (faux, r tiré) ; « la symétrie
   centrale conserve les angles » (vrai). (5-055)
8. M3 « Méthode : une longueur ou un angle par symétrie centrale », choix simple, 2 var. (longueur ; angle) : A'B' = AB
   (l'angle égal), la symétrie centrale conserve les longueurs (les angles) (pièges : la mesurer sur la figure ;
   calculer 2 × AB (180° − l'angle) ; on ne peut pas sans la figure). (5-055)
9. M4 « Méthode : construire le symétrique d'une figure par rapport à un point », choix simple, 2 var. (triangle ;
   segment) : construire les symétriques des sommets (extrémités), puis les relier (pièges : le symétrique d'un seul
   sommet puis reporter la figure ; les symétriques des milieux des côtés ; reconstruire tous les points). (5-055)
10. A2 « Rayon, périmètre et aire de l'image par une symétrie centrale », figure, 3 var. : rayon du cercle image
    (rayon r de 2 à 9, centre C à d cm de O, d ≠ r) → r ; erreurs : 2r (le diamètre), r/2, d (la distance OC) ;
    périmètre du triangle image (côtés p, q, s tirés distincts) → p + q + s ; erreurs : p + q (un côté oublié),
    2(p + q + s) (doublé), p × q ; aire du rectangle image (côtés l ≠ L) → lL ; erreurs : 2(l + L) (le périmètre),
    2lL (doublée), l + L. (5-055)

**C. Centre de symétrie d'une figure** (« Symétrie centrale »)

11. P1 « Problème : une figure qui a un centre de symétrie », choix, 3 var. : quelle lettre ne change pas par un
    demi-tour (N, S, Z, H justes ; A, E, T, V pièges ; choix simple, une seule juste par tirage) ; une figure dessinée
    (carte à jouer, panneau, logo) : a-t-elle un centre de symétrie ? ; une figure usuelle (rectangle, losange,
    triangle équilatéral, cercle, trapèze) : axe(s), centre, les deux, aucun. (5-054)

**D. Les angles de l'équerre** (« Angles »)

12. C5 « Cours : les angles de l'équerre », carte : un angle droit ; les deux autres 30° et 60°, ou 45° et 45° ;
    en accolant deux angles d'équerre : 75°, 105°, 120°, 135°… ; figure des deux équerres. (5-056)
13. A3 « Accoler deux angles d'équerre », saisie, 3 var. : 45° + 30° (accolés) ; 60° + 45° ; 45° − 30° (l'un dans
    l'autre : 15°), angles tirés parmi 30, 45, 60, 90 (somme ≤ 150) ; `$\widehat{xOy} = ?^\circ$` ; erreurs :
    différence au lieu de somme (ou l'inverse), 180° − la réponse, 90° − la réponse (gardée quand elle tombe sur
    une autre erreur ou sur 0). (5-056)

**E. Angles alternes-internes et correspondants** (« perpendiculaires et parallèles »)

14. C6 « Cours : angles alternes-internes et correspondants », carte : deux droites et une sécante ;
    alternes-internes : de part et d'autre de la sécante, entre les deux droites ; correspondants : du même côté, l'un
    entre les droites, l'autre dehors ; si les droites sont parallèles, ils sont égaux ; si deux d'entre eux sont
    égaux, les droites sont parallèles ; figure. (5-057)
15. C7 « Cours : vrai ou faux sur les angles alternes-internes et correspondants », 4 var. : « deux angles
    alternes-internes sont du même côté de la sécante » (faux) ; « si (d) // (d'), deux angles correspondants ont la
    même mesure » (vrai) ; « si deux angles alternes-internes ont la même mesure, les droites sont parallèles »
    (vrai) ; « deux angles alternes-internes ont toujours la même mesure » (faux). (5-057)
16. M5 « Méthode : savoir si deux droites sont parallèles », choix simple, 2 var. (figure avec sécante ; texte) :
    comparer deux angles alternes-internes (ou correspondants) formés avec la sécante (pièges : regarder si elles ont
    l'air parallèles ; additionner deux angles ; mesurer un seul angle). (5-057)
17. M6 « Méthode : quelle propriété des angles et des parallèles utiliser », choix simple, 2 var. : on sait (d) // (d')
    et on cherche un angle → « si deux droites sont parallèles, alors… » ; on connaît deux angles égaux et on veut
    prouver le parallélisme → « si deux angles alternes-internes sont égaux, alors… » (pièges : l'autre propriété ;
    une propriété de la symétrie centrale). (5-057)
18. A4 « Un angle supplémentaire d'un angle alterne-interne ou correspondant », figure de a69eb7f7, 2 var.
    (alterne-interne ; correspondant), (d) // (d'), un angle de a° (40 à 80, ou 100 à 140) ; l'angle rouge est
    adjacent supplémentaire à l'angle égal → 180 − a ; erreurs : a (« l'angle égal n'est pas l'angle rouge »), 90 − a
    (complémentaire au lieu de supplémentaire ; remplacée par 360 − a quand a > 90), 360 − a. (5-057)
19. P2 « Problème : des droites parallèles en situation », choix, 3 var. : deux rails et une traverse oblique (angles
    mesurés : parallèles ou non ?) ; étagère et montant incliné (l'angle de l'autre étagère, choix parmi a, 180 − a,
    90 − a) ; deux rues coupées par une avenue (angles tirés, égaux ou non). (5-057)

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

- a69eb7f7 v0 (angle rouge = a, égal) : 180 − a (supplémentaires au lieu d'égaux), 90 − a (garde : a > 90 → 360 − a),
  a + 90.
- b05fcd29 v0 (A'B' = AB = a, AC = c donné) : c (AC au lieu de AB), 2a (double), a + c.
- b05fcd29 v1 (angle image = g) : 180 − g (« le demi-tour fait 180° » ; garde : g = 90 → g + 90), g + 180, 2g.
- ddf4a07c v0 (45) : 90 (l'angle droit), 60, 30 (l'autre équerre).
- ddf4a07c v1 (90 − a, a = 30 ou 60) : a (même angle), 180 − a (oubli de l'angle droit), 90.

### Réponse de David (2026-12-19)

« je valide » : phase 0 validée telle quelle.

## Lot écrit (2026-12-19)

- **19 modèles neufs** : `scripts/questions/5e-series-symetrie/`, générés par
  [`questions/series-5e-symetrie.py`](../../wip/questions/series-5e-symetrie.py). `question:specs --file` : 19/19 code 0, toutes
  les specs vertes, aucun avertissement. Erreurs prévues des cases à saisie (A1 à A4) vérifiées par le générateur
  sur **472 tirages** (aucune n'égale la bonne réponse ; deux erreurs de même valeur ont le même message).
  Simulation de `create-questions` contre la prod : 19 à créer, 0 déjà en base.
- **Écarts à la phase 0**, tous dans les erreurs prévues, faute de quoi deux erreurs tombaient sur la même valeur :
  - A3 v1 (angle droit accolé) : 90 − y, 90 et y (gardée : y = 45 → 90) ; « angle plat » (180 − 90 − y) valait la
    différence.
  - A3 v2 (un angle dans l'autre) : « 180 − (x − y) » remplacée par « le grand angle seul » (elle valait x + y dès
    x = 90).
  - A1 : deux erreurs par case, comme annoncé.
- **Erreurs prévues des publiés** (lot `symetrie-erreurs-5` de `scripts/update-published-questions.ts`, dossier
  `scripts/questions/5e-series-symetrie-erreurs/`, instantané `5e-series-symetrie-publies/` du 2026-12-19) :
  15 erreurs, 304 tirages vérifiés, `question:specs` vert sur les 3 ; simulation : specs d'erreur rouges sur le
  contenu de prod, vertes sur les fichiers. Écart : a69eb7f7 v0 a 180 − a, 360 − a et 90 − a (gardée : a < 90 et
  a ≠ 45) au lieu de « a + 90 », qui n'était pas une vraie erreur d'élève. Gardes : b05fcd29 v0 2a (w = a), v1
  180 − g (g = 90) et 2g (g = 60).
- **Essai local** : 19 brouillons créés en base locale (ids retirés des fichiers ensuite) ; figures vues dans Chrome
  sur la page à cocher du lot (milieu codé, triangle et image, équerres, angles 1-2-3 de la carte, A4 v0 et v1 :
  102° → 78°, 65° → 115°).

## En prod (2026-12-19)

- `update-published-questions --lot symetrie-erreurs-5 --publier` (David) : a69eb7f7, b05fcd29, ddf4a07c modifiés,
  relus conformes ; en base, cases avec erreurs prévues : 4, 2, 2.
- `create-questions --publier` (David, worktree de rangement) : 19 brouillons (ids dans les fichiers, #4267).
- Migration `20261218234826_questions_5_series_symetrie_rangement_tags.sql` (#4267) : test d'intégration vert,
  `security-auditor` sans finding ; `db push --dry-run` : elle seule ; `db:migrate` par David depuis un worktree
  détaché (le dépôt principal avait une modification d'une autre session). Vérifié en prod : 11 sous « Symétrie
  centrale » (5-054, 5-055), 2 sous « Angles » (5-056), 6 sous « perpendiculaires et parallèles » (5-057), tous
  `draft`. Ce sont les seuls brouillons de 5e.

- Publication (David, `publier-lot --publier`) : 19/19, statut relu en base. « Je valide » de David sans verdict dans
  `/dev/modeles` : lot entier validé.
- Fichier des séries (`series-5e-symetrie-fichier.py`) : simulation 16 prêtes, 0 refus ; essai local (modèle « Symétrie
  centrale 5e (essai) » `5e5e0000-…-0021`, chapitre `…-0022` de 6B West Bay, Préparation `…-0023` ; 19 brouillons
  locaux publiés en SQL ; 6 modèles de 6e de la Préparation absents en local, ôtés de la copie) : 16 enregistrées,
  rattachées, publiées ; relance : 0 écrit ; capture prof : 0 erreur de console.
- `creer-series-chapitre --publier` (David) : 16 enregistrées, 16 rattachées, 0 publication (0 chapitre lié). Vérifié en
  prod : 16 `chapter_series` du modèle, 16 séries distinctes, toutes les typées avec notion et partie, une Préparation.
  #4272 mergée. Chantier clos, journal archivé.
