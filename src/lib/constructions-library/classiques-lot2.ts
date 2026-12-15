/**
 * Les 13 constructions du lot 2 de la bibliothèque `/constructions` (CE1 → 3e).
 *
 * Chantier constructions-bibliotheque, PR C du lot 2 (journal § 8 : liste validée
 * par David le 2026-12-10). Elles s'appuient sur les gestes de la PR B :
 * - G1 règle graduée : `point(A, longueur=5, direction=B) @mesure` ;
 * - G2 compas ouvert sur la règle : `cercle(O, rayon=3) @mesure`, `arc(…) @mesure` ;
 * - G3 report au compas : `point(A, longueur=distance(B, C), direction=D) @euclide` ;
 * - G4 rapporteur : `demidroite(O, A, angle=50) @mesure`.
 *
 * Mêmes conventions que `classiques.ts` (consigne de départ, étapes numérotées,
 * segments jamais nommés, images `_m` + `texte(…, "M′")`). Un appel décoré est
 * toujours affecté (`_a1 = arc(…) @mesure`) : le langage le demande.
 */

import type { ClassicConstruction } from './classiques.ts';

// ===== Constantes : scripts =====

const SEGMENT_OF_LENGTH = `# Segment de longueur donnée
@instruction("On veut tracer un segment [AB] de 5 cm.")
@pause(1000)
A = point(-2.5, 0)
_e = point(6, 0, visible=faux)
@pause(1000)
@instruction("1. On pose la règle graduée, le 0 sur A, et on marque le point B à la graduation 5.")
B = point(A, longueur=5, direction=_e) @mesure
@pause(1000)
@instruction("2. On trace le segment [AB] à la règle.")
segment(A, B)
@pause(1000)
@instruction("Le segment [AB] mesure 5 cm.")
@pause(2000)
`;

const CIRCLE_OF_RADIUS = `# Cercle de centre et de rayon donnés
@instruction("On veut tracer le cercle de centre O et de rayon 3 cm.")
@pause(1000)
O = point(0, 1)
@pause(1000)
@instruction("1. On ouvre le compas sur la règle graduée : la pointe sur le 0, la mine sur la graduation 3. 2. Sans changer l’écartement, on pique la pointe en O et on fait tourner le compas.")
c = cercle(O, rayon=3) @mesure
@pause(1000)
@instruction("Tous les points du cercle sont à 3 cm du centre O.")
@pause(2000)
`;

const COPY_LENGTH = `# Reporter une longueur au compas
@instruction("On veut reporter la longueur du segment [BC] sur la demi-droite [AD), sans règle graduée.")
@pause(1000)
B = point(-5, 2.5)
C = point(-1.2, 3.8)
segment(B, C)
A = point(-4, -1.5)
D = point(5, -1.5)
demidroite(A, D)
@pause(1000)
@instruction("1. On prend au compas l’écartement BC. 2. Sans changer l’écartement, on pique la pointe en A et on trace un arc qui coupe [AD) : c’est le point E.")
E = point(A, longueur=distance(B, C), direction=D) @euclide +arcs
@pause(1000)
@instruction("3. On repasse le segment [AE] en couleur et on code les longueurs égales.")
segment(A, E, couleur="rouge", epaisseur=2)
marque_segment(B, C)
marque_segment(A, E)
@pause(1000)
@instruction("AE = BC : la longueur est reportée sans être mesurée.")
@pause(2000)
`;

const PERIMETER_END_TO_END = `# Reporter les côtés d’un polygone bout à bout
@instruction("On veut obtenir le périmètre du triangle RST sur une demi-droite, en reportant ses côtés bout à bout au compas.")
@pause(1000)
R = point(-5.5, 1.5)
S = point(-2, 1)
T = point(-4, 4)
segment(R, S)
segment(S, T)
segment(T, R)
A = point(-6, -2.5)
D = point(6.5, -2.5)
demidroite(A, D)
@pause(1000)
@instruction("1. On reporte la longueur RS à partir de A : on obtient E.")
E = point(A, longueur=distance(R, S), direction=D) @euclide +arcs
@pause(1000)
@instruction("2. On reporte la longueur ST à partir de E : on obtient F.")
F = point(E, longueur=distance(S, T), direction=D) @euclide +arcs
@pause(1000)
@instruction("3. On reporte la longueur TR à partir de F : on obtient G.")
G = point(F, longueur=distance(T, R), direction=D) @euclide +arcs
@pause(1000)
@instruction("4. On repasse le segment [AG] en couleur.")
segment(A, G, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("AG = RS + ST + TR : la longueur du segment [AG] est le périmètre du triangle RST.")
@pause(2000)
`;

