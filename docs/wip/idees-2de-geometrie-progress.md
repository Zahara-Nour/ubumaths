# Chantier `idees-2de-geometrie`

## Reprendre ici

_Mis à jour le 2026-11-29, après `db:migrate` et la relecture._

- **État** : #3397 mergée et migrée (avec `motifs-construire`, accord de David). Garde des niveaux à 0. David a validé la relecture ; aucun verdict en base.
- **Prochaine action** : David lance `publier-lot.ts --dir <chemin absolu>/scripts/questions/idees-2de-geometrie-neufs --publier` (7 brouillons) ; je vérifie `status = published` en prod, puis fin de chantier (§ 6 de la skill : tableau de répartition, versement du journal).
- **En attente de David** : (1) la publication ; (2) garder ou non les 3 fichiers de série de relecture (non suivis, worktree `ubumaths-wt-idees-2de-geometrie-relecture`), devenus inutiles.
- **Pièges** : `--dir` en chemin ABSOLU pour toute commande `--publier` ; ma simulation de `publier-lot` est refusée par le classifieur (prod) : David la lance.
- **Worktree / branche** : `ubumaths-wt-idees-2de-geometrie-relecture` · `feat/idees-2de-geometrie-relecture` (rien de commité).

## Phase 0 (2026-11-29)

Relevé relu : [`idees-2de-geometrie-releve.md`](idees-2de-geometrie-releve.md), section « Relecture ». Bornes :
`docs/systeme/programmes/bornes/lycee/2de.md` (repère orthogonal ; norme, distance, déterminant en repère
orthonormé ; « aucun système général », l. 23). Question d'accès de la migration : **personne ne gagne d'accès**, on
range des modèles du prof. Page à cocher : https://claude.ai/artifact/AgZq3RWxdTgRJcYAeiKWHZ (collection `verdicts`). Fiches : **N** = modèle neuf, **V** = variations d'un modèle publié (à réserver dans le
tableau de répartition avant d'écrire), **O** = outil manquant, **R** = rien, **Q** = question.

### Modèles neufs

- **N1 — 4e sommet d'un parallélogramme par les coordonnées** (2G12-5, 2G26-5 ; point **2-494** « méthodes
  diverses », nœud Vecteurs ; 4 variations). Chez eux : deux cases, « justifier » en texte libre. Chez nous : deux
  cases `D(?\,;\,?)`, le corrigé donne les deux méthodes ($\overrightarrow{AB} = \overrightarrow{DC}$, ou les
  diagonales de même milieu). (a) A, B, C à coordonnées entières de −5 à 5, $\overrightarrow{AB}$ de 3 à 5 en valeur
  absolue ; (b) coordonnées décimales à un chiffre ; (c) parallélogramme nommé $ABDC$ (l'ordre des lettres change le
  sommet cherché) ; (d) « chasse au trésor » : maison M, grange G, écurie E sur un plan, T tel que TEGM soit un
  parallélogramme. Erreurs prévues : $B + C - A$ (le sommet opposé à A, ordre ABDC lu comme ABCD), $A + B - C$,
  $\overrightarrow{AB}$ ajouté à A au lieu de D. Coup de pouce : « $ABCD$ parallélogramme ⇔
  $\overrightarrow{AB} = \overrightarrow{DC}$ ».
- **N2 — Quadrilatère en repère : parallélogramme, trapèze ou ni l'un ni l'autre ?** (2G12-3, 2G27-3 ; point
  **2-494**, nœud Vecteurs ; 3 variations). Chez eux : Oui / Non, justification libre. Chez nous : pas de Oui / Non
  au hasard. Un choix à trois (« parallélogramme », « trapèze, mais pas parallélogramme », « ni l'un ni l'autre »),
  précédé des cases qui portent la preuve. (a) cases : milieux de [AC] et [BD], puis le choix ; (b) cases :
  coordonnées de $\overrightarrow{AB}$ et $\overrightarrow{DC}$, puis le choix ; (c) trapèze : $(AB) \parallel (CD)$
  ou $(AD) \parallel (BC)$, case du déterminant, puis le choix (le parallélogramme est écarté au tirage). Points de
  −5 à 5, décalage de 1 ou 2 quand ce n'est pas un parallélogramme. Erreurs prévues : sommets lus dans l'ordre ABDC,
  milieu calculé par une différence.
