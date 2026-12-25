# Plan des exercices (mathématiques fixées)

A = variante autonome demandée en plus de la guidée. Résultats contrôlés par le calcul le 2026-12-25 ; à revérifier dans
`assert_all.py` ; signaler toute erreur. Toutes les égalités ci-dessous sont vectorielles quand elles portent sur deux lettres (AG = AB + AD + AE), sauf mention
« longueur ».

## Fiche « Vecteurs de l'espace · Grands classiques » → `classiques/`

Catégorie `application`. S1 « Des tétraèdres » (C01, C02), S2 « Droites, plans et sections » (C03, C04, C05).

- **C01 « Les médianes d'un tétraèdre sont concourantes »** (A) — Tétraèdre ABCD (quatre points non coplanaires). Définir : une médiane du tétraèdre joint un sommet au centre de gravité de la face opposée. I milieu de [CD],
  A′ centre de gravité de BCD ; rappeler (vu dans le plan) : A′ est sur la médiane [BI], BA′ = (2/3) BI.
  1. Démontrer A′B + A′C + A′D = 0 (A′C + A′D = 2A′I = (2/3)BI, A′B = −(2/3)BI). En déduire AA′ = (1/3)(AB + AC + AD).
  2. G défini par AG = (3/4) AA′. Démontrer AG = (1/4)(AB + AC + AD), puis GA + GB + GC + GD = 0.
  3. Un seul point G vérifie cette dernière égalité (si G et G′ : 4GG′ = 0). L'égalité ne distingue aucun sommet : G est donc aussi sur les médianes issues de B, C, D, aux trois quarts en partant du sommet. (Rédiger : le
  point défini de même à partir de B vérifie la même égalité, donc c'est G.) Les quatre médianes sont concourantes en G ; G est leur seul point commun : si (AA′) et (BB′) étaient confondues, A′ serait sur (AB), qui ne coupe le plan (BCD) qu'en B, or A′ ≠ B.
  4. Le petit tétraèdre A′B′C′D′ des centres de gravité des faces : A′B′ = −(1/3) AB (AB′ = (1/3)(AC + AD)) ; arêtes parallèles à celles de ABCD, trois fois plus courtes ; volume divisé par 27. GA′ = −(1/3) GA, donc GA′ + GB′ + GC′ + GD′ = 0 : même point G.
  Comparer avec le triangle : 2/3 devient 3/4. Figure d'énoncé : tétraèdre, I, A′, médianes [BI] et [AA′] (sans G) ; au corrigé, les quatre médianes et G.
- **C02 « Le théorème de Varignon dans l'espace »** (A) — A, B, C, D non coplanaires ; ligne brisée fermée ABCD (« quadrilatère gauche »). I, J, K, L milieux de [AB], [BC], [CD], [DA].
  1. IJ = (1/2)AC, LK = (1/2)AC : IJKL est un parallélogramme (non aplati : IJ et IL = (1/2)BD non colinéaires, sinon (AC) et (BD) seraient parallèles et A, B, C, D coplanaires). Donc I, J, K, L sont coplanaires alors que A, B, C, D ne le sont pas.
  2. Le plan (IJK) a pour direction AC et BD : il est parallèle à (AC) et à (BD). Aucun des sommets n'est dans ce plan : si A y était, alors B aussi (droite (AI)), puis C (droite (BJ)) et D (droite (CK)) : contradiction ;
  de même en partant de B, C ou D. Donc strictement parallèle aux deux droites.
  3. M milieu de [AC], N milieu de [BD] : IM = (1/2)BC = NK : IMKN est un parallélogramme. Les diagonales [IK] et [JL] de IJKL ont le même milieu ; [IK] et [MN], diagonales de IMKN, aussi. Donc les trois segments joignant les milieux de deux
  arêtes opposées ont le même milieu O.
  4. IJKL losange ⇔ AC = BD (longueurs) ; rectangle ⇔ IK = JL (longueurs).
  5. Tétraèdre régulier d'arête a (longueurs) : AK = BK = a√3/2 (hauteurs de triangles équilatéraux), triangle ABK isocèle en K, IK² = 3a²/4 − a²/4 = a²/2 ; de même JL² = a²/2 ; donc IJKL est un carré de côté a/2, d'aire a²/4. On coupe un tétraèdre régulier
  par un plan et la tranche est un carré. Pour a = 6 cm : 9 cm².
  Contexte : Pierre Varignon, mathématicien français (1654-1722) ; dans le plan, les milieux des côtés d'un quadrilatère forment un parallélogramme. Figure d'énoncé : tétraèdre avec I, J, K, L marqués, sans les relier ; au corrigé, le parallélogramme, puis M, N, O.
