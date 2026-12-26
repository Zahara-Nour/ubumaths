-- ============================================================================
-- Bibliothèque de constructions : 25 constructions classiques, EN BROUILLON
-- ============================================================================
-- Chantier constructions-bibliotheque, PR 2 du lot 1 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 4 et § 6).
--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/classiques.ts — ne pas éditer à la main.
--
-- Rang, niveau, titre :
--    10 CE2 « Milieu d’un segment à la règle graduée »
--    20 CM1 « Cercle de centre O passant par A »
--    30 CM1 « Perpendiculaire à l’équerre »
--    40 CM1 « Carré de côté donné »
--    50 CM1 « Rectangle de dimensions données »
--    60 6   « Parallèle à l’équerre (en faisant glisser) »
--    70 6   « Parallèle par deux perpendiculaires, à l’équerre »
--    80 6   « Médiatrice à la règle graduée et à l’équerre »
--    90 6   « Médiatrice au compas (arcs égaux) »
--   100 6   « Bissectrice au rapporteur »
--   110 6   « Triangle équilatéral au compas »
--   120 6   « Symétrique d’un point au compas »
--   130 5   « Perpendiculaire au compas (arcs égaux) »
--   140 5   « Perpendiculaire au compas (rayon libre) »
--   150 5   « Parallèle par deux perpendiculaires, au compas »
--   160 5   « Parallèle au compas (parallélogramme) »
--   170 5   « Médiatrice au compas (cercles de rayon AB) »
--   180 5   « Bissectrice au compas (arcs égaux) »
--   190 5   « Bissectrice au compas (arc et milieu) »
--   200 5   « Reporter un angle au compas »
--   210 5   « Symétrique d’un point par rapport à un point »
--   220 5   « Hauteur d’un triangle (dont la hauteur extérieure) »
--   230 5   « Médiane d’un triangle »
--   240 5   « Cercle circonscrit à un triangle »
--   250 5   « Retrouver le centre d’un cercle »
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change. Les lignes sont des BROUILLONS (is_public = false) : lues
-- par le prof seul, comme tout brouillon ; personne ne gagne d'accès. Le prof les
-- publie une par une dans l'éditeur (décision de David, 2026-12-09). Aucune donnée d'élève.
--
-- ── ADDITIVE ET REJOUABLE ───────────────────────────────────────────────────
-- Insertion seule. Identifiants fixes et « on conflict (id) do nothing » : rejouée,
-- elle n'ajoute rien et n'écrase jamais une construction que le prof a retouchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- ⚠️ Supprime ces constructions, même publiées ou retouchées depuis par le prof.
-- delete from public.constructions where id in (
--   '4bba7f7d-4686-4621-b46c-3564a6c5b531',
--   '6d4d2b3d-22d1-4940-a05c-290a87d7825f',
--   'ae175c26-e5e0-447e-965a-eef3e98f98db',
--   '6d07626f-67fa-4618-b8a2-f589a2084efd',
--   '256db0d4-7c34-4c69-99f7-2c2956ac8a21',
--   'c91893ae-6f23-454d-a945-c58da29aff3d',
--   '06c45311-bf7f-4e58-9d36-b43fc11049c7',
--   '1a791b3d-a984-4bef-a4a9-e3f8e29abc5f',
--   'db7ad6cc-83fa-448d-b87a-36f4d6d4133a',
--   '3c118b05-6ea1-442f-bb3f-dfc40a19324c',
--   'a57ebd52-501f-46b0-8c85-944cc3b3de22',
--   '260f44db-fc9f-4450-9d2b-ed6a8c0fc45f',
--   'b31a7631-f7eb-4826-924d-7215e5670a33',
--   'f483023a-61f2-44a1-a536-c0707da561e0',
--   'a567c282-cc76-4e23-a164-a95bca99cb97',
--   'f48b6417-ae44-419e-9714-37f485106fe0',
--   'e2c2f66c-695a-49a6-a8ae-55b27a018ef7',
--   '6296e855-aa7d-49bd-b8ee-413ccfbaaab0',
--   '4fb7ae5c-770c-4c1a-8e0d-bb6cca28328b',
--   '5db9823c-b1cb-419c-a460-081974a98e65',
--   '604633bf-8a22-4d1e-a03b-145e7018c6a4',
--   '4472e248-9617-4e70-8c9b-cb6a2663f7d3',
--   '2fb791a3-8b63-4dc3-ab30-9b53e90bfa10',
--   '232afba3-a271-436b-a847-85d234163418',
--   'a7f5aad2-5d8c-417f-8791-53b738cdf08c'
-- );
-- ============================================================================

insert into public.constructions
	(id, title, description, format, dsl_script, script, is_public, grade, group_label, rank)