- **N3 — Nature d'un triangle ou d'un parallélogramme par les coordonnées** (2G12-4 ; point **2-494**, nœud
  Vecteurs ; 3 variations). Chez eux : « démontrer que… est un… », sans réponse saisie. Chez nous : les carrés des
  longueurs en cases, puis un choix. (a) triangle ABC : $AB^2$, $AC^2$, $BC^2$, puis le choix « rectangle en A /
  isocèle en A / rectangle et isocèle en A / aucun des trois ». Pas d'équilatéral : il est impossible avec des
  coordonnées entières. (b) parallélogramme ABCD donné : longueurs des diagonales et de deux côtés consécutifs,
  puis un choix **à plusieurs bonnes réponses** (`plusieurs: oui`) : losange, rectangle, carré. Un carré se coche
  aussi losange et rectangle. (c) même chose, la preuve passe par le milieu commun des diagonales (quadrilatère
  quelconque donné). Coordonnées de −5 à 5, côtés de 1 à 5. Erreurs prévues : carré coché seul, différences non
  élevées au carré.
- **N4 — Point d'intersection de deux droites lu sur un graphique** (2G34-10 ; point **2-319**, nœud
  « intersection de deux droites » ; 3 variations). Chez eux : deux cases, point dans le graphique ou en dehors.
  Chez nous : ` ```courbe ` avec deux droites, deux cases. (a) point d'intersection à coordonnées entières,
  dans la fenêtre ; (b) point dans la fenêtre, mais à coordonnées demi-entières : lire les équations réduites
  (cases), puis calculer ; (c) point **hors de la fenêtre** : équations lues, puis calcul (2-319 au sens strict).
  Pentes entières ou $p/q$ avec $q \in \{2 ; 3\}$, écart de pentes ≥ 1/2. Erreurs prévues : coordonnées
  inversées, point lu à une graduation près. 2G34-13 (trois droites, six cases) : non, trop lourd.
- **N5 — Tracer une droite par un point et sa pente** (2G32-4, cas 1 et 2 ; point **2-313**, nœud « coefficient
  directeur et ordonnée à l'origine » ; 2 variations). Chez eux : tracé libre non vérifié. Chez nous : geste
  `tracer:` (deux points posés). (a) pente entière de −4 à 4 ; (b) pente $p/q$ avec $q \in \{2 ; 3\}$. A de −3 à 3
  en abscisse, de −2 à 2 en ordonnée. Coup de pouce : « Depuis A, avance de 1 (ou de $q$), monte de $m$ (ou de $p$) ».

### Variations de modèles publiés

- **V1 — `576e8aed` Distance entre deux points** (2-301 ; 2G12-1 ; +2 variations). (d) C est-il sur le cercle de
  centre A passant par B ? Cases $AB^2$ et $AC^2$, puis Oui / Non : la comparaison porte la réponse, ce n'est pas un
  Oui / Non au hasard. C est obtenu par un quart de tour de $\overrightarrow{AB}$, ou décalé de 1. (e) C est-il sur
  la médiatrice de [AB] ? Cases $CA^2$ et $CB^2$, puis Oui / Non.
- **V2 — `59f818c4` Coordonnées du milieu** (2-302 ; 2G12-2 ; +1). (d) A et B à coordonnées fractionnaires
  (dénominateurs 2, 3, 4), réponse en fraction. Le corrigé réduit au même dénominateur.
- **V3 — `5a97d95a` Coordonnées du vecteur AB** (2-294 ; 2G25-3, 2G26-4, 2G26-6 ; +4). (d) coordonnées en tiers
  et en quarts ; (e) image A' de A par la translation de vecteur $\vec u$ ; (f) antécédent : A connaissant A' et
  $\vec u$ ; (g) D tel que $\overrightarrow{CD} = k\overrightarrow{AB}$ ($k$ entier de −4 à 4, sauf −1, 0, 1).
  Erreurs prévues : $A - B$, $A' + \vec u$ en (f).
- **V4 — `b9f06686` Coordonnées d'une somme** (2-300 ; 2G26-1, 2, 3 ; +3). (e) $\overrightarrow{AB} +
  \overrightarrow{CD}$ depuis quatre points (pas de Chasles) ; (f) $\overrightarrow{AB} - \overrightarrow{CD}$ ;
  (g) $\vec u + \vec v$ à coordonnées fractionnaires.
- **V5 — `da5554a9` Vecteurs colinéaires, sur la figure** (2-290 ; 2G21-1, 2G21-2 ; +1). (c) un couple
  $(\vec u, \vec v)$ sur quadrillage, et un choix à plusieurs bonnes réponses : « égaux », « opposés »,
  « colinéaires », « de même norme », « de même sens ». Les distracteurs de chez eux : même norme et même sens
  apparent, colinéaire de sens contraire mais pas opposé.
- **V6 — `51192dc4` Représenter la somme de deux vecteurs** (2-297 ; 2G23-1, 2G23-2 ; +2). (b) $\vec u$ et $\vec v$
  dessinés loin de A (` ```courbe ` `vecteurs:`), tracer $\vec u + \vec v$ depuis A ; (c) $\vec v$ part de A, $\vec u$
  est ailleurs.