const RIGHT_TRIANGLE = `# Triangle rectangle
@instruction("On veut construire un triangle ABC rectangle en A, avec AB = 5 cm et AC = 3 cm.")
@pause(1000)
@instruction("1. On trace le côté [AB] de 5 cm à la règle graduée.")
A = point(-3, -2)
_e = point(6, -2, visible=faux)
B = point(A, longueur=5, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. Avec l’équerre, on trace la droite perpendiculaire à (AB) qui passe par A.")
p = perpendiculaire(A, B, _e) @equerre
@pause(500)
@instruction("3. Sur cette droite, à la règle graduée, on place C à 3 cm de A.")
_h = point(-3, 3, visible=faux)
C = point(A, longueur=3, direction=_h) @mesure
@pause(1000)
@instruction("4. On trace [AC] et [BC], puis on efface le trait de construction.")
segment(A, C)
segment(B, C)
masque(p)
@pause(1000)
@instruction("On code l’angle droit : ABC est rectangle en A.")
angle(B, A, C, marque="carre")
@pause(2000)
`;

const TRIANGLE_THREE_SIDES = `# Triangle connaissant ses trois longueurs
@instruction("On veut construire un triangle ABC tel que AB = 6 cm, AC = 5 cm et BC = 4 cm.")
@pause(1000)
@instruction("1. On trace le côté [AB] de 6 cm à la règle graduée.")
A = point(-3, 0)
_e = point(6, 0, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. C est à 5 cm de A : on ouvre le compas à 5 cm et, pointe en A, on trace un arc.")
_a1 = arc(A, rayon=5, debut=31.41, fin=51.41) @mesure
@pause(1000)
@instruction("3. C est à 4 cm de B : on ouvre le compas à 4 cm et, pointe en B, on trace un arc qui coupe le premier.")
_a2 = arc(B, rayon=4, debut=114.23, fin=134.23) @mesure
@pause(1000)
@instruction("4. Les deux arcs se coupent en C. On trace [AC] et [BC].")
_c1 = cercle(A, rayon=5, visible=faux)
_c2 = cercle(B, rayon=4, visible=faux)
C = intersection(_c1, _c2, 1)
segment(A, C)
segment(B, C)
@pause(1000)
@instruction("Le triangle ABC a bien pour côtés AB = 6 cm, AC = 5 cm et BC = 4 cm.")
@pause(2000)
`;

const ISOSCELES_TRIANGLE = `# Triangle isocèle
@instruction("On veut construire un triangle ABC isocèle en C, de base AB = 5 cm, avec AC = BC = 4 cm.")
@pause(1000)
@instruction("1. On trace la base [AB] de 5 cm à la règle graduée.")
A = point(-2.5, -1)
_e = point(6, -1, visible=faux)
B = point(A, longueur=5, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. On ouvre le compas à 4 cm et, pointe en A, on trace un arc.")
_a1 = arc(A, rayon=4, debut=41.32, fin=61.32) @mesure
@pause(1000)
@instruction("3. Sans changer l’écartement, pointe en B, on trace un second arc qui coupe le premier.")
arc(B, rayon=4, debut=118.68, fin=138.68)
@pause(1000)
@instruction("4. Les deux arcs se coupent en C. On trace [AC] et [BC].")
_c1 = cercle(A, rayon=4, visible=faux)
_c2 = cercle(B, rayon=4, visible=faux)
C = intersection(_c1, _c2, 1)
segment(A, C)
segment(B, C)
@pause(1000)
@instruction("On code les deux côtés égaux : ABC est isocèle en C.")
marque_segment(A, C)
marque_segment(B, C)
@pause(2000)
`;

