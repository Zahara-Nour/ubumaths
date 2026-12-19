# Chantier `series-5e-triangles` — séries « Je vérifie que j'ai compris », Triangles (5e)

## Reprendre ici

_Mis à jour le 2026-12-19 : chantier clos._

- **État** : clos. 28 séries (27 du bloc + 1 de Préparation) écrites en prod, `scripts/series/chapitres/5-triangles.json`
  (PR #4316) ; 33 modèles neufs publiés ; 6 publiés complétés (erreurs prévues) · **Prochaine action** : aucune ·
  **En attente de David** : rien · **Pièges** : le modèle de chapitre n'a aucun chapitre de classe lié (0
  publication) : les séries arriveront dans les classes au premier lien · **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 6 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Prouver avec les angles : les triangles »**, `d54c9a30-cf75-4da0-9823-438ebad11eb3`, grades
  `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 14 points reliés. Arbre (`curriculum_points.node_id`) : 5-058, 5-130, 5-059, 5-060, 5-062, 5-131, 5-063, 5-064,
  5-132, 5-065, 5-066 → « triangles » (`892e4d01`, sous-notion de Figures planes, Géométrie) ; 5-061 → « triangle
  quelconque » (`c686ea35`, sous Aires, Grandeurs et mesures) ; 5-105 → « Variables et instructions » (`506c3771`) ;
  5-106 → « boucle bornée » (`62ad4a4b`), tous deux sous Algorithmique. Aucun nœud commun entre « triangles » et
  « triangle quelconque » (deux branches).
- BO : **deux démonstrations** (5-130 somme des angles, 5-065 médiane et aires) ; automatismes : reconnaître un
  triangle codé, troisième angle, médiatrice et cercle circonscrit ; prolongements historiques et culturels
  seulement (droite d'Euler, ogives, rosaces), pas d'approfondissement.

## Inventaire (prod, publiés, 2026-12-19)

Export dans le scratchpad, lus variation par variation ; `question:specs --file` : 15/15 modèles de 5e code 0, specs
vertes.

| Point        | 5e (publiés)                                                                    |
| ------------ | ------------------------------------------------------------------------------- |
| 5-058        | 6bf0a792 (troisième angle, 5 var., `intent: proof` à tort)                      |
| 5-130, 5-065 | — (démonstrations)                                                              |
| 5-059        | — (6e : f06e45e8, b9060b9c, 6e7cab1e, 74faa0b3, f4f9235d, ec60179c…)            |
| 5-060        | 0b7c4059 (cercle circonscrit d'un triangle rectangle ou isocèle)                |
| 5-061        | 72ac333e, f3ae46e9 (aire), 4a1e0767 (base), 91c0f9a0 (hauteur), d006d936 (côté) |
| 5-062, 5-131 | 80bfd3d6 (reconnaître), 9dc37ad2 (tracer)                                       |
| 5-063        | 2b80162e                                                                        |
| 5-064, 5-132 | 500804ed, 28cbee57                                                              |
| 5-066        | d8991c01                                                                        |
| 5-105, 5-106 | 7cb0e200, 51636342 (tortue : carrés, rectangles, escaliers ; aucun triangle)    |

**Aucun Cours ni Méthode de 5e.** La 6e a un chapitre Triangles complet (4 cartes, 4 vrai/faux, 11 Méthodes,
4 Problèmes : somme des angles, triangles particuliers, construction, médiatrices). 2de et 4e : niveaux suivants.

**Erreurs prévues manquantes** (cases à saisie) : 6bf0a792 v0–v4 · 0b7c4059 v1 · d8991c01 v0 · 4a1e0767, 91c0f9a0,
d006d936 v0–v6.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-triangles-composition.py`](../../wip/questions/series-5e-triangles-composition.py) (totaux par
script). Page à cocher : https://claude.ai/artifact/SVNg6SWtQcHvkFSaZP3APG (capacité `db`).

