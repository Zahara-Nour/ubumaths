# Chantier `series-5e-parallelogrammes` — séries « Je vérifie que j'ai compris », Parallélogrammes (5e)

## Reprendre ici

_Mis à jour le 2026-12-20, phase 0 du lot proposée._

- **État** : chantier fini le 2026-12-20. 28 séries en prod (27 typées + Préparation), rattachées au modèle
  `deb56f6d` ; fichier `scripts/series/chapitres/5-parallelogrammes.json` (#4359). Journal archivé.
- **Prochaine action** : aucune ; chapitre suivant de 5e : `/series-chapitre 5`.
- **En attente de David** : rien.
- **Pièges** : le ch. 8 (Proportionnalité) est en cours dans une autre session ; ce chapitre-ci a été pris en
  parallèle. Variations au disque (dc220b3b v1, e206964d v1) hors chapitre (ch. 15).
- **Worktree** : aucun.

---

Skill `series-chapitre`, niveau `5`, chapitre 9 du [journal d'année](../../wip/cinquieme-progress.md).

## Chapitre (prod, lecture seule, 2026-12-20)

- Modèle de chapitre **« Reconnaître un quadrilatère : les parallélogrammes »**, `deb56f6d-79a3-435c-b0ce-ba3adf1fa4af`,
  grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe liés : **0**. Aucune série rattachée.
- 10 points reliés. Arbre (`curriculum_points.node_id`) : 5-067, 5-068, 5-069, 5-070, 5-133, 5-071, 5-072 →
  « parallélogrammes » (`8e601d16`, sous Figures planes, Géométrie) ; 5-073 → « parallélogramme » (`2e16dd97`, sous
  Aires, Grandeurs et mesures) ; 5-115 → « Aires » (`8f71054a`) ; 5-074 → « unités et conversions » (`918e4a82`, sous
  Aires). Nœud commun des aires : « Aires » ; aucun entre les deux branches.
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : reconnaître en justifiant un
  quadrilatère, un parallélogramme, un rectangle, un losange, un carré… dans des figures complexes ; exploiter le
  codage d'une figure pour identifier des parallélogrammes particuliers.

## Inventaire (prod, publiés, 2026-12-20)

Export dans le scratchpad, lu variation par variation ; `question:specs --file` sur les 13 de 5e : code 0, specs vertes.

| Point        | 5e (publiés)                                                                       |
| ------------ | ---------------------------------------------------------------------------------- |
| 5-067        | 9920615f (définition, choix)                                                       |
| 5-068, 5-133 | fc22e0ae (4e sommet), fbe65ad1 (par les diagonales)                                |
| 5-069        | 95bea43b (côtés opposés, diagonales)                                               |
| 5-070        | b23f88b2 (est-ce un parallélogramme ?)                                             |
| 5-071, 5-072 | a920904a (définitions), bd4bc904 (propriétés, codages)                             |
| 5-073        | 810fd3be, 5fb2d24b, 1de71a20 (aire, base, hauteur : 7 var. par unité, sans figure) |
| 5-115        | dc220b3b (ajouter), e206964d (retrancher) ; v1 de chacun au disque                 |
| 5-074        | f628c809 (carreaux, hectares, affiche)                                             |

**Aucun Cours ni Méthode de 5e.** La 6e a Cours et Méthodes des conversions d'aires (c2949f9a, 2db887a1, f8606374,
8f25c7e9) et de l'aire du rectangle ; le CE–CM décrit carré, rectangle, losange.

**Erreurs prévues manquantes** (cases à saisie retenues) : 95bea43b v0 · bd4bc904 v2 · 810fd3be v1, v3 · 5fb2d24b v1 ·
1de71a20 v1 · f628c809 v0–v2.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-20)