- **C03 « Un plan qui coupe un cube en hexagone »** (A) — Cube ABCDEFGH de côté c (ABCD en bas ; E, F, G, H au-dessus de A, B, C, D). Repère (A ; AB, AD, AE). Milieux : I de [BC] (1 ; 1/2 ; 0), J de [CD] (1/2 ; 1 ; 0), K de [DH] (0 ; 1 ; 1/2),
  L de [EH] (0 ; 1/2 ; 1), M de [EF] (1/2 ; 0 ; 1), N de [BF] (1 ; 0 ; 1/2).
  Rappeler dans l'énoncé : I, J, K non alignés ; P est dans le plan (IJK) ⇔ IP est combinaison linéaire de IJ et IK. Aucune équation de plan, aucun produit scalaire (chapitres suivants).
  1. Coordonnées des six points. IJ(−1/2 ; 1/2 ; 0), IK(−1 ; 1/2 ; 1/2) : non colinéaires.
  2. IL = −2IJ + 2IK, IM = −3IJ + 2IK, IN = −2IJ + IK : les six points sont coplanaires. (Guidée : chercher les coefficients par un système pour L, puis donner la méthode pour M et N.)
  3. Section : dans chaque face, le plan (IJK) contient deux des six points, il coupe donc le plan de la face suivant la droite qui les joint (les deux plans sont distincts), et la face suivant un segment : [IJ] (ABCD), [JK] (CDHG), [KL] (ADHE), [LM] (EFGH), [MN] (ABFE), [NI] (BCGF). La section
  est l'hexagone IJKLMN.
  4. Hexagone régulier : O(1/2 ; 1/2 ; 1/2) centre du cube, milieu de [IL], [JM] et [KN]. Côtés et rayons sont tous des moitiés de diagonales de face : IJ = (1/2)BD, JK = (1/2)CH, KL = (1/2)DE, etc. ; OI = (1/2)EB, OJ = (1/2)ED, OK = (1/2)BD…
  (à vérifier par les coordonnées), longueur c√2/2. Six triangles équilatéraux : hexagone régulier.
  5. Aire : 6 × (√3/4) × c²/2 = (3√3/4)c² ≈ 1.30c² ; plus grande que l'aire d'une face c² ; c = 4 cm : 12√3 ≈ 20.8 cm².
  6. Une section d'un cube par un plan peut-elle être un heptagone ? Non : au plus un côté par face, et il n'y a que six faces.
  Figure d'énoncé : cube avec I, J, K seulement. Au corrigé : l'hexagone et son centre.
