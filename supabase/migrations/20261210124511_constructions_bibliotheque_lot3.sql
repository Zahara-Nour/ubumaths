-- ============================================================================
-- Bibliothèque de constructions : 27 constructions classiques, EN BROUILLON
-- ============================================================================
-- Chantier constructions-bibliotheque, lot 3 : les constructions du programme de 6e
-- à 3e (journal docs/wip/constructions-bibliotheque-progress.md § 12).
--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/classiques-lot3.ts — ne pas éditer à la main.
--
-- Aucun geste neuf : les scripts n’utilisent que des chorégraphies déjà en prod
-- (lots 1 et 2).
--
-- Rang, niveau, titre :
--    59 6   « Distance d’un point à une droite »
--    92 6   « Milieu d’un segment au compas »
--   125 6   « Symétrique d’un triangle par rapport à une droite »
--   162 5   « Parallélogramme par ses diagonales »
--   164 5   « Losange par un côté et une diagonale »
--   166 5   « Losange par ses deux diagonales »
--   201 5   « Somme de deux angles au compas »
--   203 5   « Angles de 60°, 30°, 90° et 45° sans rapporteur »
--   207 5   « Hexagone régulier inscrit dans un cercle »
--   208 5   « Carré inscrit dans un cercle »
--   209 5   « Pentagone régulier à la règle et au compas »
--   225 5   « Orthocentre d’un triangle »
--   235 5   « Centre de gravité d’un triangle »
--   300 4   « Rectangle sans équerre »
--   310 4   « Segment de longueur √5 cm (Pythagore) »
--   320 4   « Triangle rectangle inscrit dans un demi-cercle »
--   330 4   « Cercle inscrit dans un triangle »
--   340 4   « Tangente à un cercle en un point »
--   350 4   « Tangentes à un cercle depuis un point extérieur »
--   405 3   « Image d’un point par une translation »
--   410 3   « Somme de deux vecteurs »
--   420 3   « Agrandissement d’un triangle (homothétie) »
--   430 3   « Partager un segment en parts égales (Thalès) »
--   440 3   « Placer un point qui partage un segment dans un rapport donné »
--   450 3   « Quatrième proportionnelle »
--   460 3   « Octogone régulier »
--   470 3   « Dodécagone régulier et triangle équilatéral à partir de l’hexagone »
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change. Les lignes sont des BROUILLONS (is_public = false) : lues
-- par le prof seul, comme tout brouillon ; personne ne gagne d'accès. Aucune donnée d'élève.
--
-- ── ADDITIVE ET REJOUABLE ───────────────────────────────────────────────────
-- Insertion seule. Identifiants fixes et « on conflict (id) do nothing » : rejouée,
-- elle n'ajoute rien et n'écrase jamais une construction que le prof a retouchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- ⚠️ Supprime ces constructions, même publiées ou retouchées depuis par le prof.
-- delete from public.constructions where id in (
--   '112ea073-d594-45d8-a9c0-c79ff0b097ac',
--   '079a88c2-a7b9-4339-975e-c6c8f50ee9e0',
--   'e695e12f-c4d4-4ee5-ba32-b4b7c70a7ecd',
--   '9b5a83d9-ba06-491d-b8bf-1fe14b01a44c',
--   '8d6fde56-b369-41d1-8f2a-b1567f60f0a8',
--   '906a6a31-8296-40d7-bf1c-e3fa82c1bac6',
--   '7d839705-4140-41e0-8413-adbb40b1fe68',
--   '9f41a264-08a5-4744-ba1c-9baea9c40d4b',
--   'e45bb5d5-bfc8-4a20-97e1-157ad5b05ea9',
--   '143c1c3d-8066-416a-a1c2-e3be601d75c5',
--   '4de69f13-9120-4dcb-89ea-5d6664ee9cdb',
--   '1243357e-b83b-469b-b477-439b36b42d15',
--   '8ac7ada9-c5f6-481b-aaea-2f23493f7fef',
--   '30e1deb6-a3d4-40f2-9c24-fcfbad95c1c3',
--   '464e3a1f-f407-4421-ac39-b4fae52c5aca',
--   '6a0cf0c8-95cc-419f-998a-0a8803d4a0c5',
--   '03848c69-e774-4628-b4e7-fa7681eb9088',
--   '1c3fd305-4478-453d-bef8-779643a57a9a',
--   '2a958320-f195-44cf-bd76-cad2dc52a5dc',
--   '7c2e2294-0204-45c9-9d09-302400e50a06',
--   'a10abb91-e1ae-4d84-b007-cb783b5b3cd2',
--   '5a543f63-7a6a-4c42-adb5-20a36a5cd92d',
--   '9bf5411e-44e3-4484-9f69-f2a5605db85d',
--   'a25c2e41-ad57-485a-9ee8-5583a2f5095b',
--   '58691140-de2f-4484-8e4f-00e1f40ca559',
--   '8efbfb66-2be3-493b-ad36-4eb440184a08',
--   '2380e2cc-ea59-4a80-bf07-db38f084f578'
-- );
-- ============================================================================

insert into public.constructions
	(id, title, description, format, dsl_script, script, is_public, grade, group_label, rank)