values
	('4bba7f7d-4686-4621-b46c-3564a6c5b531', 'Milieu d’un segment à la règle graduée',
		'On mesure le segment avec la règle graduée, on divise sa longueur par 2 et on place le milieu à cette distance d’une extrémité.',
		'dsl', $dsl$# Milieu d’un segment à la règle graduée
@instruction("On veut placer le milieu I du segment [AB] avec la règle graduée.")
@pause(1000)
A = point(-3.6, -2)
B = point(3.6, 1)
segment(A, B)
@pause(1000)
@instruction("1. On mesure le segment [AB] avec la règle, on calcule la moitié de sa longueur, puis on place I à cette distance de A.")
I = milieu(A, B) @mesure +marqueurs
@pause(1000)
@instruction("I est le milieu du segment [AB] : il est sur le segment, à la même distance de A et de B.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, 'CE2', 'Milieu', 10),
	('6d4d2b3d-22d1-4940-a05c-290a87d7825f', 'Cercle de centre O passant par A',
		'On écarte le compas du centre jusqu’au point donné, puis on trace le cercle sans changer l’écartement : ce point est sur le cercle.',
		'dsl', $dsl$# Cercle de centre O passant par A
@instruction("On veut tracer le cercle de centre O qui passe par le point A.")
@pause(1000)
O = point(0, -0.5)
A = point(2.4, 1.3)
@pause(1000)
@instruction("1. On pique la pointe du compas sur le centre O et on écarte le compas jusqu’au point A.")
# Arc de 1° posé sur A : le compas s’ouvre de O jusqu’à A
arc(O, rayon=3, debut=36.37, fin=37.37)
@pause(1000)
@instruction("2. Sans changer l’écartement, on fait tourner le compas autour de O : la mine trace le cercle.")
c = cercle(O, passant=A)
@pause(1000)
@instruction("3. Le segment [OA] est un rayon du cercle : ici OA = 3 cm.")
segment(O, A, trait="tirets")
@pause(1000)
@instruction("Tous les points du cercle sont à 3 cm du centre O.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, 'CM1', 'Cercle', 20),
	('ae175c26-e5e0-447e-965a-eef3e98f98db', 'Perpendiculaire à l’équerre',
		'On trace la perpendiculaire à une droite passant par un point, en faisant glisser l’équerre le long de la droite, puis on code l’angle droit.',
		'dsl', $dsl$# Perpendiculaire à l’équerre
@instruction("On veut tracer la droite perpendiculaire à la droite (d) qui passe par le point M.")
@pause(1000)
U = point(-6, -2.5, visible=faux)
V = point(6, -0.5, visible=faux)
d = droite(U, V)
M = point(-1, 3)
@pause(1000)
@instruction("1. On pose un côté de l’angle droit de l’équerre sur (d), on la fait glisser jusqu’à M, puis on trace le long de l’autre côté.")
d' = perpendiculaire(M, d) @equerre
@pause(1000)
@instruction("2. Les deux droites se coupent en H : elles forment un angle droit, on le code.")
H = intersection(d', d)
angle(V, H, M, marque="carre")
@pause(1000)
@instruction("La droite (d′) passe par M et elle est perpendiculaire à (d).")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, 'CM1', 'Perpendiculaire', 30),
	('6d07626f-67fa-4618-b8a2-f589a2084efd', 'Carré de côté donné',
		'On construit un carré à partir d’un côté : l’équerre donne les angles droits, le compas reporte la longueur du côté.',
		'dsl', $dsl$# Carré de côté donné
@instruction("On veut construire un carré ABCD de 4 cm de côté.")
@pause(1000)
@instruction("Un carré a quatre angles droits et quatre côtés de même longueur.")
@pause(1500)
@instruction("1. On trace un côté [AB] de 4 cm.")
A = point(-2, -2.5)
B = point(2, -2.5)
segment(A, B)
@pause(1000)
@instruction("2. Avec l’équerre, on trace la droite perpendiculaire à (AB) qui passe par A.")
E = point(6, -2.5, visible=faux)
p = perpendiculaire(A, B, E) @equerre
@pause(500)
@instruction("3. On prend au compas l’écartement AB, puis on le reporte sur cette droite, à partir de A : on obtient D.")
# Arc de 1° posé sur B : le compas s’ouvre de A jusqu’à B
arc(A, rayon=4, debut=-0.5, fin=0.5)
arc(A, rayon=4, debut=80, fin=100)
D = point(-2, 1.5)
@pause(1000)
@instruction("4. On recommence en B : perpendiculaire à (AB) passant par B, puis report de la même longueur. On obtient C.")
F = point(-6, -2.5, visible=faux)
q = perpendiculaire(B, A, F) @equerre
arc(B, rayon=4, debut=80, fin=100)
C = point(2, 1.5)
@pause(1000)
@instruction("5. On trace les côtés [AD], [BC] et [DC], puis on efface les traits de construction.")
segment(A, D)
segment(B, C)
segment(D, C)
masque(p)
masque(q)
@pause(1000)
@instruction("On code les quatre angles droits et les quatre côtés égaux : ABCD est un carré.")
angle(B, A, D, marque="carre")
angle(C, B, A, marque="carre")
angle(D, C, B, marque="carre")
angle(A, D, C, marque="carre")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, 'CM1', 'Carré', 40),
	('256db0d4-7c34-4c69-99f7-2c2956ac8a21', 'Rectangle de dimensions données',
		'On construit un rectangle de longueur et de largeur données : l’équerre donne les angles droits, la règle graduée les longueurs.',
		'dsl', $dsl$# Rectangle de dimensions données
@instruction("On veut construire un rectangle ABCD de longueur 6 cm et de largeur 3,5 cm.")
@pause(1000)
@instruction("Un rectangle a quatre angles droits ; ses côtés opposés ont la même longueur.")
@pause(1500)
@instruction("1. On trace la longueur [AB] : 6 cm.")
A = point(-3, -2)
B = point(3, -2)
segment(A, B)
@pause(1000)
@instruction("2. Avec l’équerre, on trace la droite perpendiculaire à (AB) qui passe par A.")
E = point(6.5, -2, visible=faux)
p = perpendiculaire(A, B, E) @equerre
@pause(500)
@instruction("3. On pose la règle graduée sur cette droite, le 0 en A, et on trace la largeur [AD] : 3,5 cm.")
D = point(-3, 1.5, visible=faux)
segment(A, D)
montre(D)
@pause(1000)
@instruction("4. Même chose en B : perpendiculaire à (AB) passant par B, puis la largeur [BC] de 3,5 cm.")
F = point(-6.5, -2, visible=faux)
q = perpendiculaire(B, A, F) @equerre
C = point(3, 1.5, visible=faux)
segment(B, C)
montre(C)
@pause(1000)
@instruction("5. On trace le côté [DC], puis on efface les traits de construction.")
segment(D, C)
masque(p)
masque(q)
@pause(1000)
@instruction("On code les angles droits : ABCD est un rectangle de 6 cm sur 3,5 cm.")
angle(B, A, D, marque="carre")
angle(C, B, A, marque="carre")
angle(D, C, B, marque="carre")
angle(A, D, C, marque="carre")
marque_segment(A, B)
marque_segment(D, C)
marque_segment(B, C, traits=2)
marque_segment(A, D, traits=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, 'CM1', 'Rectangle', 50),
	('c91893ae-6f23-454d-a945-c58da29aff3d', 'Parallèle à l’équerre (en faisant glisser)',
		'On trace la parallèle à une droite passant par un point, en faisant glisser l’équerre le long d’une règle.',
		'dsl', $dsl$# Parallèle à l’équerre, en faisant glisser
@instruction("On veut tracer la droite parallèle à la droite (d) qui passe par le point M.")
@pause(1000)
U = point(-6, -3, visible=faux)
V = point(6, -1, visible=faux)
d = droite(U, V)
M = point(-1.5, 2.5)
@pause(1000)
@instruction("1. On pose l’équerre sur (d), on place la règle contre l’équerre, puis on fait glisser l’équerre le long de la règle jusqu’à M. On trace le long de l’équerre.")
d' = parallele(M, d) @equerre @epure
@pause(1000)
@instruction("La droite (d′) passe par M et elle est parallèle à (d) : les deux droites ne se coupent jamais.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Parallèle', 60),
	('06c45311-bf7f-4e58-9d36-b43fc11049c7', 'Parallèle par deux perpendiculaires, à l’équerre',
		'Deux droites perpendiculaires à une même droite sont parallèles : on trace deux perpendiculaires successives à l’équerre.',
		'dsl', $dsl$# Parallèle par deux perpendiculaires, à l’équerre
@instruction("On veut tracer la droite parallèle à la droite (d) qui passe par le point M, avec deux perpendiculaires.")
@pause(1000)
U = point(-6, -3, visible=faux)
V = point(6, -1.5, visible=faux)
d = droite(U, V)
M = point(0.5, 2.5)
@pause(1000)
@instruction("Si deux droites sont perpendiculaires à une même droite, alors elles sont parallèles entre elles.")
@pause(2500)
@instruction("1. À l’équerre, on trace une droite (e) perpendiculaire à (d) qui passe par M. 2. À l’équerre, on trace la perpendiculaire à (e) qui passe par M.")
d' = parallele(M, d) @equerre @double_perpendiculaire +marqueurs
@pause(1000)
@instruction("(d) et (d′) sont toutes deux perpendiculaires à (e) : elles sont parallèles.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Parallèle', 70),
	('1a791b3d-a984-4bef-a4a9-e3f8e29abc5f', 'Médiatrice à la règle graduée et à l’équerre',
		'On place le milieu du segment avec la règle graduée, puis on trace la perpendiculaire au segment en ce milieu avec l’équerre.',
		'dsl', $dsl$# Médiatrice à la règle graduée et à l’équerre
@instruction("On veut tracer la médiatrice du segment [AB] avec la règle graduée et l’équerre.")
@pause(1000)
A = point(-2.4, 0.2)
B = point(2.4, -1.2)
segment(A, B)
@pause(1000)
@instruction("La médiatrice d’un segment est la droite perpendiculaire à ce segment qui passe par son milieu.")
@pause(2500)
@instruction("1. À la règle graduée, on place le milieu I de [AB]. 2. À l’équerre, on trace la perpendiculaire à (AB) qui passe par I.")
d = mediatrice(A, B) @mesure +marqueurs
@pause(1000)
@instruction("La droite (d) est la médiatrice de [AB] : elle passe par le milieu de [AB] et elle lui est perpendiculaire.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Médiatrice', 80),
	('db7ad6cc-83fa-448d-b87a-36f4d6d4133a', 'Médiatrice au compas (arcs égaux)',
		'Sans rien mesurer, on trace des arcs de même rayon centrés sur les deux extrémités du segment ; la règle relie leurs points de croisement.',
		'dsl', $dsl$# Médiatrice au compas (arcs égaux)
@instruction("On veut tracer la médiatrice du segment [AB] au compas, sans rien mesurer.")
@pause(1000)
A = point(-2.5, -1.5)
B = point(2.5, 0)
segment(A, B)
@pause(1000)
@instruction("Les points de la médiatrice sont à la même distance de A et de B.")
@pause(2000)
@instruction("1. On ouvre le compas un peu plus que la moitié de AB et on trace deux arcs de centre A, de part et d’autre de [AB]. 2. Même écartement, on trace deux arcs de centre B. 3. La règle passe par les deux points où les arcs se croisent.")
d = mediatrice(A, B) @euclide +arcs
@pause(1000)
@instruction("La droite (d) est la médiatrice de [AB].")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Médiatrice', 90),
	('3c118b05-6ea1-442f-bb3f-dfc40a19324c', 'Bissectrice au rapporteur',
		'On mesure l’angle avec le rapporteur, on prend la moitié de sa mesure, puis on trace la bissectrice à la règle.',
		'dsl', $dsl$# Bissectrice au rapporteur
@instruction("On veut tracer la bissectrice de l’angle AOB avec le rapporteur.")
@pause(1000)
O = point(-4, -2.5)
A = point(3, -2.5)
B = point(-1.95, 3.14)
demidroite(O, A)
demidroite(O, B)
@pause(1000)
@instruction("La bissectrice d’un angle est la demi-droite qui le partage en deux angles de même mesure.")
@pause(2500)
@instruction("1. On mesure l’angle AOB avec le rapporteur. 2. On calcule la moitié de sa mesure et on marque un repère. 3. À la règle, on trace la demi-droite qui part de O et passe par ce repère.")
d = bissectrice(A, O, B) @mesure +marqueurs
@pause(500)
@instruction("La bissectrice est la demi-droite d’origine O : on efface ce qui dépasse derrière O.")
_u = point(O, longueur=4, direction=A, visible=faux)
_v = point(O, longueur=4, direction=B, visible=faux)
_w = milieu(_u, _v, visible=faux)
masque(d)
d = demidroite(O, _w)
@pause(1000)
@instruction("Les deux angles codés ont la même mesure : (d) est la bissectrice de l’angle AOB.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Bissectrice', 100),
	('a57ebd52-501f-46b0-8c85-944cc3b3de22', 'Triangle équilatéral au compas',
		'À partir d’un côté, deux arcs de même rayon centrés sur ses extrémités donnent le troisième sommet : les trois côtés sont égaux.',
		'dsl', $dsl$# Triangle équilatéral au compas
@instruction("On veut construire un triangle équilatéral ABC à partir du côté [AB].")
@pause(1000)
A = point(-2.5, -2.5)
B = point(2.5, -2.5)
segment(A, B)
@pause(1000)
@instruction("Un triangle équilatéral a ses trois côtés de même longueur : AC = BC = AB.")
@pause(2000)
@instruction("1. On prend au compas l’écartement AB. 2. On trace un arc de centre A, puis un arc de centre B avec le même écartement. 3. Les arcs se coupent en C : on trace [AC] et [BC].")
t = triangle_equilateral(A, B) @euclide +arcs
C = sommet(t, 3)
@pause(1000)
@instruction("On code les trois côtés égaux : ABC est équilatéral.")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Triangles', 110),
	('260f44db-fc9f-4450-9d2b-ed6a8c0fc45f', 'Symétrique d’un point au compas',
		'On construit le symétrique d’un point par rapport à une droite avec deux arcs centrés sur l’axe ; l’axe est alors la médiatrice du segment qui les joint.',
		'dsl', $dsl$# Symétrique d’un point au compas
@instruction("On veut construire le symétrique M′ du point M par rapport à la droite (d), au compas.")
@pause(1000)
U = point(-6, -3.5, visible=faux)
V = point(6, 2.5, visible=faux)
d = droite(U, V)
M = point(-2, 3)
@pause(1000)
@instruction("1. On place deux points N et P sur la droite (d).")
N = point(3, 1)
@pause(500)
P = point(-3, -2)
@pause(1000)
@instruction("2. Pointe du compas en N, on prend l’écartement NM, puis on trace un arc de l’autre côté de (d).")
arc(N, rayon=5.385, debut=157.7, fin=158.7)
arc(N, rayon=5.385, debut=240, fin=270)
@pause(1000)
@instruction("3. Pointe du compas en P, on prend l’écartement PM, puis on trace un arc qui coupe le premier.")
arc(P, rayon=5.099, debut=78.2, fin=79.2)
arc(P, rayon=5.099, debut=-40, fin=-10)
@pause(1000)
@instruction("4. Les deux arcs se coupent au point M′ : c’est le symétrique de M par rapport à (d).")
_m = symetrie(M, axe=d)
texte(_m, "M′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("Vérification : (d) est la médiatrice du segment [MM′].")
segment(M, _m, trait="tirets")
_h = intersection(d, droite(M, _m, visible=faux), visible=faux)
angle(V, _h, M, marque="carre")
marque_segment(M, _h, traits=2)
marque_segment(_h, _m, traits=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Symétrie axiale', 120),
	('b31a7631-f7eb-4826-924d-7215e5670a33', 'Perpendiculaire au compas (arcs égaux)',
		'Au compas et à la règle, sans équerre : des arcs de même rayon donnent un second point de la perpendiculaire.',
		'dsl', $dsl$# Perpendiculaire au compas (arcs égaux)
@instruction("On veut tracer, au compas, la droite perpendiculaire à (d) qui passe par le point M.")
@pause(1000)
A = point(-5, -0.5)
B = point(5, 0.5)
d = droite(A, B)
M = point(-1, 2.5)
@pause(1000)
@instruction("1. Pointe en M, on prend l’écartement MA et on trace un arc qui recoupe (d) en un second point. 2. Avec le même écartement, on trace deux arcs centrés sur ces deux points de (d). 3. On trace la droite qui passe par M et par le point où ces arcs se croisent.")
d' = perpendiculaire(M, A, B) @euclide @arcs_egaux +arcs
@pause(1000)
@instruction("Les deux droites se coupent en H en formant un angle droit.")
H = intersection(d', d)
angle(B, H, M, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Perpendiculaire', 130),
	('f483023a-61f2-44a1-a536-c0707da561e0', 'Perpendiculaire au compas (rayon libre)',
		'Au compas et à la règle, avec un écartement choisi librement : deux points de la droite à égale distance du point donnent la perpendiculaire.',
		'dsl', $dsl$# Perpendiculaire au compas (rayon libre)
@instruction("On veut tracer, au compas, la droite perpendiculaire à (d) qui passe par le point M.")
@pause(1000)
U = point(-6, -0.5, visible=faux)
V = point(6, 0.5, visible=faux)
d = droite(U, V)
M = point(0.5, 2.5)
@pause(1000)
@instruction("1. Pointe en M, avec un écartement au choix, on trace deux arcs qui coupent (d) en deux points. 2. Avec un même écartement, on trace deux arcs centrés sur ces deux points, qui se croisent de l’autre côté de (d). 3. On trace la droite qui passe par M et par ce point.")
d' = perpendiculaire(M, d) @euclide +arcs
@pause(1000)
@instruction("Les deux droites se coupent en H en formant un angle droit.")
H = intersection(d', d)
angle(V, H, M, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Perpendiculaire', 140),
	('a567c282-cc76-4e23-a164-a95bca99cb97', 'Parallèle par deux perpendiculaires, au compas',
		'On trace deux perpendiculaires successives au compas : deux droites perpendiculaires à une même droite sont parallèles.',
		'dsl', $dsl$# Parallèle par deux perpendiculaires, au compas
@instruction("On veut tracer, au compas, la droite parallèle à (d) qui passe par le point M.")
@pause(1000)
U = point(-6, -1.5, visible=faux)
V = point(6, -0.5, visible=faux)
d = droite(U, V)
M = point(0, 1.5)
@pause(1000)
@instruction("Si deux droites sont perpendiculaires à une même droite, alors elles sont parallèles entre elles.")
@pause(2500)
@instruction("1. Au compas, on trace une droite (e) perpendiculaire à (d) qui passe par M. 2. Au compas, on trace la perpendiculaire à (e) qui passe par M.")
d' = parallele(M, d) @euclide @double_perpendiculaire +arcs
@pause(1000)
@instruction("(d) et (d′) sont toutes deux perpendiculaires à (e) : elles sont parallèles.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Parallèle', 150),
	('f48b6417-ae44-419e-9714-37f485106fe0', 'Parallèle au compas (parallélogramme)',
		'On reporte deux longueurs au compas pour construire un parallélogramme : ses côtés opposés sont parallèles.',
		'dsl', $dsl$# Parallèle au compas (parallélogramme)
@instruction("On veut tracer, au compas, la droite parallèle à (AB) qui passe par le point M.")
@pause(1000)
A = point(-4, -2.5)
B = point(1, -1.5)
d = droite(A, B)
M = point(-2.5, 1.5)
@pause(1000)
@instruction("Idée : on construit le point Q tel que ABQM soit un parallélogramme ; ses côtés opposés (MQ) et (AB) sont parallèles.")
@pause(3000)
@instruction("1. On reporte au compas la longueur AB à partir de M. 2. On reporte la longueur AM à partir de B. 3. Les arcs se coupent en Q : on trace la droite (MQ).")
d' = parallele(M, A, B) @euclide +arcs
@pause(1000)
@instruction("(d′) passe par M et elle est parallèle à (d).")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Parallèle', 160),
	('e2c2f66c-695a-49a6-a8ae-55b27a018ef7', 'Médiatrice au compas (cercles de rayon AB)',
		'Au compas, avec un écartement égal à la longueur du segment : les arcs centrés sur ses extrémités se croisent sur la médiatrice.',
		'dsl', $dsl$# Médiatrice au compas (cercles de rayon AB)
@instruction("On veut tracer la médiatrice du segment [AB] au compas, avec un écartement égal à AB.")
@pause(1000)
A = point(-2.4, -0.3)
B = point(2.4, -1.7)
segment(A, B)
@pause(1000)
@instruction("Les points de la médiatrice sont à la même distance de A et de B.")
@pause(2000)
@instruction("1. On prend au compas l’écartement AB. 2. On trace deux arcs de centre A, puis deux arcs de centre B, de part et d’autre de [AB]. 3. La règle passe par les deux points où les arcs se croisent.")
d = mediatrice(A, B) @euclide @cercles_rayon_ab +arcs
@pause(1000)
@instruction("La droite (d) est la médiatrice de [AB] : elle est perpendiculaire à [AB] en son milieu.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Médiatrice', 170),
	('6296e855-aa7d-49bd-b8ee-413ccfbaaab0', 'Bissectrice au compas (arcs égaux)',
		'Au compas, un arc centré sur le sommet coupe les côtés ; deux arcs de même rayon centrés sur ces points se croisent sur la bissectrice.',
		'dsl', $dsl$# Bissectrice au compas (arcs égaux)
@instruction("On veut tracer la bissectrice de l’angle AOB au compas.")
@pause(1000)
O = point(-4, -2.5)
A = point(3, -2.5)
B = point(-0.56, 3.01)
demidroite(O, A)
demidroite(O, B)
@pause(1000)
@instruction("1. Pointe en O, on trace un arc qui coupe les deux côtés de l’angle. 2. Avec un même écartement, on trace deux arcs centrés sur ces deux points : ils se croisent. 3. On trace la demi-droite qui part de O et passe par ce croisement.")
d = bissectrice(A, O, B) @euclide +arcs
@pause(500)
@instruction("La bissectrice est la demi-droite d’origine O : on efface ce qui dépasse derrière O.")
_u = point(O, longueur=4, direction=A, visible=faux)
_v = point(O, longueur=4, direction=B, visible=faux)
_w = milieu(_u, _v, visible=faux)
masque(d)
d = demidroite(O, _w)
@pause(1000)
@instruction("(d) partage l’angle AOB en deux angles de même mesure.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Bissectrice', 180),
	('4fb7ae5c-770c-4c1a-8e0d-bb6cca28328b', 'Bissectrice au compas (arc et milieu)',
		'Un arc centré sur le sommet coupe les côtés en deux points ; la bissectrice passe par le milieu du segment qui les joint.',
		'dsl', $dsl$# Bissectrice au compas (arc et milieu)
@instruction("On veut tracer la bissectrice de l’angle AOB au compas et à la règle.")
@pause(1000)
O = point(-4, -2.5)
A = point(3, -2.5)
B = point(-1.15, 3.34)
demidroite(O, A)
demidroite(O, B)
@pause(1000)
@instruction("1. Pointe en O, on trace un arc qui coupe les deux côtés de l’angle. 2. On place le milieu du segment qui joint ces deux points. 3. On trace la demi-droite qui part de O et passe par ce milieu.")
d = bissectrice(A, O, B) @euclide @arc_milieu +arcs
@pause(500)
@instruction("La bissectrice est la demi-droite d’origine O : on efface ce qui dépasse derrière O.")
_u = point(O, longueur=4, direction=A, visible=faux)
_v = point(O, longueur=4, direction=B, visible=faux)
_w = milieu(_u, _v, visible=faux)
masque(d)
d = demidroite(O, _w)
@pause(1000)
@instruction("(d) partage l’angle AOB en deux angles de même mesure.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Bissectrice', 190),
	('5db9823c-b1cb-419c-a460-081974a98e65', 'Reporter un angle au compas',
		'On reproduit un angle sans rapporteur : le compas reporte le même arc au nouveau sommet, puis l’écartement entre les deux côtés.',
		'dsl', $dsl$# Reporter un angle au compas
@instruction("On veut reproduire l’angle AOB à partir de la demi-droite [EF), au compas, sans rapporteur.")
@pause(1000)
O = point(-6, -2.5)
A = point(-2, -2.5)
B = point(-3, 0.84)
demidroite(O, A)
demidroite(O, B)
al = angle(A, O, B)
@pause(500)
E = point(0.5, -2.5)
F = point(6, -2.5)
demidroite(E, F)
@pause(1000)
@instruction("1. Pointe en O, on trace un arc qui coupe les deux côtés de l’angle. 2. Même écartement, pointe en E, on trace un arc qui coupe [EF). 3. On reporte l’écartement entre les deux points du premier arc. 4. On trace le second côté.")
be = transporte(al, E, F) @euclide +arcs
G = cote(be, 2)
demidroite(E, G)
@pause(1000)
@instruction("L’angle FEG a la même mesure que l’angle AOB.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Angle', 200),
	('604633bf-8a22-4d1e-a03b-145e7018c6a4', 'Symétrique d’un point par rapport à un point',
		'Le symétrique de M par rapport à O est sur la demi-droite [MO), à la même distance de O que M : la règle et le compas suffisent.',
		'dsl', $dsl$# Symétrique d’un point par rapport à un point
@instruction("On veut construire le symétrique M′ du point M par rapport au point O.")
@pause(1000)
M = point(-4, 2)
O = point(0.5, 0)
@pause(1000)
@instruction("M′ est sur la demi-droite [MO), de l’autre côté de O, et O est le milieu du segment [MM′].")
@pause(2500)
@instruction("1. On trace la demi-droite [MO).")
demidroite(M, O)
@pause(1000)
@instruction("2. Pointe du compas en O, on prend l’écartement OM.")
# Arc de 1° posé sur M : le compas s’ouvre de O jusqu’à M
arc(O, rayon=4.924, debut=155.5, fin=156.5)
@pause(1000)
@instruction("3. On reporte cet écartement de l’autre côté de O : l’arc coupe la demi-droite en M′.")
arc(O, rayon=4.924, debut=-38, fin=-10)
_m = symetrie(M, centre=O)
texte(_m, "M′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("On code les longueurs égales : OM = OM′, O est le milieu de [MM′].")
marque_segment(M, O)
marque_segment(O, _m)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Symétrie centrale', 210),
	('4472e248-9617-4e70-8c9b-cb6a2663f7d3', 'Hauteur d’un triangle (dont la hauteur extérieure)',
		'On trace à l’équerre la perpendiculaire à un côté passant par le sommet opposé ; quand le pied tombe en dehors du côté, on prolonge ce côté.',
		'dsl', $dsl$# Hauteurs d’un triangle
@instruction("On veut tracer deux hauteurs du triangle ABC à l’équerre. Ici, l’angle en B est obtus.")
@pause(1000)
A = point(-6, -3)
B = point(-2.5, -0.5)
C = point(5, -3)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Une hauteur passe par un sommet et elle est perpendiculaire au côté opposé.")
@pause(2000)
@instruction("1. Hauteur issue de B : à l’équerre, on trace la perpendiculaire à (AC) qui passe par B.")
h = perpendiculaire(B, A, C) @equerre
H = intersection(h, droite(A, C, visible=faux))
@pause(500)
@instruction("Son pied H est sur le côté [AC]. On repasse la hauteur [BH] en couleur.")
segment(B, H, couleur="rouge", epaisseur=2)
masque(h)
angle(C, H, B, marque="carre")
@pause(1500)
@instruction("2. Hauteur issue de A : son pied ne tombera pas sur le côté [BC]. On prolonge d’abord [BC] en pointillés, au-delà de B.")
X = point(-6.25, 0.75, visible=faux)
segment(B, X, trait="pointilles")
@pause(1000)
@instruction("3. À l’équerre, on trace la perpendiculaire à (BC) qui passe par A.")
k = perpendiculaire(A, B, C) @equerre
K = intersection(k, droite(B, C, visible=faux))
@pause(500)
@instruction("Son pied K est sur le prolongement de [BC] : la hauteur [AK] est à l’extérieur du triangle.")
segment(A, K, couleur="rouge", epaisseur=2)
masque(k)
angle(B, K, A, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Triangle', 220),
	('2fb791a3-8b63-4dc3-ab30-9b53e90bfa10', 'Médiane d’un triangle',
		'On place à la règle graduée le milieu d’un côté, puis on le relie au sommet opposé : ce segment est une médiane.',
		'dsl', $dsl$# Médiane d’un triangle
@instruction("On veut tracer la médiane issue de A du triangle ABC.")
@pause(1000)
A = point(-1.5, 3.5)
B = point(-4, -3)
C = point(3.2, 0)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Une médiane joint un sommet au milieu du côté opposé.")
@pause(2000)
@instruction("1. À la règle graduée, on place le milieu I du côté [BC], opposé au sommet A.")
I = milieu(B, C) @mesure +marqueurs
@pause(1000)
@instruction("2. On trace le segment [AI] : c’est la médiane issue de A.")
segment(A, I, couleur="rouge", epaisseur=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Triangle', 230),
	('232afba3-a271-436b-a847-85d234163418', 'Cercle circonscrit à un triangle',
		'Les médiatrices de deux côtés, tracées au compas, se coupent au centre du cercle qui passe par les trois sommets.',
		'dsl', $dsl$# Cercle circonscrit à un triangle
@instruction("On veut tracer le cercle qui passe par les trois sommets du triangle ABC.")
@pause(1000)
A = point(-4, -2.5)
B = point(3, -3)
C = point(0.5, 2.5)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Le centre de ce cercle est à la même distance de A, de B et de C : il est sur les médiatrices des côtés.")
@pause(3000)
@instruction("1. Au compas, on trace la médiatrice de [AB], puis celle de [BC]. 2. Elles se coupent en O. 3. Pointe en O, écartement OA, on trace le cercle.")
c = cercle_circonscrit(A, B, C) @euclide +arcs
O = centre(c)
@pause(1000)
@instruction("Le cercle de centre O passe par A, B et C : c’est le cercle circonscrit au triangle ABC.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Cercle', 240),
	('a7f5aad2-5d8c-417f-8791-53b738cdf08c', 'Retrouver le centre d’un cercle',
		'Le centre d’un cercle est sur la médiatrice de chaque corde : deux médiatrices tracées au compas se coupent au centre.',
		'dsl', $dsl$# Retrouver le centre d’un cercle
@instruction("On a tracé un cercle, mais on ne connaît pas son centre. On veut le retrouver.")
@pause(1000)
_o = point(0, -0.5, visible=faux)
c = cercle(_o, rayon=4, visible=faux)
montre(c)
@pause(1000)
@instruction("1. On place trois points A, B et C sur le cercle.")
A = point(-3.2, -2.9)
@pause(300)
B = point(-2.4, 2.7)
@pause(300)
C = point(3.2, 1.9)
@pause(1000)
@instruction("2. On trace les cordes [AB] et [BC].")
segment(A, B)
segment(B, C)
@pause(1000)
@instruction("3. Le centre est à la même distance de A et de B : il est sur la médiatrice (d) de [AB]. On la trace au compas.")
d = mediatrice(A, B) @euclide +arcs
@pause(1000)
@instruction("4. De même, le centre est sur la médiatrice (d′) de [BC]. On la trace au compas.")
d' = mediatrice(B, C) @euclide +arcs
@pause(1000)
@instruction("5. Les deux médiatrices se coupent au centre O du cercle.")
O = intersection(d, d')
@pause(1000)
@instruction("Vérification : pointe du compas en O, écartement OA, la mine repasse sur le cercle.")
cercle(O, passant=A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Cercle', 250)
on conflict (id) do nothing;