- **C04 « La diagonale du cube percée au tiers »** (A) — Cube ABCDEFGH ; diagonale [AG] ; plans (BDE) et (CFH).
  1. AG = AB + AD + AE.
  2. P tel que AP = (1/3)AG : PB + PD + PE = 0 (= 3PA + AB + AD + AE), donc P est le centre de gravité de BDE ; BP = (1/3)(BD + BE), donc P est dans le plan (BDE). A n'est pas dans (BDE) : la droite (AG) coupe ce plan au seul point P.
  3. De même Q tel que GQ = (1/3)GA : GC = −AE, GF = −AD, GH = −AB, de somme GA ; Q est le centre de gravité de CFH et le seul point commun à (AG) et (CFH).
  AP = PQ = QG : la diagonale est coupée en trois segments égaux. FH = BD, CF = DE : les deux plans sont parallèles (strictement : P ≠ Q sont sur (AG), qui coupe chacun des plans en un seul point).
  4. Aucune longueur n'a servi : le résultat est vrai pour tout pavé droit. Pavé AB = 3, AD = 4, AE = 12 (longueurs) : AG = 13, AP = 13/3.
  5. Retour au cube, arête a. AP = a√3/3 ; BP = (2/3) × hauteur du triangle équilatéral BDE de côté a√2 = a√6/3 ; AP² + BP² = a² = AB² : (AP) est perpendiculaire à (BP) ; de même pour D et E. Vu dans l'axe de la diagonale, le cube paraît donc hexagonal (remarque, une phrase, sans preuve).
  6. Les deux plans découpent le cube en trois morceaux : ABDE et GCFH, de volume a³/6 chacun, et le morceau du milieu, 2a³/3.
  Figure d'énoncé : cube, diagonale [AG], triangles BDE et CFH (couleurs différentes, un des deux en tirets), sans P ni Q ; au corrigé, P et Q.