| Partie                                      | Groupes · types                                                                                                                                                                                 | Séries | À écrire |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les angles d'un triangle                 | Somme des angles C M A P · Démontrer la somme des angles D · Construire un triangle C M A · Tracer un triangle avec un programme Alg · Bilan (10) ; tous « triangles »                          | 10     | 13       |
| 2. Hauteurs, médianes et cercle circonscrit | Hauteurs C M A · Médianes C M A · Triangles particuliers C M A P · Bilan (12) ; tous « triangles »                                                                                              | 11     | 13       |
| 3. L'aire d'un triangle                     | Aire d'un triangle C M A P (« triangle quelconque ») · Une médiane partage l'aire en deux D (« triangles ») · Bilan (8, « triangle quelconque »)                                                | 6      | 7        |
| Préparation                                 | Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e : 050cfad9 v0, 7b64a012, 3ec74bbc v1, 66b4d4ed, 2f8cec2b, 15f9d78b v1, 9e90342c v3, 5969f1a7, ec11ca90 v0, 1cc0d48a, 6aef6255 ×2 | 1      | 0        |

27 séries typées + 1 de Préparation, **134 questions + 7 cartes** dans le bloc (compte du script) ; Préparation 8
questions + 4 cartes. **33 modèles à écrire** (`grades: ['5']`) : 5 cartes, 5 vrai/faux, 7 Méthodes, 5
Démonstrations, 3 Algorithmes (tortue), 2 Applications, 6 Problèmes. Empruntés à la 6e dans le bloc : 2 cartes et
1 vrai/faux (somme des angles), 3 Méthodes (troisième angle, isocèle, rectangle), 7a3e2bc9 v3, v4, 9c4db29c ;
construction : b9060b9c, 6e7cab1e v2, 74faa0b3, f4f9235d, ec60179c, f06e45e8 (v1, v2, v4, v5, v7).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Somme des angles et construction : déjà tout un chapitre en 6e. Emprunter ses modèles (une question par idée) et
   n'écrire que ce que la 5e ajoute (démonstration, angles et parallèles, données partielles) ? Recommandation : oui.
3. Algorithmes : 3 modèles tortue neufs sur le triangle (5-105, 5-106) plutôt que les tortues de 5e existantes
   (carrés, escaliers) ? Recommandation : oui.