values
	('112ea073-d594-45d8-a9c0-c79ff0b097ac', 'Distance d’un point à une droite',
		'On trace à l’équerre la perpendiculaire à la droite qui passe par le point, puis on mesure la longueur entre le point et le pied de cette perpendiculaire.',
		'dsl', $dsl$# Distance d’un point à une droite
@instruction("On veut mesurer la distance du point M à la droite (d).")
@pause(1000)
U = point(-6, -2.5, visible=faux)
V = point(6, -0.5, visible=faux)
d = droite(U, V)
M = point(-1.4932, 1.2926)
@pause(1000)
@instruction("La distance de M à (d) est la longueur MH, où H est le pied de la perpendiculaire à (d) qui passe par M.")
@pause(2500)
@instruction("1. À l’équerre, on trace la perpendiculaire à (d) qui passe par M ; elle coupe (d) en H.")
p = perpendiculaire(M, d) @equerre
H = intersection(p, d)
@pause(1000)
@instruction("2. On efface la perpendiculaire, on trace [MH] et on code l’angle droit.")
masque(p)
segment(M, H, couleur="rouge", epaisseur=2)
angle(V, H, M, marque="carre")
@pause(1000)
@instruction("3. On mesure MH à la règle graduée, le 0 sur H : MH = 3 cm.")
@instrument("regle", x=-1, y=-1.6667, rotation=99.46)
@pause(2500)
@cacher("regle")
@instruction("La distance du point M à la droite (d) est 3 cm : c’est la plus courte distance de M à un point de (d).")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Perpendiculaire', 59),
	('079a88c2-a7b9-4339-975e-c6c8f50ee9e0', 'Milieu d’un segment au compas',
		'On trace au compas la médiatrice du segment : elle le coupe en son milieu, sans rien mesurer.',
		'dsl', $dsl$# Milieu d’un segment au compas
@instruction("On veut placer le milieu I du segment [AB] au compas et à la règle, sans rien mesurer.")
@pause(1000)
A = point(-3, -1.5)
B = point(3, 0.5)
segment(A, B)
@pause(1000)
@instruction("La médiatrice d’un segment passe par son milieu : le milieu de [AB] est le point où sa médiatrice coupe [AB].")
@pause(2500)
@instruction("1. Au compas, on trace deux arcs de centre A et deux arcs de centre B, de même écartement : ils se croisent en deux points. 2. À la règle, on trace la droite qui passe par ces deux points : c’est la médiatrice de [AB]. Elle coupe [AB] en son milieu I.")
d = mediatrice(A, B) @euclide +arcs
I = intersection(d, droite(A, B, visible=faux))
@pause(1000)
@instruction("3. On code les longueurs égales : AI = IB.")
marque_segment(A, I)
marque_segment(I, B)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Milieu', 92),
	('e695e12f-c4d4-4ee5-ba32-b4b7c70a7ecd', 'Symétrique d’un triangle par rapport à une droite',
		'On construit au compas le symétrique de chaque sommet, puis on relie les trois images : le triangle obtenu est superposable au premier.',
		'dsl', $dsl$# Symétrique d’un triangle par rapport à une droite
@instruction("On veut construire, au compas, le symétrique A′B′C′ du triangle ABC par rapport à la droite (d).")
@pause(1000)
U = point(-0.6, -6, visible=faux)
V = point(0.6, 6, visible=faux)
d = droite(U, V)
A = point(-6, -1)
B = point(-2.5, -3)
C = point(-4, 3)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("On construit le symétrique de chaque sommet, puis on les relie : le symétrique d’un segment est un segment de même longueur.")
@pause(2500)
@instruction("1. On place deux points N et P sur la droite (d).")
N = point(0.3, 3)
@pause(500)
P = point(-0.3, -3)
@pause(1000)
@instruction("2. Symétrique de A : pointe en N, écartement NA, on trace un arc de l’autre côté de (d) ; pointe en P, écartement PA, un second arc. Ils se coupent en A′.")
_sa = symetrie(A, axe=d, visible=faux)
_xa = point(N, longueur=distance(N, A), direction=_sa, visible=faux) @euclide +arcs
_a = point(P, longueur=distance(P, A), direction=_sa) @euclide +arcs
texte(_a, "A′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("3. Même chose pour B : on obtient B′.")
_sb = symetrie(B, axe=d, visible=faux)
_xb = point(N, longueur=distance(N, B), direction=_sb, visible=faux) @euclide +arcs
_b = point(P, longueur=distance(P, B), direction=_sb) @euclide +arcs
texte(_b, "B′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("4. Même chose pour C : on obtient C′.")
_sc = symetrie(C, axe=d, visible=faux)
_xc = point(N, longueur=distance(N, C), direction=_sc, visible=faux) @euclide +arcs
_c = point(P, longueur=distance(P, C), direction=_sc) @euclide +arcs
texte(_c, "C′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("5. On trace le triangle A′B′C′.")
segment(_a, _b)
segment(_b, _c)
segment(_c, _a)
@pause(1000)
@instruction("Les triangles ABC et A′B′C′ sont symétriques par rapport à (d) : ils sont superposables.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '6', 'Symétrie axiale', 125),
	('9b5a83d9-ba06-491d-b8bf-1fe14b01a44c', 'Parallélogramme par ses diagonales',
		'Les diagonales d’un parallélogramme se coupent en leur milieu : on place les quatre sommets de part et d’autre de ce milieu commun.',
		'dsl', $dsl$# Parallélogramme par ses diagonales
@instruction("On veut construire un parallélogramme ABCD dont les diagonales mesurent AC = 7 cm et BD = 5 cm.")
@pause(1000)
@instruction("Les diagonales d’un parallélogramme se coupent en leur milieu : leur point commun O est le milieu de [AC] et de [BD].")
@pause(2500)
@instruction("1. On trace la diagonale [AC] de 7 cm à la règle graduée.")
A = point(-3.5, 0)
_e = point(6, 0, visible=faux)
C = point(A, longueur=7, direction=_e) @mesure
segment(A, C, trait="tirets")
@pause(1000)
@instruction("2. À la règle graduée, on place le milieu O de [AC].")
O = milieu(A, C) @mesure
@pause(1000)
@instruction("3. On trace une droite (d) qui passe par O : elle portera la seconde diagonale.")
_q = point(2, 3.4641, visible=faux)
d = droite(O, _q)
@pause(1000)
@instruction("4. BD = 5 cm, donc OB = OD = 2,5 cm : à la règle graduée, on place B et D sur (d), de part et d’autre de O.")
B = point(O, longueur=2.5, direction=_q) @mesure
_r = point(-2, -3.4641, visible=faux)
D = point(O, longueur=2.5, direction=_r) @mesure
@pause(1000)
@instruction("5. On trace la diagonale [BD] et les côtés, puis on efface la droite (d).")
segment(B, D, trait="tirets")
masque(d)
segment(A, B)
segment(B, C)
segment(C, D)
segment(D, A)
@pause(1000)
@instruction("On code : O est le milieu des deux diagonales, ABCD est un parallélogramme.")
marque_segment(A, O)
marque_segment(O, C)
marque_segment(B, O, traits=2)
marque_segment(O, D, traits=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Parallélogramme', 162),
	('8d6fde56-b369-41d1-8f2a-b1567f60f0a8', 'Losange par un côté et une diagonale',
		'On trace la diagonale, puis des arcs de rayon le côté centrés sur ses extrémités : ils se coupent aux deux autres sommets.',
		'dsl', $dsl$# Losange par un côté et une diagonale
@instruction("On veut construire un losange ABCD de côté 4 cm dont la diagonale [AC] mesure 6 cm.")
@pause(1000)
@instruction("Un losange a ses quatre côtés de même longueur : B et D sont à 4 cm de A et à 4 cm de C.")
@pause(2500)
@instruction("1. On trace la diagonale [AC] de 6 cm à la règle graduée.")
A = point(-3, -0.5)
_e = point(6, -0.5, visible=faux)
C = point(A, longueur=6, direction=_e) @mesure
segment(A, C, trait="tirets")
@pause(1000)
@instruction("2. On ouvre le compas à 4 cm et, pointe en A, on trace deux arcs, de part et d’autre de [AC].")
_a1 = arc(A, rayon=4, debut=31.41, fin=51.41) @mesure
arc(A, rayon=4, debut=-51.41, fin=-31.41)
@pause(1000)
@instruction("3. Sans changer l’écartement, pointe en C, on trace deux arcs qui coupent les premiers.")
arc(C, rayon=4, debut=128.59, fin=148.59)
arc(C, rayon=4, debut=211.41, fin=231.41)
@pause(1000)
@instruction("4. Les arcs se coupent en B et en D. On trace les côtés du losange.")
_c1 = cercle(A, rayon=4, visible=faux)
_c2 = cercle(C, rayon=4, visible=faux)
B = intersection(_c1, _c2, 2)
D = intersection(_c1, _c2, 1)
segment(A, B)
segment(B, C)
segment(C, D)
segment(D, A)
@pause(1000)
@instruction("On code les quatre côtés égaux : ABCD est un losange.")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Losange', 164),
	('906a6a31-8296-40d7-bf1c-e3fa82c1bac6', 'Losange par ses deux diagonales',
		'Les diagonales d’un losange sont perpendiculaires et ont le même milieu : la seconde diagonale est portée par la médiatrice de la première.',
		'dsl', $dsl$# Losange par ses deux diagonales
@instruction("On veut construire un losange ABCD dont les diagonales mesurent AC = 7 cm et BD = 4 cm.")
@pause(1000)
@instruction("Les diagonales d’un losange se coupent en leur milieu et elles sont perpendiculaires.")
@pause(2500)
@instruction("1. On trace la diagonale [AC] de 7 cm à la règle graduée.")
A = point(-3.5, 0)
_e = point(6, 0, visible=faux)
C = point(A, longueur=7, direction=_e) @mesure
segment(A, C, trait="tirets")
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [AC] : elle est perpendiculaire à [AC] et le coupe en son milieu O.")
d = mediatrice(A, C) @euclide @epure
O = intersection(d, droite(A, C, visible=faux))
@pause(1000)
@instruction("3. BD = 4 cm, donc OB = OD = 2 cm : à la règle graduée, on place B et D sur la médiatrice, de part et d’autre de O.")
_b = point(0, -5, visible=faux)
B = point(O, longueur=2, direction=_b) @mesure
_h = point(0, 5, visible=faux)
D = point(O, longueur=2, direction=_h) @mesure
@pause(1000)
@instruction("4. On trace la diagonale [BD] et les côtés, puis on efface la médiatrice.")
segment(B, D, trait="tirets")
masque(d)
segment(A, B)
segment(B, C)
segment(C, D)
segment(D, A)
@pause(1000)
@instruction("On code : diagonales perpendiculaires et de même milieu, ABCD est un losange.")
angle(C, O, D, marque="carre")
marque_segment(A, O)
marque_segment(O, C)
marque_segment(B, O, traits=2)
marque_segment(O, D, traits=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Losange', 166),
	('7d839705-4140-41e0-8413-adbb40b1fe68', 'Somme de deux angles au compas',
		'On reporte au compas un angle juste à côté de l’autre, sur l’un de ses côtés : l’angle obtenu mesure la somme des deux.',
		'dsl', $dsl$# Somme de deux angles au compas
@instruction("On veut construire, au compas et sans rapporteur, un angle dont la mesure est la somme des mesures des angles EOF et GPH.")
@pause(1000)
O = point(-8, 3)
E = point(-5, 3)
F = point(-5.5425, 4.7207)
segment(O, E)
segment(O, F)
al = angle(E, O, F)
@pause(500)
P = point(-8, -2.5)
G = point(-5, -2.5)
H = point(-5.7019, -0.5716)
segment(P, G)
segment(P, H)
bt = angle(G, P, H)
@pause(1000)
@instruction("Idée : à partir d’une demi-droite [SX), on reporte l’angle EOF, puis l’angle GPH juste à côté, à l’extérieur du premier.")
@pause(2500)
S = point(-1, -4)
X = point(7, -4)
demidroite(S, X)
@pause(1000)
@instruction("1. On reporte l’angle EOF au compas, à partir de [SX) : pointe en O, un arc coupe ses côtés ; même écartement, pointe en S, un arc coupe [SX) en U ; on reporte l’écartement entre les deux points du premier arc. On trace la demi-droite [SY).")
be = transporte(al, S, X) @euclide +arcs
U = cote(be, 1)
style(U, etiquette="bas")
Y = cote(be, 2)
style(Y, etiquette="droite")
demidroite(S, Y)
@pause(1000)
@instruction("2. De même, on reporte l’angle GPH à partir de [SY), à l’extérieur de l’angle XSY. On trace la demi-droite [SK).")
ga = transporte(bt, S, Y) @euclide +arcs
_y = cote(ga, 1)
K = cote(ga, 2)
style(K, etiquette="gauche")
demidroite(S, K)
@pause(1000)
@instruction("L’angle XSK mesure la somme des angles EOF et GPH : XSK = EOF + GPH.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Angle', 201),
	('9f41a264-08a5-4744-ba1c-9baea9c40d4b', 'Angles de 60°, 30°, 90° et 45° sans rapporteur',
		'Un triangle équilatéral donne 60°, une médiatrice donne 90°, et leurs bissectrices donnent 30° et 45°, au compas et à la règle.',
		'dsl', $dsl$# Angles de 60°, 30°, 90° et 45° sans rapporteur
@instruction("On veut construire, à partir de la demi-droite [OA), des angles de 60°, 30°, 90° et 45°, au compas et à la règle, sans rapporteur.")
@pause(1000)
O = point(-3, -3)
A = point(5, -3)
demidroite(O, A)
@pause(1000)
@instruction("1. 60° : pointe en O, on trace un grand arc qui coupe [OA) en I. Même écartement, pointe en I, on trace un arc qui coupe le grand arc en J. Le triangle OIJ est équilatéral : l’angle AOJ mesure 60°.")
arc(O, rayon=3, debut=-5, fin=185)
I = point(O, longueur=3, direction=A)
_j = rotation(I, centre=O, angle=60, visible=faux)
J = point(I, longueur=distance(O, I), direction=_j) @euclide +arcs
demidroite(O, J)
texte(-0.6, 1.9, "60°")
@pause(1000)
@instruction("2. 30° : au compas, on trace la bissectrice de l’angle AOJ.")
b = bissectrice(I, O, J) @euclide @epure
masque(b)
_k = rotation(I, centre=O, angle=30, visible=faux)
demidroite(O, _k)
texte(2, -0.2, "30°")
@pause(1000)
@instruction("3. 90° : on prolonge [OA) au-delà de O ; le grand arc le coupe en L. Au compas, on trace la médiatrice de [IL] : elle est perpendiculaire à (OA) en O et coupe le grand arc en M.")
_z = point(-8, -3, visible=faux)
segment(O, _z, trait="pointilles")
L = point(O, longueur=3, direction=_z)
m = mediatrice(I, L) @euclide @epure
masque(m)
M = rotation(I, centre=O, angle=90)
demidroite(O, M)
texte(-3.7, 2.2, "90°")
@pause(1000)
@instruction("4. 45° : au compas, on trace la bissectrice de l’angle droit AOM.")
c = bissectrice(I, O, M) @euclide @epure
masque(c)
_n = rotation(I, centre=O, angle=45, visible=faux)
demidroite(O, _n)
texte(1.1, 1.3, "45°")
@pause(1000)
@instruction("Les angles AOJ, AOM et les deux bissectrices donnent 60°, 90°, 30° et 45°, sans rien mesurer.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Angle', 203),
	('e45bb5d5-bfc8-4a20-97e1-157ad5b05ea9', 'Hexagone régulier inscrit dans un cercle',
		'Le côté de l’hexagone régulier est égal au rayon du cercle : on reporte six fois le rayon au compas sur le cercle.',
		'dsl', $dsl$# Hexagone régulier inscrit dans un cercle
@instruction("On veut construire un hexagone régulier ABCDEF inscrit dans un cercle de centre O et de rayon 3 cm.")
@pause(1000)
@instruction("Un hexagone régulier est formé de six triangles équilatéraux : son côté est égal au rayon du cercle.")
@pause(2500)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, puis on place un point A sur le cercle.")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
A = point(3, 0)
@pause(1000)
@instruction("2. On prend au compas l’écartement OA. Pointe en A, on trace un arc qui coupe le cercle en B.")
_r = rotation(A, centre=O, angle=60, visible=faux)
B = point(A, longueur=distance(O, A), direction=_r) @euclide +arcs
@pause(1000)
@instruction("3. Avec le même écartement, pointe en B, on obtient C ; pointe en C, D ; pointe en D, E ; pointe en E, F.")
_r = rotation(B, centre=O, angle=60, visible=faux)
C = point(B, longueur=distance(O, A), direction=_r) @euclide +arcs
_r = rotation(C, centre=O, angle=60, visible=faux)
D = point(C, longueur=distance(O, A), direction=_r) @euclide +arcs
_r = rotation(D, centre=O, angle=60, visible=faux)
E = point(D, longueur=distance(O, A), direction=_r) @euclide +arcs
_r = rotation(E, centre=O, angle=60, visible=faux)
F = point(E, longueur=distance(O, A), direction=_r) @euclide +arcs
@pause(1000)
@instruction("4. On trace les côtés de l’hexagone.")
polygone(A, B, C, D, E, F)
@pause(1000)
@instruction("Les six côtés mesurent 3 cm, comme le rayon : ABCDEF est un hexagone régulier.")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, E)
marque_segment(E, F)
marque_segment(F, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Polygone régulier', 207),
	('143c1c3d-8066-416a-a1c2-e3be601d75c5', 'Carré inscrit dans un cercle',
		'Les diagonales du carré sont deux diamètres perpendiculaires du cercle : on trace un diamètre, puis sa médiatrice au compas.',
		'dsl', $dsl$# Carré inscrit dans un cercle
@instruction("On veut construire un carré ABCD inscrit dans un cercle de centre O et de rayon 3 cm.")
@pause(1000)
@instruction("Les diagonales d’un carré ont la même longueur, le même milieu et elles sont perpendiculaires : ce sont deux diamètres perpendiculaires du cercle.")
@pause(3000)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, puis un diamètre [AC].")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
A = point(O, longueur=3, angle=200)
C = point(O, longueur=3, angle=20)
segment(A, C, trait="tirets")
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [AC] : elle passe par O et coupe le cercle en B et en D.")
m = mediatrice(A, C) @euclide @epure
B = intersection(m, c, 2)
D = intersection(m, c, 1)
masque(m)
segment(B, D, trait="tirets")
@pause(1000)
@instruction("3. On trace les côtés du carré.")
polygone(A, B, C, D)
@pause(1000)
@instruction("On code : diagonales perpendiculaires, quatre côtés égaux ; ABCD est un carré.")
angle(C, O, D, marque="carre")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Polygone régulier', 208),
	('4de69f13-9120-4dcb-89ea-5d6664ee9cdb', 'Pentagone régulier à la règle et au compas',
		'En suivant un programme de construction : deux médiatrices et un arc donnent la longueur du côté, que l’on reporte cinq fois sur le cercle.',
		'dsl', $dsl$# Pentagone régulier à la règle et au compas
@instruction("On veut construire, à la règle et au compas, un pentagone régulier ABCDE inscrit dans un cercle de centre O et de rayon 3 cm, en suivant un programme de construction.")
@pause(1000)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, et un diamètre [IJ].")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
I = point(-3, 0)
J = point(3, 0)
segment(I, J)
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [IJ] : elle coupe le cercle en A, en haut.")
m = mediatrice(I, J) @euclide @epure
A = intersection(m, c, 1)
masque(m)
segment(O, A, trait="tirets")
@pause(1000)
@instruction("3. Au compas, on trace la médiatrice de [OI] : elle coupe [OI] en son milieu M.")
n = mediatrice(O, I) @euclide @epure
M = intersection(n, droite(I, J, visible=faux))
masque(n)
@pause(1000)
@instruction("4. Pointe en M, écartement MA, on trace un arc qui coupe [OJ] en N.")
arc(M, rayon=3.3541, debut=-5, fin=68.43)
_k = cercle(M, passant=A, visible=faux)
N = intersection(_k, droite(I, J, visible=faux), 2)
@pause(1000)
@instruction("5. La longueur AN est celle du côté du pentagone. On prend au compas l’écartement AN et, pointe en A, on trace un arc qui coupe le cercle en B.")
segment(A, N, trait="tirets")
_r = rotation(A, centre=O, angle=72, visible=faux)
B = point(A, longueur=distance(A, N), direction=_r) @euclide +arcs
@pause(1000)
@instruction("6. Même écartement, pointe en B, on obtient C ; pointe en C, D ; pointe en D, E.")
_r = rotation(B, centre=O, angle=72, visible=faux)
C = point(B, longueur=distance(A, N), direction=_r) @euclide +arcs
_r = rotation(C, centre=O, angle=72, visible=faux)
D = point(C, longueur=distance(A, N), direction=_r) @euclide +arcs
_r = rotation(D, centre=O, angle=72, visible=faux)
E = point(D, longueur=distance(A, N), direction=_r) @euclide +arcs
@pause(1000)
@instruction("7. On trace les côtés du pentagone.")
polygone(A, B, C, D, E)
@pause(1000)
@instruction("Les cinq côtés ont la même longueur AN : ABCDE est un pentagone régulier.")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, E)
marque_segment(E, A)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Polygone régulier', 209),
	('1243357e-b83b-469b-b477-439b36b42d15', 'Orthocentre d’un triangle',
		'On trace à l’équerre deux hauteurs du triangle : elles se coupent à l’orthocentre, par lequel passe aussi la troisième.',
		'dsl', $dsl$# Orthocentre d’un triangle
@instruction("On veut construire l’orthocentre H du triangle ABC.")
@pause(1000)
A = point(-5, -3)
B = point(5, -3)
C = point(1, 4)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Les trois hauteurs d’un triangle se coupent en un même point : son orthocentre.")
@pause(2500)
@instruction("1. À l’équerre, on trace la hauteur issue de A : la perpendiculaire à (BC) qui passe par A.")
h = perpendiculaire(A, B, C) @equerre @epure
@pause(1000)
@instruction("2. À l’équerre, on trace la hauteur issue de B : la perpendiculaire à (AC) qui passe par B. Les deux hauteurs se coupent en H.")
k = perpendiculaire(B, A, C) @equerre @epure
H = intersection(h, k)
@pause(1000)
@instruction("3. Vérification : la hauteur issue de C, perpendiculaire à (AB), passe elle aussi par H.")
l = perpendiculaire(C, A, B) @equerre @epure
@pause(1000)
@instruction("On code les angles droits au pied de chaque hauteur.")
_p = intersection(h, droite(B, C, visible=faux), visible=faux)
_q = intersection(k, droite(A, C, visible=faux), visible=faux)
_s = intersection(l, droite(A, B, visible=faux), visible=faux)
angle(C, _p, A, marque="carre")
angle(A, _q, B, marque="carre")
angle(B, _s, C, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Triangle', 225),
	('8ac7ada9-c5f6-481b-aaea-2f23493f7fef', 'Centre de gravité d’un triangle',
		'On place les milieux des côtés à la règle graduée et on trace deux médianes : elles se coupent au centre de gravité, par lequel passe aussi la troisième.',
		'dsl', $dsl$# Centre de gravité d’un triangle
@instruction("On veut construire le centre de gravité G du triangle ABC.")
@pause(1000)
A = point(-1.5, 4)
B = point(-5, -3)
C = point(4.5, -2)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Les trois médianes d’un triangle se coupent en un même point : son centre de gravité.")
@pause(2500)
@instruction("1. À la règle graduée, on place le milieu I de [BC] et on trace la médiane [AI].")
I = milieu(B, C) @mesure
segment(A, I, couleur="rouge")
@pause(1000)
@instruction("2. De même, on place le milieu J de [AC] et on trace la médiane [BJ]. Les deux médianes se coupent en G.")
J = milieu(A, C) @mesure
segment(B, J, couleur="rouge")
G = intersection(droite(A, I, visible=faux), droite(B, J, visible=faux))
@pause(1000)
@instruction("3. Vérification : avec K, milieu de [AB], la troisième médiane [CK] passe elle aussi par G.")
K = milieu(A, B) @mesure
segment(C, K, couleur="rouge")
@pause(1000)
@instruction("On code les milieux. G est aux deux tiers de chaque médiane en partant du sommet : AG = 2/3 de AI.")
marque_segment(B, I)
marque_segment(I, C)
marque_segment(A, J, traits=2)
marque_segment(J, C, traits=2)
marque_segment(A, K, traits=3)
marque_segment(K, B, traits=3)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '5', 'Triangle', 235),
	('30e1deb6-a3d4-40f2-9c24-fcfbad95c1c3', 'Rectangle sans équerre',
		'Un quadrilatère dont les diagonales ont la même longueur et le même milieu est un rectangle : un cercle et deux diamètres suffisent.',
		'dsl', $dsl$# Rectangle sans équerre
@instruction("On veut construire, sans équerre, un rectangle ABCD dont les diagonales mesurent 7 cm, avec AB = 4 cm.")
@pause(1000)
@instruction("Un quadrilatère dont les diagonales ont la même longueur et le même milieu est un rectangle.")
@pause(2500)
@instruction("1. On trace la diagonale [AC] de 7 cm à la règle graduée et on place son milieu O.")
A = point(-3.5, 0)
_e = point(6, 0, visible=faux)
C = point(A, longueur=7, direction=_e) @mesure
segment(A, C, trait="tirets")
O = milieu(A, C) @mesure
@pause(1000)
@instruction("2. Les quatre sommets sont à 3,5 cm de O : pointe en O, on trace le cercle qui passe par A. Il passe aussi par C.")
c = cercle(O, passant=A)
@pause(1000)
@instruction("3. On ouvre le compas à 4 cm et, pointe en A, on trace un arc qui coupe le cercle en B.")
_a1 = arc(A, rayon=4, debut=45.15, fin=65.15) @mesure
_k = cercle(A, rayon=4, visible=faux)
B = intersection(c, _k, 2)
@pause(1000)
@instruction("4. On trace la droite (BO) : elle recoupe le cercle en D. [BD] est la seconde diagonale.")
_l = droite(B, O, visible=faux)
D = intersection(_l, c, 2)
segment(B, D, trait="tirets")
@pause(1000)
@instruction("5. On trace les côtés du rectangle.")
polygone(A, B, C, D)
@pause(1000)
@instruction("On code : OA = OB = OC = OD. Les diagonales ont la même longueur et le même milieu : ABCD est un rectangle.")
marque_segment(O, A)
marque_segment(O, B)
marque_segment(O, C)
marque_segment(O, D)
angle(B, A, D, marque="carre")
angle(C, B, A, marque="carre")
angle(D, C, B, marque="carre")
angle(A, D, C, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Rectangle', 300),
	('464e3a1f-f407-4421-ac39-b4fae52c5aca', 'Segment de longueur √5 cm (Pythagore)',
		'L’hypoténuse d’un triangle rectangle de côtés 2 cm et 1 cm mesure √5 cm : on construit ce triangle, puis on reporte la longueur au compas.',
		'dsl', $dsl$# Segment de longueur √5 cm
@instruction("On veut construire un segment qui mesure exactement √5 cm.")
@pause(1000)
@instruction("Dans un triangle rectangle dont les côtés de l’angle droit mesurent 2 cm et 1 cm, l’hypoténuse mesure √(2² + 1²) = √5 cm (théorème de Pythagore).")
@pause(3000)
@instruction("1. On trace [AB] de 2 cm à la règle graduée.")
A = point(-4, -2)
_e = point(4, -2, visible=faux)
B = point(A, longueur=2, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. À l’équerre, on trace la perpendiculaire à (AB) qui passe par A, et on y place C à 1 cm de A.")
p = perpendiculaire(A, B, _e) @equerre
_h = point(-4, 3, visible=faux)
C = point(A, longueur=1, direction=_h) @mesure
segment(A, C)
masque(p)
angle(B, A, C, marque="carre")
@pause(1000)
@instruction("3. On trace l’hypoténuse [BC] : BC = √5 cm.")
segment(B, C, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("4. On peut reporter cette longueur ailleurs au compas : pointe en E, écartement BC, l’arc coupe [EF) en G.")
E = point(0.5, -2)
F = point(7, -2)
demidroite(E, F)
G = point(E, longueur=distance(B, C), direction=F) @euclide +arcs
segment(E, G, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("EG = BC = √5 cm, soit environ 2,24 cm.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Longueur', 310),
	('6a0cf0c8-95cc-419f-998a-0a8803d4a0c5', 'Triangle rectangle inscrit dans un demi-cercle',
		'Un triangle dont un côté est un diamètre de son cercle circonscrit est rectangle : on place le troisième sommet sur le demi-cercle.',
		'dsl', $dsl$# Triangle rectangle inscrit dans un demi-cercle
@instruction("On veut construire un triangle rectangle d’hypoténuse [AB] = 6 cm, avec un demi-cercle.")
@pause(1000)
@instruction("Si un triangle est inscrit dans un cercle et qu’un de ses côtés est un diamètre, alors ce triangle est rectangle.")
@pause(3000)
@instruction("1. On trace [AB] de 6 cm à la règle graduée et on place son milieu O.")
A = point(-3, -2)
_e = point(6, -2, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
segment(A, B)
O = milieu(A, B) @mesure
@pause(1000)
@instruction("2. Pointe en O, écartement OA, on trace le demi-cercle de diamètre [AB].")
arc(B, O, A)
@pause(1000)
@instruction("3. On place un point C sur le demi-cercle, puis on trace [AC] et [BC].")
C = rotation(B, centre=O, angle=55)
segment(A, C)
segment(B, C)
@pause(1000)
@instruction("L’angle ACB est droit : ABC est rectangle en C, quel que soit le point C choisi sur le demi-cercle.")
angle(A, C, B, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Cercle', 320),
	('03848c69-e774-4628-b4e7-fa7681eb9088', 'Cercle inscrit dans un triangle',
		'Deux bissectrices tracées au compas se coupent au centre du cercle ; son rayon est la distance de ce centre à un côté, prise à l’équerre.',
		'dsl', $dsl$# Cercle inscrit dans un triangle
@instruction("On veut tracer le cercle inscrit dans le triangle ABC : le cercle qui touche ses trois côtés.")
@pause(1000)
A = point(-5, -3)
B = point(5, -3)
C = point(0.5, 4)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("Son centre I est à la même distance des trois côtés : il est sur les bissectrices des angles du triangle.")
@pause(2500)
@instruction("1. Au compas, on trace la bissectrice de l’angle BAC, puis celle de l’angle ABC. Elles se coupent en I.")
d = bissectrice(B, A, C) @euclide
d' = bissectrice(A, B, C) @euclide
I = intersection(d, d')
@pause(1000)
@instruction("2. À l’équerre, on trace la perpendiculaire à (AB) qui passe par I : elle coupe [AB] en H.")
p = perpendiculaire(I, A, B) @equerre
H = intersection(p, droite(A, B, visible=faux))
masque(p)
segment(I, H, trait="tirets")
angle(B, H, I, marque="carre")
@pause(1000)
@instruction("3. Pointe en I, écartement IH, on trace le cercle : il touche les trois côtés du triangle.")
cercle(I, passant=H)
@pause(1000)
@instruction("Le cercle de centre I et de rayon IH est le cercle inscrit dans le triangle ABC.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Cercle', 330),
	('1c3fd305-4478-453d-bef8-779643a57a9a', 'Tangente à un cercle en un point',
		'La tangente en un point du cercle est perpendiculaire au rayon en ce point : on la trace à l’équerre.',
		'dsl', $dsl$# Tangente à un cercle en un point
@instruction("On veut tracer la tangente au cercle de centre O en son point A.")
@pause(1000)
O = point(-1, -1)
c = cercle(O, rayon=3)
A = point(O, longueur=3, angle=40)
@pause(1000)
@instruction("La tangente en A est la droite qui passe par A et qui est perpendiculaire au rayon [OA].")
@pause(2500)
@instruction("1. On trace le rayon [OA] et on le prolonge un peu au-delà de A.")
_z = point(O, longueur=5, direction=A, visible=faux)
segment(O, A)
segment(A, _z, trait="pointilles")
@pause(1000)
@instruction("2. À l’équerre, on trace la perpendiculaire à (OA) qui passe par A : c’est la tangente (t).")
t = perpendiculaire(A, O, _z) @equerre
@pause(1000)
@instruction("On code l’angle droit : la tangente (t) ne touche le cercle qu’au point A.")
_w = rotation(_z, centre=A, angle=90, visible=faux)
angle(O, A, _w, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Tangente', 340),
	('2a958320-f195-44cf-bd76-cad2dc52a5dc', 'Tangentes à un cercle depuis un point extérieur',
		'Les points de contact sont sur le cercle de diamètre [OM] : on trace le milieu de [OM] au compas, puis ce cercle, qui coupe le premier aux deux points de contact.',
		'dsl', $dsl$# Tangentes à un cercle depuis un point extérieur
@instruction("On veut tracer les deux tangentes au cercle de centre O qui passent par le point M, extérieur au cercle.")
@pause(1000)
O = point(-3, 0)
c = cercle(O, rayon=2.5)
M = point(4, 0)
@pause(1000)
@instruction("Si T est un point de contact, le triangle OTM est rectangle en T : T est sur le cercle de diamètre [OM].")
@pause(3000)
@instruction("1. On trace [OM] puis, au compas, sa médiatrice : elle coupe [OM] en son milieu I.")
segment(O, M, trait="tirets")
m = mediatrice(O, M) @euclide @epure
I = intersection(m, droite(O, M, visible=faux))
masque(m)
@pause(1000)
@instruction("2. Pointe en I, écartement IO, on trace le cercle de diamètre [OM]. Il coupe le premier cercle en T et en T′.")
_k = cercle(I, passant=O)
T = intersection(c, _k, 1)
_t = intersection(c, _k, 2)
texte(_t, "T′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("3. On trace les droites (MT) et (MT′) : ce sont les deux tangentes au cercle passant par M.")
droite(M, T)
droite(M, _t)
@pause(1000)
@instruction("On trace les rayons [OT] et [OT′] et on code les angles droits.")
segment(O, T, trait="tirets")
segment(O, _t, trait="tirets")
angle(O, T, M, marque="carre")
angle(M, _t, O, marque="carre")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '4', 'Tangente', 350),
	('7c2e2294-0204-45c9-9d09-302400e50a06', 'Image d’un point par une translation',
		'L’image M′ de M par la translation qui transforme A en B fait de ABM′M un parallélogramme : deux reports au compas suffisent.',
		'dsl', $dsl$# Image d’un point par une translation
@instruction("On veut construire l’image M′ du point M par la translation qui transforme A en B.")
@pause(1000)
A = point(-5, 1.5)
B = point(0, 3)
vecteur(A, B)
M = point(-3, -2.5)
@pause(1000)
@instruction("M′ est le point tel que ABM′M est un parallélogramme : MM′ = AB et BM′ = AM.")
@pause(2500)
@instruction("1. On prend au compas l’écartement AB et, pointe en M, on trace un arc.")
_t = translation(M, vecteur=(A, B), visible=faux)
_x = point(M, longueur=distance(A, B), direction=_t, visible=faux) @euclide +arcs
@pause(1000)
@instruction("2. On prend au compas l’écartement AM et, pointe en B, on trace un arc qui coupe le premier en M′.")
_m = point(B, longueur=distance(A, M), direction=_t) @euclide +arcs
texte(_m, "M′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("3. On trace le vecteur de M à M′ et, en pointillés, les côtés [AM] et [BM′] du parallélogramme.")
vecteur(M, _m)
segment(A, M, trait="tirets")
segment(B, _m, trait="tirets")
@pause(1000)
@instruction("Les flèches de A à B et de M à M′ ont la même direction, le même sens et la même longueur.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Translation', 405),
	('a10abb91-e1ae-4d84-b007-cb783b5b3cd2', 'Somme de deux vecteurs',
		'On enchaîne les deux translations à partir d’un point, au compas : le vecteur qui joint le point de départ au point d’arrivée est la somme.',
		'dsl', $dsl$# Somme de deux vecteurs
@instruction("On veut construire, à partir du point O, la somme des vecteurs u et v.")
@pause(1000)
A = point(-8, 3)
B = point(-5, 4.5)
vecteur(A, B)
texte(-6.8, 4.4, "u")
C = point(-8, -1)
D = point(-6, -3.5)
vecteur(C, D)
texte(-6.6, -2, "v")
O = point(-3, -2)
@pause(1000)
@instruction("On enchaîne deux translations : celle de vecteur u, puis celle de vecteur v.")
@pause(2500)
@instruction("1. Image M de O par la translation de vecteur u : on reporte au compas AB à partir de O, puis AO à partir de B ; les arcs se coupent en M.")
_t1 = translation(O, vecteur=(A, B), visible=faux)
_x1 = point(O, longueur=distance(A, B), direction=_t1, visible=faux) @euclide +arcs
M = point(B, longueur=distance(A, O), direction=_t1) @euclide +arcs
vecteur(O, M)
@pause(1000)
@instruction("2. Image N de M par la translation de vecteur v : on reporte CD à partir de M, puis CM à partir de D ; les arcs se coupent en N.")
_t2 = translation(M, vecteur=(C, D), visible=faux)
_x2 = point(M, longueur=distance(C, D), direction=_t2, visible=faux) @euclide +arcs
N = point(D, longueur=distance(C, M), direction=_t2) @euclide +arcs
vecteur(M, N)
@pause(1000)
@instruction("3. On trace le vecteur de O à N : c’est la somme u + v.")
vecteur(O, N, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("Relation de Chasles : le vecteur OM plus le vecteur MN est égal au vecteur ON.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Translation', 410),
	('5a543f63-7a6a-4c42-adb5-20a36a5cd92d', 'Agrandissement d’un triangle (homothétie)',
		'Chaque sommet image est sur la demi-droite issue du centre, à une distance multipliée par le rapport : on la place à la règle graduée.',
		'dsl', $dsl$# Agrandissement d’un triangle (homothétie)
@instruction("On veut agrandir le triangle ABC dans le rapport 2 à partir du point O : c’est son image par l’homothétie de centre O et de rapport 2.")
@pause(1000)
O = point(-7, -3)
A = point(O, longueur=2.5, angle=50)
B = point(O, longueur=3, angle=0)
C = point(O, longueur=3.5, angle=25)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("L’image A′ de A est sur la demi-droite [OA), deux fois plus loin de O que A : OA′ = 2 × OA. De même pour B et C.")
@pause(3000)
@instruction("1. On trace les demi-droites [OA), [OB) et [OC).")
demidroite(O, A, trait="tirets")
demidroite(O, B, trait="tirets")
demidroite(O, C, trait="tirets")
@pause(1000)
@instruction("2. OA = 2,5 cm, donc OA′ = 5 cm : à la règle graduée, le 0 sur O, on place A′ à la graduation 5.")
_a = point(O, longueur=5, direction=A) @mesure
texte(_a, "A′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("3. De même, OB = 3 cm donne OB′ = 6 cm et OC = 3,5 cm donne OC′ = 7 cm.")
_b = point(O, longueur=6, direction=B) @mesure
texte(_b, "B′", dx=0.2, dy=-0.15)
_c = point(O, longueur=7, direction=C) @mesure
texte(_c, "C′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("4. On trace le triangle A′B′C′.")
segment(_a, _b)
segment(_b, _c)
segment(_c, _a)
@pause(1000)
@instruction("Les côtés de A′B′C′ sont deux fois plus longs que ceux de ABC, et ses angles sont les mêmes.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Agrandissement', 420),
	('9bf5411e-44e3-4484-9f69-f2a5605db85d', 'Partager un segment en parts égales (Thalès)',
		'On reporte des longueurs égales sur une autre demi-droite, puis des parallèles transportent ce partage sur le segment.',
		'dsl', $dsl$# Partager un segment en parts égales (Thalès)
@instruction("On veut partager le segment [AB] en trois parts égales, sans mesurer [AB].")
@pause(1000)
A = point(-6, 0.5)
B = point(4, 1.5)
segment(A, B)
@pause(1000)
@instruction("Idée : on partage facilement une autre demi-droite, puis on transporte le partage sur [AB] avec des parallèles (théorème de Thalès).")
@pause(3000)
@instruction("1. On trace une demi-droite d’origine A.")
_x = point(0.928, -3.5, visible=faux)
demidroite(A, _x)
@pause(1000)
@instruction("2. On place E à 2 cm de A à la règle graduée, puis on reporte deux fois l’écartement AE au compas : on obtient F et G.")
E = point(A, longueur=2, direction=_x) @mesure
F = point(E, longueur=distance(A, E), direction=_x) @euclide +arcs
G = point(F, longueur=distance(A, E), direction=_x) @euclide +arcs
@pause(1000)
@instruction("3. On trace le segment [GB].")
segment(G, B)
@pause(1000)
@instruction("4. À l’équerre et à la règle, on trace la parallèle à (GB) qui passe par F : elle coupe [AB] en N.")
p = parallele(F, G, B) @equerre @epure
N = intersection(p, droite(A, B, visible=faux))
masque(p)
segment(F, N, trait="tirets")
@pause(1000)
@instruction("5. De même, la parallèle à (GB) qui passe par E coupe [AB] en M.")
q = parallele(E, G, B) @equerre @epure
M = intersection(q, droite(A, B, visible=faux))
masque(q)
segment(E, M, trait="tirets")
@pause(1000)
@instruction("AE = EF = FG, donc AM = MN = NB : le segment [AB] est partagé en trois parts égales.")
marque_segment(A, E, traits=2)
marque_segment(E, F, traits=2)
marque_segment(F, G, traits=2)
marque_segment(A, M)
marque_segment(M, N)
marque_segment(N, B)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Thalès', 430),
	('a25c2e41-ad57-485a-9ee8-5583a2f5095b', 'Placer un point qui partage un segment dans un rapport donné',
		'On place deux points dans le rapport voulu sur une autre demi-droite, puis une parallèle reporte ce rapport sur le segment.',
		'dsl', $dsl$# Placer un point qui partage un segment dans un rapport donné
@instruction("On veut placer sur le segment [AB] le point M tel que AM = 2/5 de AB.")
@pause(1000)
A = point(-6, 1)
B = point(4, 2)
segment(A, B)
@pause(1000)
@instruction("Idée : sur une autre demi-droite d’origine A, on place E et F tels que AE = 2/5 de AF, puis on trace une parallèle (théorème de Thalès).")
@pause(3000)
@instruction("1. On trace une demi-droite d’origine A.")
_x = point(0.928, -3, visible=faux)
demidroite(A, _x)
@pause(1000)
@instruction("2. À la règle graduée, on place E à 2 cm de A et F à 5 cm de A : AE = 2/5 de AF.")
E = point(A, longueur=2, direction=_x) @mesure
F = point(A, longueur=5, direction=_x) @mesure
@pause(1000)
@instruction("3. On trace le segment [FB].")
segment(F, B)
@pause(1000)
@instruction("4. À l’équerre et à la règle, on trace la parallèle à (FB) qui passe par E : elle coupe [AB] en M.")
p = parallele(E, F, B) @equerre @epure
M = intersection(p, droite(A, B, visible=faux))
masque(p)
segment(E, M, trait="tirets")
@pause(1000)
@instruction("(EM) et (FB) sont parallèles : d’après le théorème de Thalès, AM/AB = AE/AF = 2/5.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Thalès', 440),
	('58691140-de2f-4484-8e4f-00e1f40ca559', 'Quatrième proportionnelle',
		'Trois longueurs placées sur deux demi-droites et une parallèle donnent la quatrième, grâce au théorème de Thalès.',
		'dsl', $dsl$# Quatrième proportionnelle
@instruction("On veut construire un segment de longueur x telle que 2/3 = 2,5/x : x est la quatrième proportionnelle de 2, 3 et 2,5.")
@pause(1000)
O = point(-5, -2.5)
_x = point(5, -2.5, visible=faux)
_y = point(0.142, 3.628, visible=faux)
demidroite(O, _x)
demidroite(O, _y)
@pause(1000)
@instruction("1. Sur la première demi-droite, à la règle graduée, on place A à 2 cm de O et B à 3 cm de O.")
A = point(O, longueur=2, direction=_x) @mesure
B = point(O, longueur=3, direction=_x) @mesure
@pause(1000)
@instruction("2. Sur la seconde demi-droite, on place C à 2,5 cm de O, puis on trace [AC].")
C = point(O, longueur=2.5, direction=_y) @mesure
segment(A, C)
@pause(1000)
@instruction("3. À l’équerre et à la règle, on trace la parallèle à (AC) qui passe par B : elle coupe la seconde demi-droite en D.")
p = parallele(B, A, C) @equerre @epure
D = intersection(p, droite(O, _y, visible=faux))
masque(p)
segment(B, D)
@pause(1000)
@instruction("(AC) et (BD) sont parallèles : d’après le théorème de Thalès, OA/OB = OC/OD, soit 2/3 = 2,5/OD. Donc x = OD = 3 × 2,5 ÷ 2 = 3,75 cm.")
segment(O, D, couleur="rouge", epaisseur=2)
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Thalès', 450),
	('8efbfb66-2be3-493b-ad36-4eb440184a08', 'Octogone régulier',
		'À partir de deux diamètres perpendiculaires, les bissectrices des angles droits au centre donnent les quatre autres sommets.',
		'dsl', $dsl$# Octogone régulier
@instruction("On veut construire un octogone régulier inscrit dans un cercle de centre O et de rayon 3 cm.")
@pause(1000)
@instruction("On part du carré inscrit : les bissectrices des angles droits au centre partagent le cercle en huit arcs égaux.")
@pause(2500)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, puis un diamètre [AC].")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
A = point(-3, 0)
C = point(3, 0)
segment(A, C, trait="tirets")
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [AC] : elle coupe le cercle en B et en D.")
m = mediatrice(A, C) @euclide @epure
B = intersection(m, c, 2)
D = intersection(m, c, 1)
masque(m)
segment(B, D, trait="tirets")
@pause(1000)
@instruction("3. Au compas, on trace la bissectrice de l’angle droit AOB : elle coupe le cercle en E et en G.")
b = bissectrice(A, O, B) @euclide @epure
E = intersection(b, c, 2)
G = intersection(b, c, 1)
masque(b)
segment(E, G, trait="tirets")
@pause(1000)
@instruction("4. De même, la bissectrice de l’angle droit BOC coupe le cercle en F et en H.")
b' = bissectrice(B, O, C) @euclide @epure
F = intersection(b', c, 2)
H = intersection(b', c, 1)
masque(b')
segment(F, H, trait="tirets")
@pause(1000)
@instruction("5. On trace les côtés de l’octogone.")
polygone(A, E, B, F, C, G, D, H)
@pause(1000)
@instruction("Les huit angles au centre mesurent 45° : AEBFCGDH est un octogone régulier.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Polygone régulier', 460),
	('2380e2cc-ea59-4a80-bf07-db38f084f578', 'Dodécagone régulier et triangle équilatéral à partir de l’hexagone',
		'Un sommet sur deux de l’hexagone inscrit donne le triangle équilatéral ; les médiatrices de ses côtés donnent les six sommets de plus du dodécagone.',
		'dsl', $dsl$# Dodécagone régulier et triangle équilatéral à partir de l’hexagone
@instruction("On veut construire un triangle équilatéral et un dodécagone régulier (12 côtés) inscrits dans un cercle de centre O et de rayon 3 cm.")
@pause(1000)
@instruction("On part de l’hexagone régulier inscrit : son côté est égal au rayon.")
@pause(2500)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm et on place A sur le cercle. Avec l’écartement OA, on reporte le rayon sur le cercle : B, C, D, E, F (le sixième report retombe sur A).")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
A = point(3, 0)
_r = rotation(A, centre=O, angle=60, visible=faux)
B = point(A, longueur=distance(O, A), direction=_r) @euclide
_r = rotation(B, centre=O, angle=60, visible=faux)
C = point(B, longueur=distance(O, A), direction=_r) @euclide
_r = rotation(C, centre=O, angle=60, visible=faux)
D = point(C, longueur=distance(O, A), direction=_r) @euclide
_r = rotation(D, centre=O, angle=60, visible=faux)
E = point(D, longueur=distance(O, A), direction=_r) @euclide
_r = rotation(E, centre=O, angle=60, visible=faux)
F = point(E, longueur=distance(O, A), direction=_r) @euclide
@pause(1000)
@instruction("2. Triangle équilatéral : on relie un sommet sur deux de l’hexagone, A, C et E.")
polygone(A, C, E, couleur="bleu")
@pause(1000)
@instruction("3. Dodécagone : au compas, on trace la médiatrice de [AB]. Elle passe par O et coupe le cercle en G, entre A et B, et en J.")
m = mediatrice(A, B) @euclide @epure
G = intersection(m, c, 2)
J = intersection(m, c, 1)
masque(m)
@pause(1000)
@instruction("4. De même, la médiatrice de [BC] coupe le cercle en H et K, celle de [CD] en I et L.")
n = mediatrice(B, C) @euclide @epure
H = intersection(n, c, 2)
K = intersection(n, c, 1)
masque(n)
q = mediatrice(C, D) @euclide @epure
I = intersection(q, c, 2)
L = intersection(q, c, 1)
masque(q)
@pause(1000)
@instruction("5. On trace les douze côtés du dodécagone.")
polygone(A, G, B, H, C, I, D, J, E, K, F, L)
@pause(1000)
@instruction("Les douze angles au centre mesurent 30° : AGBHCIDJEKFL est un dodécagone régulier, et ACE un triangle équilatéral.")
@pause(2000)
$dsl$,
		'{}'::jsonb, false, '3', 'Polygone régulier', 470)
on conflict (id) do nothing;