const ANGLE_OF_MEASURE = `# Angle de mesure donnée au rapporteur
@instruction("On veut tracer, à partir de la demi-droite [OA), une demi-droite [OB) telle que l’angle AOB mesure 50°.")
@pause(1000)
O = point(-3, -2)
A = point(4, -2)
demidroite(O, A)
@pause(1000)
@instruction("1. On place le centre du rapporteur sur O et le 0 sur [OA). 2. On marque un repère en face de la graduation 50. 3. À la règle, on trace la demi-droite qui part de O et passe par ce repère.")
d = demidroite(O, A, angle=50) @mesure @epure
@pause(1000)
@instruction("4. On nomme B un point de cette demi-droite et on code l’angle.")
B = rotation(A, centre=O, angle=50)
angle(A, O, B)
@pause(1000)
@instruction("L’angle AOB mesure 50°.")
@pause(2000)
`;

const REFLECTION_SET_SQUARE = `# Symétrique d’un point à l’équerre
@instruction("On veut construire le symétrique M′ du point M par rapport à la droite (d), à l’équerre et à la règle graduée.")
@pause(1000)
U = point(-6, -3.5, visible=faux)
V = point(6, 2.5, visible=faux)
d = droite(U, V)
M = point(-2, 3)
@pause(1000)
@instruction("1. À l’équerre, on trace la perpendiculaire à (d) qui passe par M ; elle coupe (d) en H.")
p = perpendiculaire(M, d) @equerre
H = intersection(p, d)
@pause(1000)
@instruction("2. On mesure HM à la règle graduée : 4 cm. On reporte cette longueur de l’autre côté de (d), à partir de H, sur la perpendiculaire.")
_x = symetrie(M, axe=d, visible=faux)
_m = point(H, longueur=distance(H, M), direction=_x) @mesure
texte(_m, "M′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("3. On efface la perpendiculaire et on code la figure : (d) est la médiatrice de [MM′].")
masque(p)
segment(M, _m, trait="tirets")
angle(V, H, M, marque="carre")
marque_segment(M, H, traits=2)
marque_segment(H, _m, traits=2)
@pause(2000)
`;

const TRIANGLE_ANGLE_TWO_SIDES = `# Triangle : un angle et les deux côtés qui l’encadrent
@instruction("On veut construire un triangle ABC tel que AB = 6 cm, AC = 4 cm et l’angle BAC = 40°.")
@pause(1000)
@instruction("1. On trace le côté [AB] de 6 cm à la règle graduée.")
A = point(-3, -2.5)
_e = point(6, -2.5, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. Au rapporteur, on trace la demi-droite d’origine A qui fait un angle de 40° avec [AB).")
d = demidroite(A, B, angle=40) @mesure @epure
@pause(1000)
@instruction("3. Sur cette demi-droite, à la règle graduée, on place C à 4 cm de A.")
_r = rotation(B, centre=A, angle=40, visible=faux)
C = point(A, longueur=4, direction=_r) @mesure
@pause(1000)
@instruction("4. On trace [AC] et [BC], puis on efface ce qui dépasse.")
segment(A, C)
segment(B, C)
masque(d)
angle(B, A, C)
@pause(1000)
@instruction("Le triangle ABC a bien AB = 6 cm, AC = 4 cm et un angle de 40° en A.")
@pause(2000)
`;

const TRIANGLE_SIDE_TWO_ANGLES = `# Triangle : un côté et les deux angles adjacents
@instruction("On veut construire un triangle ABC tel que AB = 6 cm, l’angle BAC = 50° et l’angle ABC = 35°.")
@pause(1000)
@instruction("1. On trace le côté [AB] de 6 cm à la règle graduée.")
A = point(-3, -2.5)
_e = point(6, -2.5, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. Au rapporteur, centre en A, on trace la demi-droite qui fait un angle de 50° avec [AB).")
d = demidroite(A, B, angle=50) @mesure @epure
@pause(1000)
@instruction("3. Au rapporteur, centre en B, on trace la demi-droite qui fait un angle de 35° avec [BA), du même côté.")
d' = demidroite(B, A, angle=-35) @mesure @epure
@pause(1000)
@instruction("4. Les deux demi-droites se coupent en C. On trace [AC] et [BC], puis on efface ce qui dépasse.")
C = intersection(d, d')
segment(A, C)
segment(B, C)
masque(d)
masque(d')
angle(B, A, C)
angle(C, B, A, marque="arcs2")
@pause(1000)
@instruction("Le triangle ABC a bien AB = 6 cm et des angles de 50° en A et de 35° en B.")
@pause(2000)
`;