- **C05 « Le théorème du toit »** (A) — Énoncé du théorème : deux plans P1 et P2 sécants suivant une droite Δ ; d1 une droite de P1, d2 une droite de P2 ; si d1 et d2 sont parallèles, alors Δ leur est parallèle. Image : les deux pans d'un toit, les gouttières et le faîtage.
  1. Preuve par l'absurde : u vecteur directeur de d1 et d2, w vecteur directeur de Δ. Si u et w n'étaient pas colinéaires, ils formeraient une base de la direction de P1, et aussi de celle de P2 ; les deux plans auraient la même direction, donc seraient parallèles : contradiction avec « sécants ».
  2. Pyramide SABCD, base ABCD parallélogramme. (SAB) et (SCD) ont S en commun et sont distincts : sécants suivant une droite passant par S, parallèle à (AB) et (CD). De même (SAD) et (SBC) : la parallèle à (AD) passant par S.
  3. M sur [SA] avec SM = (1/3)SA. Le plan (BCM) coupe (SAD) suivant une droite passant par M ; (BC) est parallèle à (AD) ; toit : cette droite est la parallèle à (AD) passant par M ; elle coupe [SD] en N. SN = (1/3)SD (N défini par cette égalité vérifie MN = (1/3)AD ; unicité du point d'intersection).
  MN = (1/3)BC : la section BCNM est un trapèze ; BC = 6 cm : MN = 2 cm. (Dire que les autres côtés sont [MB] dans (SAB) et [CN] dans (SCD).)
  4. Trois plans sécants deux à deux suivant trois droites distinctes : ces droites sont concourantes ou parallèles. P1 ∩ P2 = d3, P1 ∩ P3 = d2, P2 ∩ P3 = d1. d2 et d3 sont dans P1 : si elles se coupent en O, O est dans les trois plans, donc sur d1 ; sinon elles sont parallèles, et le toit appliqué à P2 et P3 donne d1 parallèle. Un exemple
  de chaque cas : les faces d'un tétraèdre issues d'un sommet ; les faces latérales d'un prisme.
  Figures d'énoncé : un toit (deux plans, d1, d2, Δ) ; pyramide avec M. Corrigé : pyramide avec la section et la droite passant par S.

## Fiche « Vecteurs de l'espace · Pour aller plus loin » → `plus-loin/`

Catégorie `recherche`. S1 « Vers le supérieur » (P01), S2 « Au-delà du programme » (P02, P03).

- **S1 P01 « Des vecteurs à n coordonnées, des familles libres »** (A) — Outils expliqués : un vecteur de ℝⁿ est une liste de n réels ; somme et produit par un réel coordonnée par coordonnée ; combinaison linéaire. Une famille est **libre** si la seule combinaison linéaire de ses vecteurs égale au vecteur nul est celle dont tous
  les coefficients sont nuls ; sinon elle est **liée**. Exemple traité dans l'énoncé (dans ℝ³ ou ℝ⁴), autre que ceux des questions.
  1. Dans ℝ⁴ : u = (1 ; 0 ; 2 ; −1), v = (0 ; 1 ; 1 ; 3). 2u − v = (2 ; −1 ; 3 ; −5). w = (3 ; −2 ; 4 ; −9) = 3u − 2v ; t = (1 ; 1 ; 1 ; 1) n'est pas combinaison de u et v. (u, v) est libre, (u, v, w) est liée.
  2. Le lien avec l'espace : deux vecteurs forment une famille liée ⇔ ils sont colinéaires ; trois vecteurs : liée ⇔ l'un est combinaison linéaire des deux autres ; dans l'espace, trois vecteurs forment une famille libre ⇔ ils ne sont pas coplanaires ⇔ ils forment une base.
  3. Dans ℝ⁴ : a = (1 ; 0 ; 0 ; 0), b = (1 ; 1 ; 0 ; 0), c = (1 ; 1 ; 1 ; 0), d = (1 ; 1 ; 1 ; 1). Famille libre ; tout (x ; y ; z ; t) = (x − y)a + (y − z)b + (z − t)c + t d, de façon unique : une base de ℝ⁴.
  4. Dans ℝ², trois vecteurs sont toujours liés (deux colinéaires, ou base du plan). Admettre : dans ℝⁿ, n + 1 vecteurs sont toujours liés.
  5. Équilibrer une réaction : une molécule = (nombre de C ; de H ; de O). Propane C₃H₈ : p = (3 ; 8 ; 0), dioxygène o = (0 ; 0 ; 2), dioxyde de carbone k = (1 ; 0 ; 2), eau e = (0 ; 2 ; 1). Quatre vecteurs de ℝ³ : liés d'après 4. Résoudre xp + yo + zk + te = 0 : z = −3x, t = −4x, y = 5x ; donc p + 5o = 3k + 4e :
  C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O ; à un facteur près, c'est la seule façon. (o, k, e) est une base de ℝ³. ⚠️ `e` est lu comme le nombre d'Euler dans `~…~` : vecteurs avec flèche, en `$…$`.
- **S2 P02 « Le théorème de Desargues »** (A) — Girard Desargues, mathématicien et architecte français du XVIIe siècle. Deux triangles ABC et A′B′C′ dont les droites (AA′), (BB′), (CC′) sont distinctes et se coupent en O ; (AB) et (A′B′) se coupent en K, (BC) et (B′C′) en L, (CA) et (C′A′) en M. Théorème : K, L, M sont alignés.
  1. Preuve sans calcul quand les deux triangles sont dans deux plans différents P et P′ (O dans aucun des deux) : (AB) et (A′B′) sont dans le plan (OAB) ; K est dans P et dans P′ ; de même L et M ; or P ∩ P′ est une droite.
  2. Exemple quand tout est dans un même plan, où cette preuve ne dit plus rien (P = P′) : OA′ = 2OA, OB′ = 3OB, OC′ = (3/2)OC. K tel que OK = 4OA − 3OB : AK = −3AB et OK = 2OA′ − OB′, donc A′K = −A′B′ : K est bien l'intersection. OL = −OB + 2OC (= −(1/3)OB′ + (4/3)OC′), OM = −2OA + 3OC (= −OA′ + 2OC′).
  KL = −4OA + 2OB + 2OC, KM = −6OA + 3OB + 3OC = (3/2)KL : alignés.
  3. Cas général : OA′ = aOA, OB′ = bOB, OC′ = cOC, a, b, c non nuls, différents de 1, deux à deux distincts. Poser α = a/(1 − a), β = b/(1 − b), γ = c/(1 − c) ; deux à deux distincts (α − β = (a − b)/((1 − a)(1 − b))). (α − β)OK = αOA − βOB : vérifier que ce point est sur (AB) (coefficients de somme 1)
  et sur (A′B′) (αOA = (α/a)OA′ avec α/a = 1/(1 − a) = 1 + α, donc (α − β)OK = (1 + α)OA′ − (1 + β)OB′, différence α − β). De même (β − γ)OL = βOB − γOC, (γ − α)OM = γOC − αOA. Somme : (α − β)OK + (β − γ)OL + (γ − α)OM = 0, coefficients de somme nulle, d'où (β − γ)KL + (γ − α)KM = 0 : alignés.
  Expliquer dans l'énoncé l'outil : P est sur la droite (AB) ⇔ OP = sOA + tOB avec s + t = 1 (pour O, A, B non alignés) ; le faire démontrer ou le démontrer dans l'énoncé.
  4. Et si a = b ≠ c ? (A′B′) et (AB) sont parallèles, K n'existe pas ; α = β donne (α − γ)ML = αAB : (ML) est parallèle à (AB).
  Contrôle : a = 2, b = 3, c = 3/2 : α = −2, β = −3/2, γ = −3.
  Figure d'énoncé pour 2) : O(0 ; 0), A(2 ; 2), B(2 ; 1), C(3 ; 1), A′(4 ; 4), B′(6 ; 3), C′(4.5 ; 1.5), sans K, L, M ; au corrigé K(2 ; 5), L(4 ; 1), M(5 ; −1) et leur droite. Ne pas écrire ces coordonnées dans le texte. Figure d'énoncé pour 1) si elle se dessine bien : deux triangles dans deux plans, O.