Données : [`questions/series-5e-parallelogrammes-composition.py`](../../wip/questions/series-5e-parallelogrammes-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/G2TAXxeUJYUXrwxAHjAMCq (capacité `db`).

| Partie                         | Groupes (rangement) · types                                                                                                                                                                               | Séries | À écrire |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Le parallélogramme          | Côtés et diagonales C M A · Construire M A · Reconnaître C M A P · Bilan (13) ; tous « parallélogrammes »                                                                                                 | 10     | 10       |
| 2. Rectangle, losange et carré | Rectangle, losange et carré C M A P · Bilan (9) ; « parallélogrammes »                                                                                                                                    | 5      | 5        |
| 3. Aires et conversions        | Aire d'un parallélogramme C M A P (« parallélogramme ») · Aire d'une figure complexe M A P (« Aires ») · Convertir des longueurs et des aires C M A P (« unités et conversions ») · Bilan (15, « Aires ») | 12     | 11       |
| Préparation                    | Quadrilatères usuels et aires avant la 5e : 273dce6f v0, 20907b18 v1, 5c13d53e v2 (CM), 1cc0d48a (carte), fdd849f5 v7, 57720668 v1, f8606374 v0 (6e)                                                      | 1      | 0        |

27 séries typées + 1 de Préparation, **114 questions + 5 cartes** dans le bloc (compte du script) ; Préparation 6
questions + 1 carte. **26 modèles à écrire** (`grades: ['5']`) : 4 cartes, 5 vrai/faux, 9 Méthodes, 4 Applications,
4 Problèmes. Empruntés à la 6e dans le bloc : c2949f9a (carte), 2db887a1 v2, 8f25c7e9, c88deb37, fdd849f5 v11.

Écartés : 810fd3be, 5fb2d24b, 1de71a20 hors v1, v3 (mêmes calculs dans d'autres unités) ; dc220b3b v1, e206964d v1
(disque, ch. 15) ; 9920615f v1 (définition déjà en v0) ; conversions directes de 6e et CM2 (c88deb37 les couvre).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6", "CM2", "CM1"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ?
   Recommandation : oui.
3. Erreurs prévues des 6 publiés de 5e repris (95bea43b, bd4bc904, 810fd3be, 5fb2d24b, 1de71a20, f628c809) dans ce
   chantier ? Recommandation : oui.
4. Bilan de la partie 3 à 15 questions (trois groupes, une question par geste) : le garder entier ? Recommandation :
   oui.

### Réponse de David (2026-12-20)

« je valide », en réponse au message qui donnait une recommandation pour chacune des quatre questions (lu comme aux
chapitres précédents) : composition validée ; **2. oui** (`niveauxPreparation: ["6", "CM2", "CM1"]`,
`niveauxAcceptes: ["6"]`) ; **3. oui** (erreurs prévues des 6 publiés) ; **4. oui** (bilan de la partie 3 à 15
questions). Page à cocher : aucun verdict enregistré.

## Lot des modèles : phase 0 (proposée le 2026-12-20)

26 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié en
prod : 5-067 à 5-072 et 5-133 sur « parallélogrammes » ; 5-073 sur « parallélogramme » ; 5-115 sur « Aires » ; 5-074 sur
« unités et conversions »). Formes : **Cours** = 4 cartes (`courseCard`, chacune un modèle à part) et 5 vrai/faux,
`intent: course` ; **Méthodes** = choix **simple** sans calcul ou étapes à ranger, `intent: method` ; Applications et
Problèmes à saisie (deux Problèmes à choix, P1 et P2), avec figure quand elle aide. Chaque variation a un coup de pouce.
Énoncés selon [enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou (`$CD = ?$ cm`,
`$\mathcal{A} = ?~\unit{cm^2}$`), consigne courte de la liste fermée en `exerciseInstruction`, `$$…$$` seulement seule ou
en fin de phrase. Figures : on ne se fie qu'aux codages ; hauteurs en pointillés avec l'angle droit. Titres grepés en
prod le 2026-12-20 : aucun pris. Erreurs prévues : trois par case à saisie (deux quand une troisième ne serait pas une
vraie erreur d'élève, dit ci-dessous), vérifiées par script sur tous les tirages (aucune n'égale la bonne réponse ni
une autre erreur de la case, garde `{{if}}` sinon) ; les choix n'en reçoivent pas, le piège de chaque option va dans la
correction. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Côtés et diagonales d'un parallélogramme** (« parallélogrammes »)

1. C1 « Cours : le parallélogramme », carte : définition ; côtés opposés de même longueur ; diagonales qui se coupent
   en leur milieu ; ce milieu est le centre de symétrie (ch. 3) ; figure codée. (5-067)
2. C2 « Cours : vrai ou faux sur les côtés et les diagonales d'un parallélogramme », 4 var. (diagonales de même longueur :
   faux ; côtés opposés de même longueur : vrai ; centre de symétrie : vrai ; deux côtés consécutifs égaux : faux). (5-069)
3. M1 « Méthode : quelle propriété du parallélogramme pour une longueur », choix simple, figure, 3 var. (CD connaissant
   AB ; OC connaissant OA ; BD connaissant OB) ; pièges : diagonales de même longueur, côtés consécutifs égaux, mesurer.
   (5-069)
4. A1 « Longueurs dans un parallélogramme », saisie, figure, 2 var. : périmètre connaissant AB = a et AD = b (erreurs :
   a + b, 4a, a × b) ; AC connaissant OA = m, avec OB = n ≠ m donné aussi (erreurs : m, 2n, m + n). (5-069)

**B. Construire un parallélogramme** (« parallélogrammes »)

5. M2 « Méthode : placer le quatrième sommet d'un parallélogramme », choix simple, 2 var. (au compas : DC = AB et
   AD = BC ; par le milieu : O milieu de [AC], D symétrique de B par rapport à O) ; pièges : symétrique de B par rapport
   à (AC), DC = BC, milieu de [AB]. (5-068)