const REGULAR_POLYGON = `# Polygone régulier au rapporteur
@instruction("On veut construire un pentagone régulier ABCDE inscrit dans un cercle de centre O et de rayon 3 cm.")
@pause(1000)
@instruction("Les cinq sommets partagent le cercle en cinq arcs égaux : chaque angle au centre mesure 360 ÷ 5 = 72°.")
@pause(2500)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, puis on place un premier sommet A sur le cercle.")
O = point(0, 0.5)
c = cercle(O, rayon=3) @mesure
A = point(3, 0.5)
@pause(1000)
@instruction("2. Au rapporteur, centre en O, 0 sur [OA), on trace la demi-droite qui fait 72° avec [OA) : elle coupe le cercle en B.")
d = demidroite(O, A, angle=72) @mesure @epure
B = rotation(A, centre=O, angle=72)
masque(d)
@pause(1000)
@instruction("3. On recommence à partir de [OB), puis de [OC), puis de [OD) : on obtient C, D et E.")
d = demidroite(O, B, angle=72) @mesure @epure
C = rotation(B, centre=O, angle=72)
masque(d)
d = demidroite(O, C, angle=72) @mesure @epure
D = rotation(C, centre=O, angle=72)
masque(d)
d = demidroite(O, D, angle=72) @mesure @epure
E = rotation(D, centre=O, angle=72)
masque(d)
@pause(1000)
@instruction("4. On trace les côtés du pentagone.")
segment(A, B)
segment(B, C)
segment(C, D)
segment(D, E)
segment(E, A)
@pause(1000)
@instruction("Les cinq côtés ont la même longueur : ABCDE est un pentagone régulier.")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, D)
marque_segment(D, E)
marque_segment(E, A)
@pause(2000)
`;

const ROTATION_IMAGE = `# Image d’un point par une rotation
@instruction("On veut construire l’image M′ du point M par la rotation de centre O et d’angle 60°, dans le sens inverse des aiguilles d’une montre.")
@pause(1000)
O = point(-1.5, -2.5)
M = point(3.5, -1)
@pause(1000)
@instruction("M′ est à la même distance de O que M, et l’angle MOM′ mesure 60°.")
@pause(2500)
@instruction("1. On trace [OM]. 2. Au rapporteur, centre en O, 0 sur [OM), on trace la demi-droite qui fait 60° avec [OM).")
segment(O, M, trait="tirets")
d = demidroite(O, M, angle=60) @mesure @epure
@pause(1000)
@instruction("3. On prend au compas l’écartement OM et, pointe en O, on trace un arc qui coupe cette demi-droite : c’est M′.")
_r = rotation(M, centre=O, angle=60, visible=faux)
_m = point(O, longueur=distance(O, M), direction=_r) @euclide +arcs
texte(_m, "M′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("On code : OM = OM′ et l’angle MOM′ mesure 60°.")
segment(O, _m, trait="tirets")
marque_segment(O, M)
marque_segment(O, _m)
angle(M, O, _m)
@pause(2000)
`;

// ===== Constantes : bibliothèque =====