- **S2 P03 « L'hypercube »** (A) — Outils expliqués : un point à quatre coordonnées ; on ne le voit pas, on calcule. Segment, carré, cube, hypercube : points dont toutes les coordonnées sont entre 0 et 1, avec n = 1, 2, 3, 4 coordonnées. Sommet : toutes les coordonnées valent 0 ou 1. Arête : une coordonnée libre dans [0 ; 1], les autres fixées à 0
  ou 1. Face carrée : deux libres. Cube : trois libres. Distance (définition qui prolonge la formule) : racine de la somme des carrés des différences des coordonnées.
  1. Carré et cube : retrouver par ce codage 4 sommets et 4 arêtes, puis 8 sommets, 12 arêtes, 6 faces.
  2. Hypercube : 16 sommets, 32 arêtes (4 × 2³), chaque sommet est sur 4 arêtes (autre calcul : 16 × 4/2).
  3. 24 faces carrées (C(4 ; 2) × 2²), 8 cubes (4 × 2). Contrôle : 16 − 32 + 24 − 8 = 0 ; pour le cube 8 − 12 + 6 = 2 (remarque).
  4. En dimension n : C(n ; k) × 2^(n−k) morceaux à k coordonnées libres. Total 3^n (chaque coordonnée : 0, 1 ou libre) ; n = 4 : 16 + 32 + 24 + 8 + 1 = 81.
  5. Distances depuis O(0 ; 0 ; 0 ; 0) : √k pour un sommet à k coordonnées égales à 1 ; il y en a C(4 ; k) : 1, 4, 6, 4, 1. Grande diagonale : √4 = 2, exactement le double de l'arête (carré √2, cube √3). Pour quels n la diagonale est-elle un entier ? n carré parfait.
  6. Dessiner : on choisit quatre vecteurs du plan et le sommet (x ; y ; z ; t) est placé en x i + y j + z k + t l. Sur la figure de l'énoncé, placer (1 ; 0 ; 1 ; 0) et (1 ; 1 ; 0 ; 1) ; deux arêtes de même direction dans l'hypercube sont dessinées par des segments parallèles et de même longueur : pourquoi ? (différence de deux sommets = i, j, k ou l.)
  Vecteurs du dessin : i(3 ; 0), j(0 ; 3), k(1.2 ; 0.8), l(−0.9 ; 1.7) ou d'autres si les sommets se superposent (contrôler : 16 images distinctes, écart minimal suffisant). Figure d'énoncé : les 32 arêtes, une couleur par direction (4 couleurs et 4 traits si possible), seuls O et les extrémités des quatre vecteurs nommés.