6. M3 « Méthode : construire un parallélogramme par ses diagonales », 4 étapes à ranger (placer A, B, O ; [AO) et
   OC = OA ; [BO) et OD = OB ; tracer les côtés). (5-133)

**C. Reconnaître un parallélogramme** (« parallélogrammes »)

7. C3 « Cours : prouver qu'un quadrilatère est un parallélogramme », carte : définition, côtés opposés de même longueur
   (non croisé), diagonales de même milieu ; codages seulement ; « On sait que… Or… Donc… ». (5-070)
8. C4 « Cours : vrai ou faux pour reconnaître un parallélogramme », 3 var. (deux côtés opposés parallèles : faux,
   trapèze ; diagonales de même milieu : vrai ; diagonales de même longueur : faux). (5-070)
9. M4 « Méthode : quelle propriété prouve que c'est un parallélogramme », choix simple, figure codée, 3 var. (diagonales
   codées ; côtés opposés codés ; côtés marqués parallèles) ; options : les trois propriétés et « on ne peut pas
   conclure ». (5-070)
10. M5 « Méthode : rédiger la preuve d'un parallélogramme », 3 étapes à ranger (On sait que… ; Or… ; Donc…), lettres
    tirées. (5-070)
11. P1 « Problème : un parallélogramme caché », choix simple, 2 var. (ABA'B' formé de symétriques par rapport à O :
    parallélogramme ; étagère pliante à barres opposées égales : les étagères restent parallèles) ; pièges dans la
    correction. (5-070)

**D. Rectangle, losange et carré** (« parallélogrammes »)

12. C5 « Cours : rectangle, losange et carré », carte : définitions comme parallélogrammes particuliers ; diagonales
    (même longueur, perpendiculaires, les deux) ; le carré est rectangle et losange. (5-071)
13. C6 « Cours : vrai ou faux sur le rectangle, le losange et le carré », 4 var. (un carré est un losange : vrai ; un
    losange est un carré : faux ; diagonales du rectangle perpendiculaires : faux ; parallélogramme à diagonales de
    même longueur = rectangle : vrai). (5-072)
14. M6 « Méthode : prouver un rectangle, un losange ou un carré », choix simple, 3 var. (rectangle, losange, carré) ;
    pièges : la propriété d'une autre figure, « ses côtés opposés sont parallèles ». (5-072)
15. A2 « Longueurs dans un rectangle ou un losange », saisie, figure, 2 var. : rectangle de centre O, AC = c → OB
    (erreurs : c, 2c, c ÷ 4) ; losange de périmètre p → côté (erreurs : p ÷ 2, 4p ; deux seulement). (5-072)