4. Préparation « Médiatrice, milieu, perpendiculaire et aire du rectangle en 6e », `niveauxPreparation: ["6", "CM2",
"CM1"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation : oui.
5. Erreurs prévues des 6 publiés repris (6bf0a792, 0b7c4059, d8991c01, 4a1e0767, 91c0f9a0, d006d936), et retrait de
   l'`intent: proof` de 6bf0a792 (c'est une application), dans ce chantier ? Recommandation : oui.

### Réponse de David (2026-12-19)

« oui », en réponse au message qui reprenait la composition et les cinq recommandations : composition validée ;
**2. oui** (emprunts de 6e, une question par idée) ; **3. oui** (3 tortues neuves sur le triangle) ; **4. oui**
(`niveauxPreparation: ["6", "CM2", "CM1"]`, `niveauxAcceptes: ["6"]`) ; **5. oui** (erreurs prévues des 6 publiés,
`intent: proof` retiré de 6bf0a792). Page à cocher : aucun verdict enregistré.

## Lot des modèles : phase 0 (proposée le 2026-12-19)

33 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié en
prod : 5-058, 5-130, 5-059, 5-060, 5-062, 5-131, 5-063, 5-064, 5-065, 5-066 sur « triangles » ; 5-061 sur « triangle
quelconque » ; 5-105 sur « Variables et instructions » ; 5-106 sur « boucle bornée »). Formes : **Cours** = 5 cartes
(`courseCard`, chacune un modèle à part) et 5 vrai/faux, `intent: course` ; **Méthodes** = choix **simple** sans
calcul ou étapes à ranger, `intent: method` ; **Démonstrations** = étapes à ranger (`signe: aucun`), choix, vrai/faux,
`intent: proof` ; **Algorithmes** = tortue (`intent: algorithm`) ; Applications et Problèmes à saisie, avec figure
quand elle aide. Chaque variation a un coup de pouce. Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou (`$\widehat{C} = ?^\circ$`, `$BM = ?$ cm`),
`$$…$$` seulement seule ou en fin de phrase. Titres grepés en prod le 2026-12-19 : aucun pris. Erreurs prévues : trois
par case à saisie (deux quand une troisième ne serait pas une vraie erreur d'élève, dit ci-dessous), vérifiées sur
tous les tirages (aucune n'égale la bonne réponse ni une autre erreur de la case, garde `{{if}}` sinon) ; les choix
n'en reçoivent pas, le piège de chaque option va dans la correction. Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Somme des angles d'un triangle** (« triangles »)

1. C1 « Cours : vrai ou faux sur les angles d'un triangle », 4 var. : deux angles droits (faux) ; angles aigus d'un
   triangle rectangle de somme 90° (vrai) ; isocèle avec deux angles de 100° (faux) ; deux angles égaux deux à deux →
   troisièmes angles égaux (vrai). (5-058)
2. M1 « Méthode : somme des angles ou angles alternes-internes ? », choix simple, figure, 2 var. : angle d'un triangle
   dont on connaît les deux autres → somme des angles ; angle entre une parallèle à (BC) et (AB) → alternes-internes
   (pièges : opposés par le sommet, supplémentaires, mesurer). (5-058)
3. P1 « Problème : un triangle et une parallèle », figure, saisie, 2 var. : (d) // (BC) par A, angle entre (d) et (AB)
   = x, $\widehat{BAC}$ = y → $\widehat{ACB}$ = 180 − x − y ; v1 symétrique côté C. Erreurs : x + y, 180 − x, 180 − y.
   (5-058)
4. P2 « Problème : les angles d'un triangle en situation », saisie, 2 var. : échelle contre un mur vertical, angle au
   sol a → angle en haut 90 − a (erreurs : 180 − a, a ; deux seulement) ; pignon isocèle, angle à la base p →
   angle au sommet 180 − 2p (erreurs : 180 − p, 90 − p, 2p). (5-058)

**B. Démontrer la somme des angles** (« triangles »)

5. D1 « Démonstration : la somme des angles d'un triangle », 4 étapes à ranger (tracer (d) parallèle à (BC) par A ;
   alternes-internes avec (AB) égaux ; de même avec (AC) ; les trois angles en A forment un angle plat : 180°). (5-130)
6. D2 « Démonstration de la somme des angles : justifier une étape », choix simple, 3 var. (quelle droite tracer ;
   pourquoi ces deux angles sont égaux ; pourquoi la somme vaut 180°). (5-130)
7. D3 « Démonstration : mesurer n'est pas démontrer », vrai/faux, 2 var. (dix triangles mesurés → démontré : faux ; la
   démonstration utilise les alternes-internes : vrai). (5-130)

**C. Construire un triangle** (« triangles »)

8. C2 « Cours : vrai ou faux sur les données pour construire un triangle », 4 var. : deux côtés et l'angle compris
   (vrai) ; trois angles fixent un seul triangle (faux) ; 3, 4, 8 cm (faux, longueurs tirées) ; un côté et deux angles
   de 100° et 90° (faux). (5-059)

**D. Tracer un triangle avec un programme** (Algorithmes)

9. G1 « Tracer un triangle équilatéral avec une boucle (tortue) », 2 var. : figure montrée, côté c tiré,
   `répéter 3 [ avancer c ; tourner à gauche 120 ]`, `blocs: 3`, `comparer: forme` ; même triangle sans figure
   (« triangle équilatéral de côté c »). (5-106)
10. G2 « Modifier le programme d'un triangle (tortue) », 2 var. : `départ:` triangle de côté 3 → côté c ; `départ:`
    qui tourne de 60° (le tracé ne se ferme pas) → le corriger. (5-105)
11. G3 « Tortue : de combien tourner pour un triangle équilatéral ? », choix simple : 120° (pièges : 60°, l'angle du
    triangle ; 180° ; 90°). (5-106)

**E. Hauteurs d'un triangle** (« triangles »)

12. C3 « Cours : la hauteur d'un triangle », carte : définition, pied, triangle obtus (pied hors du côté), trois
    hauteurs concourantes ; figures. (5-062)
13. C4 « Cours : vrai ou faux sur les hauteurs d'un triangle », 4 var. (passe par le milieu : faux ; perpendiculaire
    à (BC) : vrai ; concourantes : vrai ; toujours à l'intérieur : faux). (5-062)
14. M2 « Méthode : les étapes pour tracer une hauteur d'un triangle », 3 étapes à ranger (équerre le long de (BC),
    glisser jusqu'à A, tracer en prolongeant (BC) au besoin). (5-131)
15. M3 « Méthode : la troisième hauteur d'un triangle », choix simple, 2 var. (aigu ; obtus) : par le troisième sommet
    et le point d'intersection (pièges : milieu du côté opposé ; médiatrice ; impossible sans équerre). (5-063)

**F. Médianes d'un triangle** (« triangles »)

16. C5 « Cours : la médiane d'un triangle », carte : sommet → milieu du côté opposé ; à ne pas confondre avec hauteur
    et médiatrice ; figure des trois. (5-064)
17. C6 « Cours : vrai ou faux sur les médianes d'un triangle », 4 var. (passe par le milieu de [BC] : vrai ;
    perpendiculaire à (BC) : faux ; la médiatrice de [BC] passe toujours par A : faux ; trois médianes : vrai). (5-064)
18. M4 « Méthode : hauteur, médiane ou médiatrice ? », choix simple, 3 var. (sommet + milieu ; sommet +
    perpendiculaire ; perpendiculaire au milieu) ; pièges : les deux autres et la bissectrice. (5-064)
19. A1 « Médiane et milieu : des longueurs », figure, saisie, 2 var. : BC = b (pair, 6 à 18) → BM = b/2 (erreurs : b,
    2b, b − 1) ; BM = m (3 à 9) → BC = 2m (erreurs : m, m/2, 3m). (5-064)

**G. Triangles particuliers** (« triangles »)

20. C7 « Cours : les droites remarquables des triangles particuliers », carte : isocèle en A (hauteur = médiane =
    médiatrice de [BC]), équilatéral (pour les trois), rectangle (deux hauteurs = côtés de l'angle droit, centre du
    cercle circonscrit = milieu de l'hypoténuse) ; figures. (5-066)
21. C8 « Cours : vrai ou faux sur les droites remarquables des triangles particuliers », 4 var. (isocèle : la hauteur
    issue de A passe par le milieu de [BC], vrai ; rectangle en A : la hauteur issue de B est [BA], vrai ; centre du
    cercle circonscrit d'un triangle rectangle = sommet de l'angle droit, faux ; quelconque : hauteur = médiane,
    faux). (5-066)
22. M5 « Méthode : où est le centre du cercle circonscrit ? », choix simple, 2 var. (rectangle → milieu de
    l'hypoténuse ; isocèle en A → sur la hauteur issue de A). (5-060)
23. P3 « Problème : à égale distance de trois arbres », saisie, 2 var. : arbres en triangle rectangle de côtés 3k, 4k,
    5k m (triplets tirés) → distance 5k/2 (erreurs : 5k, la moyenne des trois côtés, 4k/2). (5-060)
24. P4 « Problème : le poinçon d'un toit », figure, saisie, 2 var. : pignon isocèle de base b (pair) → distance du pied
    du poinçon à chaque mur b/2 (erreurs : b, 2b, b − 1) ; distance d donnée → base 2d (erreurs : d, d/2, 4d). (5-066)

**H. Aire d'un triangle** (« triangle quelconque »)

25. C9 « Cours : l'aire d'un triangle », carte : base × hauteur associée ÷ 2 ; triangle rectangle ; moitié d'un
    rectangle ; figures (aigu, obtus). (5-061)
26. C10 « Cours : vrai ou faux sur l'aire d'un triangle », 4 var. (base × hauteur : faux ; n'importe quel côté avec sa
    hauteur : vrai ; côté de l'angle droit = hauteur : vrai ; même base et même hauteur → même aire : vrai). (5-061)
27. M6 « Méthode : quelle hauteur avec cette base ? », choix simple, figure à trois longueurs, 2 var. (aigu ; obtus,
    hauteur hors du triangle). (5-061)
28. M7 « Méthode : retrouver une base d'après l'aire d'un triangle », choix simple : 2 × aire ÷ hauteur (pièges :
    aire ÷ hauteur ; aire × 2 × hauteur ; aire ÷ 2 ÷ hauteur). (5-061)
29. A2 « L'aire d'un triangle sur une figure », figure avec base b, hauteur h et un autre côté s, saisie, 2 var. (aigu ;
    obtus) → bh/2 (erreurs : bh, bs/2, (b + h)/2). (5-061)
30. P5 « Problème : la façade d'une maison », figure, saisie, 2 var. : rectangle L × l surmonté d'un pignon de hauteur
    t → Ll + Lt/2 (erreurs : Ll + Lt, Ll seul, Lt/2 seul). (5-061)
31. P6 « Problème : semer un terrain triangulaire », saisie : base b, hauteur h (m), g grammes par m² → bhg/2
    (erreurs : bhg, bh/2 (l'aire seule), (b + h)g/2). (5-061)

**I. Une médiane partage l'aire en deux** (« triangles »)

32. D4 « Démonstration : une médiane partage l'aire d'un triangle en deux », 3 étapes à ranger (BM = MC car M milieu ;
    même hauteur issue de A ; même base et même hauteur, donc même aire). (5-065)
33. D5 « Démonstration de la médiane et des aires : justifier une étape », choix simple, 2 var. (pourquoi BM = MC ;
    pourquoi la même hauteur) ; pièges : « on mesure », « la médiane est perpendiculaire ». (5-065)

**Erreurs prévues des publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` par
David) :