export const LOT_2_CONSTRUCTIONS: ClassicConstruction[] = [
	{
		id: '47a658d7-b55b-417b-8ffd-405cb61e300a',
		title: 'Segment de longueur donnée',
		description:
			'On pose le 0 de la règle graduée sur une extrémité, on marque l’autre extrémité à la graduation voulue, puis on trace le segment.',
		grade: 'CE1',
		group: 'Segment',
		rank: 5,
		dsl: SEGMENT_OF_LENGTH
	},
	{
		id: '57594049-2cd7-4190-8917-9202ca2e9034',
		title: 'Cercle de centre et de rayon donnés',
		description:
			'On ouvre le compas sur la règle graduée, la pointe sur le 0 et la mine sur le rayon, puis on pique en O et on trace le cercle.',
		grade: 'CE2',
		group: 'Cercle',
		rank: 15,
		dsl: CIRCLE_OF_RADIUS
	},
	{
		id: 'b92e0f04-5487-4f7e-b8e7-75296e60a10a',
		title: 'Reporter une longueur au compas',
		description:
			'On prend une longueur au compas sans la mesurer, puis on la reporte sur une demi-droite à partir de son origine.',
		grade: 'CM1',
		group: 'Longueur',
		rank: 25,
		dsl: COPY_LENGTH
	},
	{
		id: 'ad63714a-3cb0-4108-bf2a-17ddf8f70898',
		title: 'Triangle rectangle (côtés de l’angle droit donnés)',
		description:
			'On trace un côté à la règle graduée, l’angle droit à l’équerre, puis on place le troisième sommet à la bonne distance.',
		grade: 'CM1',
		group: 'Triangle',
		rank: 55,
		dsl: RIGHT_TRIANGLE
	},
	{
		id: '72cb038a-9f5e-4801-886a-730085b0a1d0',
		title: 'Reporter les côtés d’un polygone bout à bout (périmètre)',
		description:
			'On reporte au compas les côtés d’un triangle l’un après l’autre sur une demi-droite : le segment obtenu a pour longueur le périmètre.',
		grade: 'CM2',
		group: 'Longueur',
		rank: 58,
		dsl: PERIMETER_END_TO_END
	},
	{
		id: 'fb6f5a28-fdc8-41fc-bb60-72927b818abc',
		title: 'Angle de mesure donnée au rapporteur',
		description:
			'On centre le rapporteur sur le sommet, le 0 sur un côté, on marque un repère en face de la mesure voulue et on trace le second côté.',
		grade: '6',
		group: 'Angle',
		rank: 95,
		dsl: ANGLE_OF_MEASURE
	},
	{
		id: 'f20cd3cf-a67b-419a-b47c-8f90020c6728',
		title: 'Triangle connaissant ses trois longueurs',
		description:
			'On trace un côté à la règle graduée, puis deux arcs au compas, de rayons les deux autres longueurs : ils se coupent au troisième sommet.',
		grade: '6',
		group: 'Triangle',
		rank: 112,
		dsl: TRIANGLE_THREE_SIDES
	},
	{
		id: 'a66be89e-5473-421f-9539-8fe5c42bea72',
		title: 'Triangle isocèle (base et côtés égaux donnés)',
		description:
			'On trace la base, puis deux arcs de même rayon centrés sur ses extrémités : ils se coupent au sommet principal.',
		grade: '6',
		group: 'Triangle',
		rank: 114,
		dsl: ISOSCELES_TRIANGLE
	},
	{
		id: '59055e78-c068-4566-926a-268843734cdb',
		title: 'Symétrique d’un point à l’équerre',
		description:
			'On trace à l’équerre la perpendiculaire à l’axe qui passe par le point, puis on reporte à la règle graduée la même distance de l’autre côté.',
		grade: '6',
		group: 'Symétrie axiale',
		rank: 118,
		dsl: REFLECTION_SET_SQUARE
	},
	{
		id: '5fd68e30-ec60-486f-b21b-64869de5300f',
		title: 'Triangle : un angle et les deux côtés qui l’encadrent',
		description:
			'On trace un côté à la règle graduée, l’angle au rapporteur, puis on place le troisième sommet sur le second côté de l’angle.',
		grade: '5',
		group: 'Triangle',
		rank: 202,
		dsl: TRIANGLE_ANGLE_TWO_SIDES
	},
	{
		id: '6aaec69e-5380-40fa-837d-a94d3930ae06',
		title: 'Triangle : un côté et les deux angles adjacents',
		description:
			'On trace le côté à la règle graduée, puis un angle au rapporteur à chaque extrémité : les deux demi-droites se coupent au troisième sommet.',
		grade: '5',
		group: 'Triangle',
		rank: 204,
		dsl: TRIANGLE_SIDE_TWO_ANGLES
	},
	{
		id: 'c2208533-7cf1-4d0b-ac3d-46ff210ec6f2',
		title: 'Polygone régulier au rapporteur (angle 360°/n)',
		description:
			'On trace un cercle, puis on reporte au rapporteur des angles au centre de 360° ÷ n : les points obtenus sur le cercle sont les sommets.',
		grade: '5',
		group: 'Polygone régulier',
		rank: 206,
		dsl: REGULAR_POLYGON
	},
	{
		id: '36652b8a-f24d-4fe0-bd90-445763bc4199',
		title: 'Image d’un point par une rotation',
		description:
			'On trace au rapporteur la demi-droite qui fait l’angle de la rotation, puis on y reporte au compas la distance du centre au point.',
		grade: '3',
		group: 'Rotation',
		// 260 à l'arrivée (20261210054755) ; 400 depuis le lot 3, pour laisser la place
		// aux constructions de 4e (migration de publication du lot 3).
		rank: 400,
		dsl: ROTATION_IMAGE
	}
];