16. P2 « Problème : quelle est cette figure ? », choix simple, 2 var. (cerf-volant aux baguettes perpendiculaires mais
    pas de même milieu : pas un losange ; deux bandes de même largeur en croix : un losange). (5-072)

**E. Aire d'un parallélogramme** (« parallélogramme »)

17. C7 « Cours : l'aire d'un parallélogramme », carte : A = base × hauteur associée, pas le côté oblique ; découpage en
    rectangle ; une diagonale le partage en deux triangles de même aire ; figure. (5-073)
18. C8 « Cours : vrai ou faux sur l'aire d'un parallélogramme », 3 var. (produit de deux côtés consécutifs : faux ;
    même base et même hauteur, même aire : vrai ; double de l'aire du triangle ABC : vrai). (5-073)
19. M7 « Méthode : la base et sa hauteur pour l'aire », choix simple, figure, 2 var. (hauteur intérieure ; hauteur
    relative à l'autre côté, extérieure) ; pièges : base × côté oblique, les deux côtés, base × hauteur ÷ 2. (5-073)
20. A3 « Aire d'un parallélogramme sur une figure », saisie en cm², figure avec le côté oblique donné, 2 var. : base b,
    côté s, hauteur h (erreurs : b × s, b × h ÷ 2, b + h) ; hauteur h′ relative au côté s (erreurs : b × h′, b × s,
    s × h′ ÷ 2). (5-073)
21. P3 « Problème : un terrain en parallélogramme », saisie, 2 var. : prix (erreurs : avec le côté oblique, l'aire sans
    le prix, la moitié) ; sacs d'engrais, arrondi au-dessus (erreurs : arrondi au-dessous, avec le côté oblique, l'aire
    sans division). (5-073)

**F. Aire d'une figure complexe** (« Aires »)

22. M8 « Méthode : ajouter ou retrancher des aires », choix simple, figure, 2 var. (figure en L : ajouter deux
    rectangles ; cadre : grande aire moins petite) ; pièges : multiplier les aires, le périmètre. (5-115)
23. P4 « Problème : semer du gazon », saisie, figure, 2 var. : jardin rectangulaire et allée en parallélogramme (erreurs :
    allée non retirée, allée avec le côté oblique, l'aire de l'allée seule) ; rectangle + triangle, nombre de sacs
    (erreurs : arrondi au-dessous, sans le triangle, triangle sans ÷ 2). (5-115)

**G. Convertir des longueurs et des aires** (« unités et conversions »)

24. C9 « Cours : vrai ou faux sur l'hectare et les unités d'aire », 3 var. (1 ha = 10 000 m² : vrai ; 1 km² = 1 000 m² :
    faux ; côté doublé, aire doublée : faux). (5-074)
25. M9 « Méthode : la même unité avant de calculer une aire », choix simple, 2 var. (aire en m², en cm²) ; pièges :
    multiplier puis convertir par 100, ne pas convertir, convertir l'aire par 10. (5-074)
26. A4 « Aire avec deux unités de longueur », saisie, 2 var. : parallélogramme, base en m (décimal), hauteur en cm, aire
    en m² (erreurs : sans convertir, conversion par 10, conversion par 1 000) ; triangle, base en dm, hauteur en cm,
    aire en cm² (erreurs : sans convertir, oubli de ÷ 2, aire × 100). (5-074)

**Erreurs prévues des 6 publiés repris** (`export-question-templates.ts`, puis `update-published-questions.ts` lancé par
David) :

- 95bea43b v0, CD connaissant AB = a et AD = b : b, a + b, 2a.
- bd4bc904 v2, BD dans un rectangle avec AC = c : c ÷ 2, 2c (deux).
- 810fd3be v1, v3, aire b × h : b + h, 2 × (b + h), b × h ÷ 2 (garde où deux coïncident, comme 3 et 6).
- 5fb2d24b v1, base = A ÷ h, et 1de71a20 v1, hauteur = A ÷ b : A × h (A × b), A − h (A − b), 2A ÷ h (formule du
  triangle).