- **V7 — `6e074f0e` Équation par deux points** (2-314 ; 2G31-2 ; +1). (d) $y_A = y_B$ : droite horizontale $y = c$.
- **V8 — `e6552232` Équation par un point et sa pente** (2-441 ; 2G31-4, parallèle seulement ; +2). (c) d passe
  par A et est parallèle à $d' : y = mx + p$ (pente entière) ; (d) même chose, pente fractionnaire. Erreur prévue :
  $d'$ recopiée.
- **V9 — `7d605742` Reconnaître des vecteurs directeurs** (2-311 ; 2G32-4, cas 3 ; +1). (c) tracer la droite
  passant par A de vecteur directeur $\vec u$ (geste `tracer:`), $\vec u$ de −4 à 4 sur −3 à 3, coordonnées
  différentes.
- **V10 — `2cfae58d` Tracer une droite par une équation cartésienne** (2-445 ; 2G32-5 ; +2). (c) $a = 0$ :
  $ky + c = 0$, droite horizontale ; (d) $b = 0$ : droite verticale.
- **V11 — `7c0f1c1a` Équation cartésienne** (2-312 ; 2G34-2 sans le mot « système » ; +1). (e) M est-il sur $d$,
  sur $d'$ ? Choix à quatre : « sur $d$ seulement », « sur $d'$ seulement », « sur les deux », « sur aucune ».
- **V12 — `f381c646` Lire la pente sur un graphique** (2-315 ; 2G34-9 sans le mot « système » ; +1). (c)
  ` ```associer ` : trois courbes, chacune avec une droite, à relier à trois équations réduites (pentes et ordonnées
  à l'origine voisines). Une courbe par élément, comme le permet `associer` (n° 27 : seul ` ```courbe ` y est
  accepté).
- **V13 — `d4f38d30` Lire et `d4d56c1b` Placer les coordonnées d'un point** (5e, 5-047 et 5-128, qui sont dans la
  liste des automatismes de 2de ; 2G12-6, 2G12-7 ; +2 chacun). (d) repère orthogonal **non normé** (abscisses de 1
  en 1, ordonnées de 2 en 2 ou de 5 en 5) ; (e) deux points d'un coup. Les fractions restent hors bornes de 5e :
  demi-unités seulement, écrites en décimal (0,5).

### Collège (automatismes de 2de)

- **V14 — `a69eb7f7` Angles et droites parallèles** (5e ; 2G10-1 ; +1). (c) figure « papillon » : deux parallèles,
  deux sécantes qui se coupent entre elles, deux angles donnés, trois angles à trouver (cases).
- **V15 — `bd4bc904` Rectangle, losange, carré : propriétés** (5e ; 2G10-2 ; +1). (d) parallélogramme avec deux côtés
  consécutifs égaux et/ou perpendiculaires (codés), choix à plusieurs bonnes réponses (le carré coche aussi
  losange et rectangle).
- **V16 — `22d947f4` Pythagore** (4e, 4-034 ; 2G11-1, 2G11-5 ; +3). (g) losange : côté et demi-diagonale donnés,
  l'autre diagonale ; (h) rectangle : diagonale depuis les côtés ; (i) hauteur d'un triangle équilatéral, arrondie
  au dixième. La réciproque de 2G11-1 n'est pas ici : un autre point (4e).