- 6bf0a792 : v0 (c = 180 − a − b) : a + b, 180 − a, 180 − b ; v1 (isocèle, angle au sommet s → base) : 180 − s,
  s, 180 − 2s (gardée quand ≤ 0) ; v2 (base b → sommet) : 180 − b, b, (180 − b)/2 ; v3 (rectangle, c = 90 − b) :
  180 − b, b, 90 + b ; v4 (équilatéral, 60) : 180, 90, 120. Et `intent: proof` retiré (c'est une application).
- 0b7c4059 v1 (rayon h, BC = 2h) : 2h (le diamètre), 4h, h/2.
- d8991c01 v0 (BH = h, BC = 2h) : 2h, 4h, h/2.
- 4a1e0767, 91c0f9a0, d006d936 (7 variations chacun, une par unité ; réponse b, aire ab/2, donnée a) : b/2 (oubli du
  × 2), b/4 (÷ 2 au lieu de × 2), ab (2 × aire sans ÷ par la donnée, gardée quand a = 1), avec l'unité de la
  variation.

### Réponse de David (2026-12-19)

« oui » : phase 0 validée telle quelle.

## Lot écrit (2026-12-19)

- Générateur `questions/series-5e-triangles.py` (sur la branche du lot) :
  33 modèles, 33/33 `question:specs` en code 0, sans avertissement ; 3 739 tirages vérifiés. Coïncidence corrigée :
  P5 v1, « hauteur totale » = « sans ÷ 2 » quand l = t, écarté (`l!=t`).
- Figures regardées sur la page à cocher (Chromium) : mesures posées sur les arcs (`fig_para`) écartées ; codage
  du milieu caché par H dans la carte médiane, hauteur déplacée ; façade v1, cote verticale de la hauteur totale.
  Tortue G1 vue dans l'aperçu admin, 0 erreur de console.
- Erreurs des publiés : `questions/series-5e-triangles-erreurs.py`,
  84 erreurs, 9 365 tirages ; une garde de plus que la phase 0 : 6bf0a792 v1, « s recopié » = « 180 − s » pour
  s = 90, gardée (`s!=90`). Contrôle par script : seuls `expectedErrors`, specs ajoutées et `intent` changent.
  Simulation contre la prod : specs rouges sur le contenu actuel, vertes sur les fichiers.
- Simulation `create-questions` contre la prod : 33 à créer. Essai local : 33 brouillons. PR #4308.

## Relecture et fichier des séries (2026-12-19)

- Rangement en prod vérifié : 33 brouillons rangés et tagués (23 triangles, 7 triangle quelconque, 2 boucle bornée,
  1 Variables et instructions). Lot `triangles-erreurs-5` écrit par David (6/6 relus conformes).
- Relecture : « je valide » (David). `publier-lot` simulé : 33 passent le contrôle.
- Fichier des séries (`series-5e-triangles-fichier.py`) : 28 séries, 153 items (134 questions + 7 cartes dans le
  bloc, Préparation 8 + 4 cartes). Essai local (modèle « Triangles 5e (essai) » `5e5e0000-…-0051`, chapitre `…-0052`
  de 6B West Bay, Préparation `…-0053` ; 33 brouillons locaux publiés en SQL) : 28 enregistrées, rattachées,
  publiées ; relance : 0 écrit ; capture prof : 0 erreur de console, parties, groupes et bilans en place.

## Fin (2026-12-19)

- Publication des 33 par David (33/33 relus publiés). Simulation contre la prod : 28 prêtes ; `--publier` par
  David : 28 enregistrées, 28 rattachées, 0 publication (aucun chapitre de classe lié). Vérifié en prod : 27 séries
  typées avec notion et partie, 1 de Préparation. PR #4316 mergée.
- Préparations des niveaux suivants : aucune ligne de 4e ou de 3e n'attendait ce chapitre.