- f628c809 v0 carreaux : 1 m² = 100 cm² (résultat ÷ 100), somme des deux nombres de carreaux, aire en m² ÷ côté ;
  v1 hectares et v2 m² : ÷ 100, ÷ 1 000, sans conversion.

### Réponse de David (2026-12-20)

« oui » : phase 0 validée.

### Écarts à la phase 0

- f628c809 v0 (carreaux) : la troisième erreur « aire en m² ÷ côté » (un nombre décimal sans sens) devient « l'aire en
  m² seule » (L × l), erreur déjà nommée dans les specs du modèle publié. La somme des carreaux est gardée par
  `{{if}}` (6 × 3 en carreaux de 50 cm : 12 + 6 = 18 = L × l), repliée sur « 1 m² = 100 cm² ».
- 95bea43b v0 peut tirer AD = 0 cm (a = 3, w = 3) : écart V338 au registre, hors lot ; l'erreur « AB + AD » y est
  repliée sur « 2 × AB ».
- Lot des 26 neufs (relevés par l'agent, relus à l'écran) :
  1. M3 : étapes « [AO) et OC = OA » et « [BO) et OD = OB » échangeables ; devenues « placer A, B, O · tracer [AO) et
     [BO) · au compas, C et D · tracer les côtés ».
  2. M4 v3 : la figure ne sait pas marquer des côtés parallèles : le parallélisme est dans l'énoncé.
  3. M2 : pièges écrits en entier (« milieu O de [AB], puis D symétrique de C » ; « DC = BC et AD = AB »).
  4. M7 : « les deux côtés » lu comme (AB + AD) × 2, le périmètre.
  5. M8 : troisième piège, l'autre opération (retrancher pour la figure en L, ajouter pour le cadre).
  6. M9 : « multiplier puis convertir par 100 » donnait le bon nombre (3 × 80 ÷ 100 = 2,4) ; devenu « convertir en cm,
     multiplier, puis diviser par 100 » (en cm² : multiplier par 10, ou par 100 après conversion en m) ; nombres fixes
     (3 m sur 80 cm ; 1,5 m sur 40 cm).
  7. Tirages restreints pour que les erreurs ne se confondent pas (A1, A2, A3, P3, P4, A4).
  8. Figures en plus : P1, P2, P3.
  9. M6 (relu à l'écran) : « diagonales de même longueur et perpendiculaires » prouve aussi un rectangle (un losange) ;
     remplacé par « deux côtés consécutifs de même longueur » (rectangle) et « il a un angle droit » (losange).

Écarts du lot validés par David le 2026-12-20 (« oui »).

## Publication et fichier des séries (2026-12-20)

- Relecture : « je valide » (David). `publier-lot --publier` par David : 26/26 publiés.
- Fichier des séries (`questions/series-5e-parallelogrammes-fichier.py`, sur la branche du fichier) : 28 séries,
  126 items (114 questions + 5 cartes dans le bloc, Préparation 7). Simulation contre la prod : 28 prêtes, 0 refus,
  0 chapitre de classe lié.
- Essai local (modèle « Parallélogrammes 5e (essai) » `5e5e0000-…-0081`, chapitre `…-0082` de 6B West Bay,
  Préparation `…-0083` ; 26 brouillons locaux publiés en SQL) : 28 enregistrées, rattachées, publiées ; relance :
  0 écrit ; capture prof : 0 erreur de console, parties, groupes et bilans en place.

## Fin (2026-12-20)

- `creer-series-chapitre --publier` par David : 28 enregistrées, 28 rattachées, 0 publication (aucun chapitre de classe
  lié). Vérifié en prod : 28 séries rattachées, 27 typées avec notion et partie, 1 en Préparation. PR #4359 mergée
  (premier passage de CI rouge sur T51, test de la liste blanche à 301 s ; fusion de `main`, qui avait son correctif
  #4356, puis vert).
- Préparations des niveaux suivants : aucune ligne de 4e ou de 3e n'attendait ce chapitre.