- **V17 — `6a770d04` Volume d'une pyramide** (4e, 4-029 ; 2G11-4 ; +1). (h) base triangulaire quelconque : base
  et hauteur du triangle, hauteur de la pyramide.

### Outils manquants

- **O1 — Vecteur à représenter, d'extrémité imposée** (2G25-1 cas 2). `tracer: vecteur u` impose l'origine
  (`depuis A`), pas l'extrémité. Recommandation : le noter dans `outils-manquants.md`, **pas maintenant**
  (l'origine imposée couvre la capacité 2-298).
- **O2 — Repère non orthogonal** (2G12-6, 2G12-7) : ` ```courbe ` ne dessine que des axes perpendiculaires.
  **Hors programme** (2de : repère orthogonal). Recommandation : ne rien noter.

### Rien

- **R** : 2G11-2, 2G11-3, 2G24-1, 2G25-2, 2G27-1, 2G27-2, 2G31-1, 2G32-6, 2G33-1 (✅ couverts) ; 2G20-1 (translation
  de collège : `0150ef82`, `c8306505`) ; 2G32-1 à 3 (« équation cartésienne » imposée : nos cases acceptent toute
  équation juste, la conversion est dans `7c0f1c1a`) ; 2G34-3 (intersection en cartésienne : hors capacité,
  « données par leur équation réduite ») ; 2G34-5 (comparaison : `718b7183`) ; 2G34-12 (paraboles) ; 2G34-13 ;
  2G31-4, perpendiculaire (1re SPE, `518f7f0b`).

### Questions

- **Q1 — Lire l'équation réduite sur un graphique, en 2de** (2G31-3). `f5585668` sait le faire, tagué 2-314, mais
  ses niveaux sont ceux de 1re seuls (décision du 2026-11-06, automatismes de 1re). Lui ajouter le niveau 2, avec
  une variation « droite verticale $x = a$ » ? Recommandation : **oui**. Le point est de 2de, et un second modèle
  ferait doublon. Non = rien en 2de pour 2G31-3.
- **Q2 — Systèmes de deux équations, hors programme** (2G34-4 combinaison, 2G34-6 substitution, 2G34-8 problèmes à
  deux inconnues ; bornes : « aucun système général »). Les ranger **sans point**, comme les autres idées hors
  programme de Seconde (décision du 2026-11-20) ? Recommandation : **oui** pour un modèle « Résoudre un système »
  (substitution, combinaison, solution entière de −6 à 6) et un modèle « Problème à deux inconnues » (3 familles :
  pattes et roues, deux achats, âges). Non = rien.
- **Q3 — Droites confondues** (2G33-2, 2G34-1, 2G34-7) : un 3e choix « confondues » dans `c23f5a94` ?
  Recommandation : **non**. Le BO dit « parallèles ou sécantes », et des droites confondues sont parallèles. Le
  modèle exclut déjà ce cas au tirage.

### Réponse de David (2026-11-29)

« Je te suis » : toutes les recommandations sont suivies. N1 à N5 : oui. V1 à V17 : oui. O1 : noté (`outils-manquants.md` n° 93), pas maintenant. Q1 : oui (niveau 2 ajouté à f5585668, plus une variation « x = a »). Q2 : oui, deux modèles sans point. Q3 : non. La page à cocher est restée vide.

## Historique

### 2026-11-29 — mise en prod et relecture

- `db:migrate` : 20261129161339 (motifs-construire), 20261129162233, 20261129162242 appliquées. Prod : 7 neufs rangés (points 2-494 ×3, 2-319, 2-313, deux sans point), f5585668 `[1_SPE, 1_TECHNO, 2]`. `garde-niveaux-tags` : aucun niveau manquant.
- Séries de relecture préparées (2de 13, 4e 2, 5e 4, simulation verte), puis David a validé la relecture sans elles.

### 2026-11-29 — #3397 mergée

- CI : un échec intermittent hors du diff (`carnet-courriels-exception.test.ts`, vert sur `main`), job relancé, vert. `check:migrations --pr 3397` vert.
- `db:migrate` non lancé : une migration d'une autre session (`motifs-construire`) en attente.

### 2026-11-29 — 2e PR : rangement et contenu

- David a lancé `create-questions --publier` : 9bc52d3e (N1), 67c491ca (N2), f60d5079 (N3), b04072b2 (N4), 1354f768 (N5), db4220a5 (problème), 17ebe187 (système), en brouillon ; `level` de prod = ceux des fichiers, aucune autre session dans ces sous-notions.
- Q1 : la verticale en pointillés (`asymptotes:`) est gardée (recommandation suivie par David).
- Compte corrigé : **32** variations ajoutées (la phase 0 en prévoyait 32 ; « 33 » venait de « +17 » pour V1–V8, qui en font 16).
- Migrations générées depuis la prod ; exception `EXCEPTIONS_NIVEAUX` de f5585668 retirée (test : 11 exceptions).
- Fixtures rejouées : 4 fichiers verts (804 tests) ; corps des deux migrations vidé sur copie → 12 rouges ; restauré à l'identique. `security-auditor` : aucun bloquant (rien sur policies ni droits, rollback gardé, anciennes variations inchangées en tête).

### 2026-11-29 — écriture du lot

- Branche renommée `feat/idees-2de-geometrie`, à jour d'`origin/main` ; 19 publiés exportés de prod (0036cc58c0).
- Nœuds relevés en prod : N1 `Géométrie > Vecteurs > égalité de vecteurs`, N2 `… > colinéarité`, N3 `… > norme` (2-494 est sur la notion Vecteurs) ; N4 `Géométrie > Géométrie repérée > intersection de deux droites` (2-319) ; N5 `Fonctions > Fonctions affines > coefficient directeur et ordonnée à l'origine` (2-313) ; Q2 sans point, `Matrices > Systèmes linéaires > résolution` (aucun nœud de systèmes plus proche).
- Quatre agents : `docs/wip/questions/idees-2de-geometrie-{neufs-a,neufs-b,publies-a,publies-b}.py`. Specs : N1 39, N2 48, N3 78, N4 54, N5 24, système 34, problème 32 ; publiés : +17 variations (V1–V8), +16 (V9–V17, Q1). Écarts aux fiches (docstrings) : N2 (c) deux cases de déterminant ; N3 (c) rectangle par Pythagore dans ABD ; N4 (b) pentes impaires d'écart 2, (c) pentes en demis ou tiers ; systèmes sans coefficient ±1 ; 2 erreurs prévues au lieu de 3 quand une 3e n'existe pas (Q2, N2, V13 e, V14, V16 h, Q1) ; V5 et V15 : réponse partielle = demi-point (`unoptimal_form`).
- Vérifié : `create-questions` (simulation) 26 fichiers verts ; `sonde-courbes` et `sonde-figures` 0 problème ; relance des scripts des publiés sans effet ; diff des publiés = ajouts seuls. Rendu vu en base locale (WebKit, cartes de N4, N5, V5, V6, V9, V10, V12, V13, V14, V15, Q1, Q2) : figures, choix, prix « 14,80 € » justes.
- Question pour David : la verticale de Q1 en pointillés (`asymptotes:`).

### 2026-11-29 — relecture des verdicts

- 54 modèles cités réexportés de la prod et relus ; base cherchée pour les ❌ ; BO de 2de et `curriculum_point_automatismes` relus ; six fichiers source rouverts (concordants).
- 4 verdicts changés (2G11-5, 2G12-5, 2G26-6, 2G33-1), bornes du BO notées : détail dans le relevé.

### 2026-11-29 — prise et relevé

- Rubrique « Géométrie, vecteurs, repérage » (2G) réservée sur `main` (beeaca32d9).
- 57 exercices dans la copie locale : 2G10 (2), 2G11 (5), 2G12 (7), 2G20 à 2G27 (18), 2G31 à 2G33 (12),
  2G34 (13).
- Prod (lecture seule) : chaque point de géométrie de Seconde (2-287 à 2-324, 2-433 à 2-445) a un
  modèle publié tagué, sauf 2-493 et 2-494 (résoudre des problèmes par une méthode au choix), qui n'en
  ont aucun. 75 modèles exportés pour la comparaison (Seconde et collège voisin).
- Question d'accès de la migration : personne (on range des modèles).
