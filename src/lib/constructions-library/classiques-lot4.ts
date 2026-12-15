/**
 * Les 21 constructions du lot 4 de la bibliothèque `/constructions` : art,
 * curiosités et constructions rares.
 *
 * Chantier constructions-bibliotheque, lot 4 (journal § 14 : liste validée par
 * David le 2026-12-10). Sept pages du programme : la rosace à six pétales en 6e ;
 * ogive, rosace trilobée, triangle de Reuleaux, entrelacs, droite d’Euler et cercle
 * des neuf points en 5e (`cycle-4/5-espace.md:63,113-116`, prolongements ; Euler et
 * neuf points passés en 5e par David). Les quatorze autres hors programme : niveau
 * `null`, rangées sous « Pour aller plus loin », à partir du rang 500.
 *
 * Mêmes conventions que `classiques.ts`, `classiques-lot2.ts` et `classiques-lot3.ts`.
 * Rosaces, trilobe, Reuleaux, ogive et entrelacs : zones coloriées par `zone(…)`
 * (outil n° 120), couleur par défaut, dans une dernière étape « On colorie … »,
 * après tous les gestes au compas.
 */

import type { ClassicConstruction } from './classiques.ts';

// ===== Constantes : scripts =====

const ROSETTE = `# Rosace à six pétales
@instruction("On veut tracer une rosace à six pétales avec le compas seul, sans jamais changer son écartement.")
@pause(1000)
O = point(0, 0)
A = point(3, 0)
@pause(1000)
@instruction("1. Pointe en O, on écarte le compas jusqu’à A et on trace le cercle de centre O qui passe par A.")
c = cercle(O, passant=A)
@pause(1000)
@instruction("2. Sans changer l’écartement, pointe en A, on trace un arc à l’intérieur du cercle : il passe par O et coupe le cercle en B et en F.")
arcA = arc(A, rayon=3, debut=120, fin=240)
B = rotation(A, centre=O, angle=60)
F = rotation(A, centre=O, angle=-60)
@pause(1000)
@instruction("3. Même écartement, pointe en B : l’arc passe par O et par A, et coupe le cercle en C.")
arcB = arc(B, rayon=3, debut=180, fin=300)
C = rotation(A, centre=O, angle=120)
@pause(1000)
@instruction("4. On recommence en C, qui donne D, puis en D, qui donne E.")
arcC = arc(C, rayon=3, debut=240, fin=360)
D = rotation(A, centre=O, angle=180)
arcD = arc(D, rayon=3, debut=-60, fin=60)
E = rotation(A, centre=O, angle=240)
@pause(1000)
@instruction("5. On termine par les arcs de centres E et F : chaque arc retombe sur des points déjà construits.")
arcE = arc(E, rayon=3, debut=0, fin=120)
arcF = arc(F, rayon=3, debut=60, fin=180)
@pause(1000)
@instruction("6. On colorie les six pétales.")
@vitesse(5)
zone(O, arcF, A, arcB)
zone(O, arcA, B, arcC)
zone(O, arcB, C, arcD)
zone(O, arcC, D, arcE)
zone(O, arcD, E, arcF)
zone(O, arcE, F, arcA)
@vitesse(1)
@pause(1000)
@instruction("Les six arcs dessinent six pétales qui se rejoignent en O ; leurs pointes A, B, C, D, E, F forment un hexagone régulier.")
@pause(2000)
`;

const OGIVE = `# Ogive (arc brisé équilatéral)
@instruction("On veut tracer une ogive, l’arc brisé des cathédrales gothiques, au-dessus de l’ouverture [AB].")
@pause(1000)
A = point(-3, -2)
B = point(3, -2)
_p = point(-3, -4.5, visible=faux)
_q = point(3, -4.5, visible=faux)
segment(A, _p, epaisseur=2)
segment(B, _q, epaisseur=2)
segment(A, B, trait="tirets")
@pause(1000)
@instruction("Chaque moitié de l’ogive est un arc de cercle centré à l’autre pied de l’arc, de rayon AB.")
@pause(2500)
@instruction("1. Pointe en A, écartement AB, on trace l’arc qui part de B et qui monte vers la gauche.")
arcA = arc(A, rayon=6, debut=0, fin=60, epaisseur=2)
@pause(1000)
@instruction("2. Même écartement, pointe en B, on trace l’arc qui part de A et qui monte vers la droite. Les deux arcs se coupent en C, la clé de l’ogive.")
arcB = arc(B, rayon=6, debut=120, fin=180, epaisseur=2)
C = rotation(B, centre=A, angle=60)
@pause(1000)
@instruction("3. On trace [AC] et [BC] en tirets : AC = BC = AB, le triangle ABC est équilatéral.")
segment(A, C, trait="tirets")
segment(B, C, trait="tirets")
marque_segment(A, B)
marque_segment(B, C)
marque_segment(C, A)
@pause(1000)
@instruction("4. On colorie l’ogive, au-dessus de [AB].")
zone(A, B, arcA, C, arcB)
@pause(1000)
@instruction("L’ogive s’inscrit dans un triangle équilatéral : c’est l’arc brisé « en tiers-point » des bâtisseurs gothiques.")
@pause(2000)
`;

const TREFOIL = `# Rosace trilobée
@instruction("On veut tracer une rosace trilobée : trois lobes qui se touchent, inscrits dans un cercle.")
@pause(1000)
A = point(-1.8, -1.1)
B = point(1.8, -1.1)
@pause(1000)
@instruction("1. Au compas, on construit le triangle équilatéral ABC.")
t = triangle_equilateral(A, B) @euclide
C = sommet(t, 3)
@pause(1000)
@instruction("2. À la règle graduée, on place les milieux K de [AB], I de [BC] et J de [CA].")
K = milieu(A, B) @mesure
I = milieu(B, C) @mesure
J = milieu(C, A) @mesure
@pause(1000)
@instruction("3. Pointe en A, écartement AK, on trace le lobe : un grand arc de K à J, à l’extérieur du triangle.")
lobeA = arc(J, A, K, epaisseur=2)
@pause(1000)
@instruction("4. Même écartement, on trace le lobe de centre B, de I à K, puis celui de centre C, de J à I. Deux lobes voisins se touchent au milieu d’un côté.")
lobeB = arc(K, B, I, epaisseur=2)
lobeC = arc(I, C, J, epaisseur=2)
@pause(1000)
@instruction("5. On trace les médianes [AI] et [CK] : elles se coupent en O, le centre de la rosace.")
segment(A, I, trait="tirets")
segment(C, K, trait="tirets")
O = intersection(droite(A, I, visible=faux), droite(C, K, visible=faux))
@pause(1000)
@instruction("6. La demi-droite [OC) coupe le lobe de centre C en T. Pointe en O, écartement OT, on trace le cercle : il touche les trois lobes.")
_t = homothetie(C, centre=O, rapport=3, visible=faux)
T = point(C, longueur=distance(C, J), direction=_t)
segment(O, T, trait="tirets")
cercle(O, passant=T, epaisseur=2)
@pause(1000)
@instruction("7. On colorie les trois lobes, à l’extérieur du triangle.")
@vitesse(5)
zone(J, lobeA, K, A)
zone(K, lobeB, I, B)
zone(I, lobeC, J, C)
@vitesse(1)
@pause(1000)
@instruction("Par symétrie, le cercle touche aussi les lobes de centres A et B : la rosace trilobée est terminée.")
@pause(2000)
`;

const REULEAUX = `# Triangle de Reuleaux
@instruction("On veut tracer un triangle de Reuleaux : une figure qui roule entre deux droites parallèles en les touchant toujours, comme un cercle.")
@pause(1000)
A = point(-2.5, -2.2)
B = point(2.5, -2.2)
@pause(1000)
@instruction("1. Au compas, on construit le triangle équilatéral ABC de côté AB = 5 cm.")
t = triangle_equilateral(A, B) @euclide
C = sommet(t, 3)
@pause(1000)
@instruction("2. Pointe en A, écartement AB, on trace l’arc de B à C.")
arcA = arc(B, A, C, epaisseur=2)
@pause(1000)
@instruction("3. Même écartement, pointe en B, l’arc de C à A ; pointe en C, l’arc de A à B.")
arcB = arc(C, B, A, epaisseur=2)
arcC = arc(A, C, B, epaisseur=2)
@pause(1000)
@instruction("4. Sa largeur ne dépend pas de la direction : entre deux droites parallèles qui le touchent, l’écart vaut toujours 5 cm. Horizontalement, elles passent par C et par L, le bas de l’arc de centre C.")
L = point(C, longueur=5, angle=270)
_c = point(C, longueur=4, angle=0, visible=faux)
_l = point(L, longueur=4, angle=0, visible=faux)
droite(C, _c, trait="tirets")
droite(L, _l, trait="tirets")
@pause(1000)
@instruction("5. Verticalement, elles passent par A et par B : l’écart vaut encore AB = 5 cm.")
_a = point(-2.5, 3, visible=faux)
_b = point(2.5, 3, visible=faux)
droite(A, _a, trait="tirets")
droite(B, _b, trait="tirets")
@pause(1000)
@instruction("6. On colorie le triangle de Reuleaux.")
zone(A, arcC, B, arcA, C, arcB)
@pause(1000)
@instruction("Le triangle de Reuleaux a une largeur constante, égale au côté du triangle équilatéral.")
@pause(2000)
`;

const INTERLACE = `# Entrelacs de rosaces hexagonales
@instruction("On veut dessiner un motif de rosaces à six pétales qui se touchent par la pointe de leurs pétales, avec le compas seul.")
@pause(1000)
O = point(0, 0)
A = point(1.5, 0)
@pause(1000)
@instruction("1. On trace la rosace de centre O, comme la rosace à six pétales : le cercle de centre O qui passe par A, puis les six arcs de même écartement.")
cercle(O, passant=A)
arcO0 = arc(A, rayon=1.5, debut=120, fin=240)
B = rotation(A, centre=O, angle=60)
F = rotation(A, centre=O, angle=-60)
arcO1 = arc(B, rayon=1.5, debut=180, fin=300)
C = rotation(A, centre=O, angle=120)
arcO2 = arc(C, rayon=1.5, debut=240, fin=360)
D = rotation(A, centre=O, angle=180)
arcO3 = arc(D, rayon=1.5, debut=-60, fin=60)
E = rotation(A, centre=O, angle=240)
arcO4 = arc(E, rayon=1.5, debut=0, fin=120)
arcO5 = arc(F, rayon=1.5, debut=60, fin=180)
@pause(1000)
@instruction("2. On prolonge [OA] : pointe en A, même écartement, on reporte OA au-delà de A. On obtient P, le centre d’une rosace voisine.")
_x = point(O, longueur=4.5, angle=0, visible=faux)
P = point(A, longueur=distance(O, A), direction=_x) @euclide
@pause(1000)
@instruction("3. On trace la rosace de centre P : son cercle passe par A, où la pointe d’un de ses pétales touche celle d’un pétale de la rosace de centre O.")
cercle(P, passant=A)
_p0 = point(P, longueur=1.5, angle=0, visible=faux)
arcP0 = arc(_p0, rayon=1.5, debut=120, fin=240)
_p1 = point(P, longueur=1.5, angle=60, visible=faux)
arcP1 = arc(_p1, rayon=1.5, debut=180, fin=300)
_p2 = point(P, longueur=1.5, angle=120, visible=faux)
arcP2 = arc(_p2, rayon=1.5, debut=240, fin=360)
arcP3 = arc(A, rayon=1.5, debut=-60, fin=60)
_p4 = point(P, longueur=1.5, angle=240, visible=faux)
arcP4 = arc(_p4, rayon=1.5, debut=0, fin=120)
_p5 = point(P, longueur=1.5, angle=300, visible=faux)
arcP5 = arc(_p5, rayon=1.5, debut=60, fin=180)
@pause(1000)
@instruction("4. On recommence à partir de C, puis de E : les centres R et T de deux nouvelles rosaces, qui touchent elles aussi la rosace de centre O.")
@vitesse(2)
_x = point(O, longueur=4.5, angle=120, visible=faux)
R = point(C, longueur=distance(O, C), direction=_x) @euclide
cercle(R, passant=C)
_r0 = point(R, longueur=1.5, angle=0, visible=faux)
arcR0 = arc(_r0, rayon=1.5, debut=120, fin=240)
_r1 = point(R, longueur=1.5, angle=60, visible=faux)
arcR1 = arc(_r1, rayon=1.5, debut=180, fin=300)
_r2 = point(R, longueur=1.5, angle=120, visible=faux)
arcR2 = arc(_r2, rayon=1.5, debut=240, fin=360)
_r3 = point(R, longueur=1.5, angle=180, visible=faux)
arcR3 = arc(_r3, rayon=1.5, debut=-60, fin=60)
_r4 = point(R, longueur=1.5, angle=240, visible=faux)
arcR4 = arc(_r4, rayon=1.5, debut=0, fin=120)
arcR5 = arc(C, rayon=1.5, debut=60, fin=180)
_x = point(O, longueur=4.5, angle=240, visible=faux)
T = point(E, longueur=distance(O, E), direction=_x) @euclide
cercle(T, passant=E)
_t0 = point(T, longueur=1.5, angle=0, visible=faux)
arcT0 = arc(_t0, rayon=1.5, debut=120, fin=240)
arcT1 = arc(E, rayon=1.5, debut=180, fin=300)
_t2 = point(T, longueur=1.5, angle=120, visible=faux)
arcT2 = arc(_t2, rayon=1.5, debut=240, fin=360)
_t3 = point(T, longueur=1.5, angle=180, visible=faux)
arcT3 = arc(_t3, rayon=1.5, debut=-60, fin=60)
_t4 = point(T, longueur=1.5, angle=240, visible=faux)
arcT4 = arc(_t4, rayon=1.5, debut=0, fin=120)
_t5 = point(T, longueur=1.5, angle=300, visible=faux)
arcT5 = arc(_t5, rayon=1.5, debut=60, fin=180)
@vitesse(1)
@pause(1000)
@instruction("5. On colorie les pétales des quatre rosaces.")
@vitesse(5)
zone(O, arcO5, A, arcO1)
zone(O, arcO0, B, arcO2)
zone(O, arcO1, C, arcO3)
zone(O, arcO2, D, arcO4)
zone(O, arcO3, E, arcO5)
zone(O, arcO4, F, arcO0)
zone(P, arcP5, _p0, arcP1)
zone(P, arcP0, _p1, arcP2)
zone(P, arcP1, _p2, arcP3)
zone(P, arcP2, A, arcP4)
zone(P, arcP3, _p4, arcP5)
zone(P, arcP4, _p5, arcP0)
zone(R, arcR5, _r0, arcR1)
zone(R, arcR0, _r1, arcR2)
zone(R, arcR1, _r2, arcR3)
zone(R, arcR2, _r3, arcR4)
zone(R, arcR3, _r4, arcR5)
zone(R, arcR4, C, arcR0)
zone(T, arcT5, _t0, arcT1)
zone(T, arcT0, E, arcT2)
zone(T, arcT1, _t2, arcT3)
zone(T, arcT2, _t3, arcT4)
zone(T, arcT3, _t4, arcT5)
zone(T, arcT4, _t5, arcT0)
@vitesse(1)
@pause(1000)
@instruction("Les rosaces se touchent par la pointe de leurs pétales. En continuant à partir des autres pointes, on agrandit le motif autant qu’on veut.")
@pause(2000)
`;

const SQUARE_ROOT = `# Racine carrée d’une longueur
@instruction("On veut construire, à la règle et au compas, un segment de longueur √6 cm.")
@pause(1000)
@instruction("Idée : dans un demi-cercle de diamètre [AC], si B est sur [AC] et D sur le demi-cercle à la verticale de B, alors BD² = BA × BC. Avec BA = 6 cm et BC = 1 cm, on obtient BD = √6 cm.")
@pause(3500)
@instruction("1. À la règle graduée, on place A, puis B à 6 cm de A et C à 1 cm de B, sur une même droite.")
A = point(-4, -1.5)
_e = point(6, -1.5, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
C = point(B, longueur=1, direction=_e) @mesure
segment(A, C)
@pause(1000)
@instruction("2. À la règle graduée, on place le milieu O de [AC] : AC = 7 cm, donc AO = 3,5 cm.")
O = milieu(A, C) @mesure
@pause(1000)
@instruction("3. Pointe en O, écartement OA, on trace le demi-cercle de diamètre [AC].")
arc(C, O, A)
@pause(1000)
@instruction("4. À l’équerre, on trace la perpendiculaire à (AC) qui passe par B : elle coupe le demi-cercle en D.")
p = perpendiculaire(B, A, C) @equerre
_k = cercle(O, passant=A, visible=faux)
D = intersection(p, _k, 2)
masque(p)
@pause(1000)
@instruction("5. On trace [BD] et on code l’angle droit. Le triangle ADC est rectangle en D : BD² = BA × BC = 6 × 1 = 6.")
segment(B, D, couleur="rouge", epaisseur=2)
angle(C, B, D, marque="carre")
segment(A, D, trait="tirets")
segment(C, D, trait="tirets")
@pause(1000)
@instruction("BD = √6 cm, soit environ 2,45 cm. Avec BA = a et BC = 1, la même figure donne √a pour n’importe quelle longueur a.")
@pause(2000)
`;

const THEODORUS = `# Spirale de Théodore
@instruction("On veut construire la spirale de Théodore : des triangles rectangles accolés dont les hypoténuses mesurent √2, √3, √4… jusqu’à √17 cm.")
@pause(1000)
O = point(-0.7, 0.8)
_e = point(6, 0.8, visible=faux)
@pause(1000)
@instruction("1. À la règle graduée, on place A à 1 cm de O et on trace [OA].")
A = point(O, longueur=1, direction=_e) @mesure
segment(O, A)
@pause(1000)
@instruction("2. À l’équerre, on trace la perpendiculaire à (OA) en A. À la règle graduée, on y place un point à 1 cm de A.")
p = perpendiculaire(A, O, _e) @equerre @epure
_d = rotation(O, centre=A, angle=-90, visible=faux)
_p2 = point(A, longueur=1, direction=_d) @mesure
masque(p)
segment(A, _p2)
@pause(1000)
@instruction("3. Le triangle est rectangle en A : on code l’angle droit, puis on trace l’hypoténuse. D’après le théorème de Pythagore, elle mesure √(1² + 1²) = √2 cm.")
segment(O, _p2, couleur="rouge")
texte(_p2, "√2", dx=0.32, dy=0.32)
angle(O, A, _p2, marque="carre")
@pause(1000)
@instruction("4. On recommence sur l’hypoténuse : perpendiculaire à l’équerre, 1 cm à la règle. La nouvelle hypoténuse mesure √(2 + 1) = √3 cm.")
_z = homothetie(_p2, centre=O, rapport=2, visible=faux)
q = perpendiculaire(_p2, O, _z) @equerre @epure
_d = rotation(O, centre=_p2, angle=-90, visible=faux)
_p3 = point(_p2, longueur=1, direction=_d) @mesure
masque(q)
segment(_p2, _p3)
segment(O, _p3, couleur="rouge")
texte(_p3, "√3", dx=0.08, dy=0.44)
angle(O, _p2, _p3, marque="carre")
@pause(1000)
@instruction("5. On continue de la même façon : chaque triangle ajoute 1 sous la racine, jusqu’à √17. Tous les triangles sont rectangles ; pour ne pas surcharger la figure, seuls les deux premiers angles droits sont codés.")
@vitesse(5)
_d = rotation(O, centre=_p3, angle=-90, visible=faux)
_p4 = point(_p3, longueur=1, direction=_d)
segment(_p3, _p4)
segment(O, _p4, couleur="rouge")
texte(_p4, "√4", dx=-0.16, dy=0.42)
_d = rotation(O, centre=_p4, angle=-90, visible=faux)
_p5 = point(_p4, longueur=1, direction=_d)
segment(_p4, _p5)
segment(O, _p5, couleur="rouge")
texte(_p5, "√5", dx=-0.33, dy=0.31)
_d = rotation(O, centre=_p5, angle=-90, visible=faux)
_p6 = point(_p5, longueur=1, direction=_d)
segment(_p5, _p6)
segment(O, _p6, couleur="rouge")
texte(_p6, "√6", dx=-0.43, dy=0.15)
_d = rotation(O, centre=_p6, angle=-90, visible=faux)
_p7 = point(_p6, longueur=1, direction=_d)
segment(_p6, _p7)
segment(O, _p7, couleur="rouge")
texte(_p7, "√7", dx=-0.45, dy=-0.02)
_d = rotation(O, centre=_p7, angle=-90, visible=faux)
_p8 = point(_p7, longueur=1, direction=_d)
segment(_p7, _p8)
segment(O, _p8, couleur="rouge")
texte(_p8, "√8", dx=-0.41, dy=-0.18)
_d = rotation(O, centre=_p8, angle=-90, visible=faux)
_p9 = point(_p8, longueur=1, direction=_d)
segment(_p8, _p9)
segment(O, _p9, couleur="rouge")
texte(_p9, "√9", dx=-0.33, dy=-0.31)
_d = rotation(O, centre=_p9, angle=-90, visible=faux)
_p10 = point(_p9, longueur=1, direction=_d)
segment(_p9, _p10)
segment(O, _p10, couleur="rouge")
texte(_p10, "√10", dx=-0.21, dy=-0.40)
_d = rotation(O, centre=_p10, angle=-90, visible=faux)
_p11 = point(_p10, longueur=1, direction=_d)
segment(_p10, _p11)
segment(O, _p11, couleur="rouge")
texte(_p11, "√11", dx=-0.08, dy=-0.44)
_d = rotation(O, centre=_p11, angle=-90, visible=faux)
_p12 = point(_p11, longueur=1, direction=_d)
segment(_p11, _p12)
segment(O, _p12, couleur="rouge")
texte(_p12, "√12", dx=0.05, dy=-0.45)
_d = rotation(O, centre=_p12, angle=-90, visible=faux)
_p13 = point(_p12, longueur=1, direction=_d)
segment(_p12, _p13)
segment(O, _p13, couleur="rouge")
texte(_p13, "√13", dx=0.17, dy=-0.42)
_d = rotation(O, centre=_p13, angle=-90, visible=faux)
_p14 = point(_p13, longueur=1, direction=_d)
segment(_p13, _p14)
segment(O, _p14, couleur="rouge")
texte(_p14, "√14", dx=0.28, dy=-0.36)
_d = rotation(O, centre=_p14, angle=-90, visible=faux)
_p15 = point(_p14, longueur=1, direction=_d)
segment(_p14, _p15)
segment(O, _p15, couleur="rouge")
texte(_p15, "√15", dx=0.36, dy=-0.27)
_d = rotation(O, centre=_p15, angle=-90, visible=faux)
_p16 = point(_p15, longueur=1, direction=_d)
segment(_p15, _p16)
segment(O, _p16, couleur="rouge")
texte(_p16, "√16", dx=0.41, dy=-0.18)
_d = rotation(O, centre=_p16, angle=-90, visible=faux)
_p17 = point(_p16, longueur=1, direction=_d)
segment(_p16, _p17)
segment(O, _p17, couleur="rouge")
texte(_p17, "√17", dx=0.44, dy=-0.07)
@vitesse(1)
@pause(1000)
@instruction("Les hypoténuses mesurent √2, √3, 2, √5… : √4 = 2, √9 = 3 et √16 = 4 tombent juste. Après 16 triangles, la spirale a presque fait un tour.")
@pause(2000)
`;

const FOUR_CENTRE_SPIRAL = `# Spirale à quatre centres
@instruction("On veut tracer une spirale avec des quarts de cercle qui se raccordent, en piquant le compas tour à tour sur les quatre sommets d’un petit carré.")
@pause(1000)
A = point(-0.9, -0.9)
B = point(-0.3, -0.9)
C = point(-0.3, -0.3)
D = point(-0.9, -0.3)
style(A, etiquette="gauche")
style(B, etiquette="droite")
style(C, etiquette="droite")
style(D, etiquette="gauche")
polygone(A, B, C, D)
@pause(1000)
@instruction("1. On prolonge les côtés du carré ABCD, toujours dans le même sens de rotation : [BA) au-delà de A, [CB) au-delà de B, [DC) au-delà de C, [AD) au-delà de D.")
demidroite(B, A, trait="tirets")
demidroite(C, B, trait="tirets")
demidroite(D, C, trait="tirets")
demidroite(A, D, trait="tirets")
@pause(1000)
@instruction("2. Pointe en A, écartement AD, on trace un quart de cercle de D jusqu’à la demi-droite qui prolonge [BA].")
_x1 = point(A, longueur=0.6, angle=180, visible=faux)
arc(D, A, _x1, epaisseur=2)
@pause(1000)
@instruction("3. Pointe en B, on ouvre le compas jusqu’au bout de l’arc et on trace le quart de cercle suivant ; puis pointe en C, puis en D. Chaque fois, le rayon augmente d’un côté du carré.")
_x2 = point(B, longueur=1.2, angle=270, visible=faux)
arc(_x1, B, _x2, epaisseur=2)
_x3 = point(C, longueur=1.8, angle=0, visible=faux)
arc(_x2, C, _x3, epaisseur=2)
_x4 = point(D, longueur=2.4, angle=90, visible=faux)
arc(_x3, D, _x4, epaisseur=2)
@pause(1000)
@instruction("4. On continue en reprenant A, B, C, D : la spirale fait un deuxième tour.")
_x5 = point(A, longueur=3.0, angle=180, visible=faux)
arc(_x4, A, _x5, epaisseur=2)
_x6 = point(B, longueur=3.6, angle=270, visible=faux)
arc(_x5, B, _x6, epaisseur=2)
_x7 = point(C, longueur=4.2, angle=0, visible=faux)
arc(_x6, C, _x7, epaisseur=2)
_x8 = point(D, longueur=4.8, angle=90, visible=faux)
arc(_x7, D, _x8, epaisseur=2)
@pause(1000)
@instruction("Les quarts de cercle se raccordent sans cassure : deux arcs voisins ont leurs centres alignés avec leur point commun.")
@pause(2000)
`;

const FOUR_CENTRE_OVAL = `# Ovale à quatre centres
@instruction("On veut tracer un ovale avec quatre arcs de cercle qui se raccordent, à partir de deux cercles de même rayon.")
@pause(1000)
A = point(-1.5, 0)
B = point(1.5, 0)
@pause(1000)
@instruction("1. Pointe en A, on trace le cercle qui passe par B ; pointe en B, le cercle qui passe par A. Ils se coupent en C et en D.")
cercle(A, passant=B, trait="tirets")
cercle(B, passant=A, trait="tirets")
C = rotation(B, centre=A, angle=60)
D = rotation(B, centre=A, angle=-60)
@pause(1000)
@instruction("2. On trace les droites (CA) et (CB) : elles recoupent les cercles en E et en F. De même, (DA) et (DB) les recoupent en G et en H.")
E = symetrie(C, centre=A)
F = symetrie(C, centre=B)
G = symetrie(D, centre=A)
H = symetrie(D, centre=B)
segment(C, E, trait="tirets")
segment(C, F, trait="tirets")
segment(D, G, trait="tirets")
segment(D, H, trait="tirets")
@pause(1000)
@instruction("3. On repasse les arcs des deux cercles : de G à E autour de A, de F à H autour de B.")
arc(G, A, E, epaisseur=3, couleur="bleu")
arc(F, B, H, epaisseur=3, couleur="bleu")
@pause(1000)
@instruction("4. Pointe en C, écartement CE, on trace l’arc de E à F ; pointe en D, écartement DH, l’arc de H à G.")
arc(E, C, F, epaisseur=3, couleur="bleu")
arc(H, D, G, epaisseur=3, couleur="bleu")
@pause(1000)
@instruction("Les quatre arcs se raccordent en E, F, G, H : chaque fois, les deux centres et le point de raccord sont alignés. L’ovale a deux axes de symétrie, (AB) et (CD).")
@pause(2000)
`;

const GOLDEN_SECTION = `# Section dorée d’un segment et rectangle d’or
@instruction("On veut partager le segment [AB] selon la section dorée, puis construire un rectangle d’or.")
@pause(1000)
@instruction("Le point S partage [AB] selon la section dorée quand AB/AS = AS/SB. Ce rapport est le nombre d’or φ = (1 + √5)/2 ≈ 1,618.")
@pause(3500)
@instruction("1. À la règle graduée, on trace [AB] de 8 cm.")
A = point(-4, -0.5)
_e = point(6, -0.5, visible=faux)
B = point(A, longueur=8, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. À l’équerre, on trace la perpendiculaire à (AB) en B. À la règle graduée, on y place C, sous B, à 4 cm : BC = AB/2.")
p = perpendiculaire(B, A, _e) @equerre
_c = point(4, -6, visible=faux)
C = point(B, longueur=4, direction=_c) @mesure
segment(B, C, trait="tirets")
segment(A, C, trait="tirets")
@pause(1000)
@instruction("3. Pointe en C, écartement CB, on trace un arc qui coupe [AC] en D.")
arc(C, rayon=4, debut=85, fin=160)
D = point(C, longueur=4, direction=A)
@pause(1000)
@instruction("4. Pointe en A, écartement AD, on trace un arc qui coupe [AB] en S.")
S = point(A, longueur=distance(A, D), direction=B) @euclide
@pause(1000)
@instruction("S partage [AB] selon la section dorée : AS = 4√5 − 4 ≈ 4,94 cm et AB/AS = AS/SB = φ.")
@pause(2500)
@instruction("5. Rectangle d’or : à l’équerre, on trace la perpendiculaire à (AB) en A ; au compas, on reporte AS au-dessus de A et au-dessus de B. On obtient E et F.")
q = perpendiculaire(A, B, _e) @equerre
_u = point(-4, 5, visible=faux)
E = point(A, longueur=distance(A, S), direction=_u) @euclide
_v = point(4, 5, visible=faux)
F = point(B, longueur=distance(A, S), direction=_v) @euclide
@pause(1000)
@instruction("6. On trace les côtés du rectangle ABFE et on efface les perpendiculaires.")
masque(p)
masque(q)
polygone(A, B, F, E, couleur="orange", epaisseur=2)
@pause(1000)
@instruction("Le rapport de la longueur à la largeur vaut AB/AE = AB/AS = φ : ABFE est un rectangle d’or.")
@pause(2000)
`;

const GOLDEN_SPIRAL = `# Spirale d’or
@instruction("On veut tracer la spirale d’or : des quarts de cercle dans les carrés qu’on découpe, l’un après l’autre, dans un rectangle d’or.")
@pause(1000)
A = point(-3 * (1 + sqrt(5)) / 2, -3)
E = point(3 * (1 + sqrt(5)) / 2, -3)
F = point(3 * (1 + sqrt(5)) / 2, 3)
D = point(-3 * (1 + sqrt(5)) / 2, 3)
polygone(A, E, F, D)
@pause(1000)
@instruction("Le rectangle AEFD est un rectangle d’or (page « Section dorée d’un segment ») : AE/AD = φ ≈ 1,618. Si on en retire un carré, il reste encore un rectangle d’or.")
@pause(3500)
@instruction("1. Au compas, on reporte AD sur [AE] à partir de A, puis sur [DF] à partir de D : on obtient B et C. ABCD est un carré.")
B = point(A, longueur=distance(A, D), direction=E) @euclide
C = point(D, longueur=distance(D, A), direction=F) @euclide
segment(B, C)
@pause(1000)
@instruction("2. Dans le rectangle restant BEFC, on reporte de même FC à partir de F et de C : on obtient le carré CFGH.")
G = point(F, longueur=distance(F, C), direction=E) @euclide
H = point(C, longueur=distance(C, F), direction=B) @euclide
segment(H, G)
@pause(1000)
@instruction("3. On continue en tournant : le carré GEIJ, puis le carré IKLB, puis le carré HLMN.")
@vitesse(2)
I = point(E, longueur=distance(E, G), direction=B) @euclide
J = point(G, longueur=distance(G, E), direction=H) @euclide
segment(I, J)
K = point(I, longueur=distance(I, B), direction=J) @euclide
L = point(B, longueur=distance(B, I), direction=H) @euclide
segment(L, K)
M = point(L, longueur=distance(L, H), direction=K) @euclide
N = point(H, longueur=distance(H, L), direction=J) @euclide
segment(M, N)
@vitesse(1)
@pause(1000)
@instruction("4. Dans chaque carré, on trace un quart de cercle centré sur un sommet : pointe en B de A à C, en H de C à G, en J de G à I, en K de I à L, en M de L à N.")
arc(C, B, A, epaisseur=2, couleur="orange")
arc(G, H, C, epaisseur=2, couleur="orange")
arc(I, J, G, epaisseur=2, couleur="orange")
arc(L, K, I, epaisseur=2, couleur="orange")
arc(N, M, L, epaisseur=2, couleur="orange")
@pause(1000)
@instruction("Les quarts de cercle se raccordent en une spirale ; chaque carré est φ fois plus petit que le précédent, et on pourrait continuer sans fin.")
@pause(2000)
`;

const DURER_HEPTAGON = `# Heptagone approché de Dürer
@instruction("On veut construire un heptagone (sept côtés) presque régulier inscrit dans un cercle, par la méthode d’Albrecht Dürer (1525). Elle est approchée : un heptagone régulier exact ne se construit pas à la règle et au compas.")
@pause(1000)
O = point(0, 0)
@pause(1000)
@instruction("1. On trace le cercle de centre O et de rayon 3,5 cm, et un diamètre [DA].")
c = cercle(O, rayon=3.5) @mesure
A = point(3.5, 0)
D = point(-3.5, 0)
segment(D, A, trait="tirets")
@pause(1000)
@instruction("2. Pointe en A, écartement AO, on trace un arc qui passe par O et coupe le cercle en B et en C.")
arc(A, rayon=3.5, debut=120, fin=240)
B = rotation(A, centre=O, angle=60)
C = rotation(A, centre=O, angle=-60)
@pause(1000)
@instruction("3. On trace [BC], un côté du triangle équilatéral inscrit : il coupe [OA] en son milieu M.")
segment(B, C)
M = intersection(droite(B, C, visible=faux), droite(D, A, visible=faux))
@pause(1000)
@instruction("Dürer prend BM, la moitié de ce côté, comme côté de l’heptagone : BM ≈ 3,031 cm, au lieu de 3,037 cm pour l’heptagone régulier, soit 0,2 % de moins.")
segment(B, M, couleur="rouge", epaisseur=2)
@pause(3000)
@instruction("4. On prend au compas l’écartement BM et, pointe en D, on le reporte sur le cercle : on obtient E.")
_r = rotation(D, centre=O, angle=51.3178, visible=faux)
E = point(D, longueur=distance(B, M), direction=_r) @euclide
@pause(1000)
@instruction("5. Même écartement, on continue : F, G, H, I puis J.")
@vitesse(2)
_r = rotation(E, centre=O, angle=51.3178, visible=faux)
F = point(E, longueur=distance(B, M), direction=_r) @euclide
_r = rotation(F, centre=O, angle=51.3178, visible=faux)
G = point(F, longueur=distance(B, M), direction=_r) @euclide
_r = rotation(G, centre=O, angle=51.3178, visible=faux)
H = point(G, longueur=distance(B, M), direction=_r) @euclide
_r = rotation(H, centre=O, angle=51.3178, visible=faux)
I = point(H, longueur=distance(B, M), direction=_r) @euclide
_r = rotation(I, centre=O, angle=51.3178, visible=faux)
J = point(I, longueur=distance(B, M), direction=_r) @euclide
@vitesse(1)
@pause(1000)
@instruction("6. On trace l’heptagone DEFGHIJ.")
polygone(D, E, F, G, H, I, J, couleur="bleu", epaisseur=2)
@pause(1000)
@instruction("Six côtés mesurent BM ; le septième, [JD], mesure environ 3,07 cm : les petites erreurs se sont ajoutées. À l’œil, l’heptagone paraît pourtant régulier.")
@pause(2000)
`;

const PTOLEMY_PENTAGON = `# Pentagone dans un cercle (Ptolémée)
@instruction("On veut construire un pentagone régulier inscrit dans un cercle par la méthode de Ptolémée (Almageste, IIe siècle), qui donne en même temps le côté du décagone régulier.")
@pause(1000)
@instruction("1. On trace le cercle de centre O et de rayon 3 cm, et un diamètre [IJ].")
O = point(0, 0)
c = cercle(O, rayon=3) @mesure
I = point(-3, 0)
J = point(3, 0)
segment(I, J)
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [IJ] : elle coupe le cercle en A. Le rayon [OA] est perpendiculaire à [IJ].")
m = mediatrice(I, J) @euclide @epure
A = intersection(m, c, 1)
masque(m)
segment(O, A, trait="tirets")
@pause(1000)
@instruction("3. À la règle graduée, on place le milieu M du rayon [OI].")
M = milieu(O, I) @mesure
@pause(1000)
@instruction("4. Pointe en M, écartement MA, on trace un arc qui coupe [OJ] en N.")
arc(M, rayon=3.3541, debut=-5, fin=68.43)
N = point(M, longueur=distance(M, A), direction=J)
@pause(1000)
@instruction("Ptolémée démontre que ON est le côté du décagone régulier inscrit et AN celui du pentagone régulier. Dans le triangle AON rectangle en O : AN² = OA² + ON² (côté du pentagone² = rayon² + côté du décagone²).")
segment(A, N, couleur="rouge", epaisseur=2)
segment(O, N, couleur="rouge", epaisseur=2)
angle(J, O, A, marque="carre")
@pause(3500)
@instruction("5. On prend au compas l’écartement AN et on le reporte sur le cercle à partir de A : B, puis C, D et E.")
_r = rotation(A, centre=O, angle=72, visible=faux)
B = point(A, longueur=distance(A, N), direction=_r) @euclide
@vitesse(2)
_r = rotation(B, centre=O, angle=72, visible=faux)
C = point(B, longueur=distance(A, N), direction=_r) @euclide
_r = rotation(C, centre=O, angle=72, visible=faux)
D = point(C, longueur=distance(A, N), direction=_r) @euclide
_r = rotation(D, centre=O, angle=72, visible=faux)
E = point(D, longueur=distance(A, N), direction=_r) @euclide
@vitesse(1)
@pause(1000)
@instruction("6. On trace le pentagone ABCDE.")
polygone(A, B, C, D, E, couleur="bleu", epaisseur=2)
@pause(1000)
@instruction("7. Avec l’écartement ON, on reporte à partir de A : on tombe sur K, le milieu de l’arc AB. En continuant, on obtiendrait les dix sommets du décagone régulier.")
_r = rotation(A, centre=O, angle=36, visible=faux)
K = point(A, longueur=distance(O, N), direction=_r) @euclide
@pause(1000)
@instruction("La construction est exacte : ABCDE est un pentagone régulier, et AK est le côté du décagone régulier inscrit dans le même cercle.")
@pause(2000)
`;

const EUCLID_I2 = `# Reporter une longueur avec un compas qui se ferme (Euclide)
@instruction("On veut construire, à partir du point A, un segment de même longueur que [BC] avec un compas « qui se ferme » dès qu’on le lève : c’est la proposition 2 du livre I des Éléments d’Euclide.")
@pause(1000)
A = point(-2, -1)
B = point(1, -1)
C = point(3, 0.5)
segment(B, C, epaisseur=2)
@pause(1000)
@instruction("Avec ce compas, on ne peut tracer qu’un cercle de centre donné qui passe par un point donné : impossible de transporter l’écartement BC jusqu’en A.")
@pause(3000)
@instruction("1. On construit le triangle équilatéral ABD : cercle de centre A passant par B, cercle de centre B passant par A.")
t = triangle_equilateral(A, B) @euclide
D = sommet(t, 3)
@pause(1000)
@instruction("2. Pointe en B, on trace le cercle qui passe par C.")
c = cercle(B, passant=C)
@pause(1000)
@instruction("3. On prolonge [DB] au-delà de B : il coupe ce cercle en G, donc BG = BC.")
G = intersection(c, droite(D, B, visible=faux), 2)
segment(D, G, trait="tirets")
@pause(1000)
@instruction("4. Pointe en D, on trace l’arc qui passe par G. On prolonge [DA] au-delà de A : il coupe l’arc en L.")
arc(D, rayon=5.5, debut=230, fin=310)
_k = cercle(D, passant=G, visible=faux)
L = intersection(_k, droite(D, A, visible=faux), 2)
segment(D, L, trait="tirets")
@pause(1000)
@instruction("5. DL = DG et DA = DB, donc AL = DL − DA = DG − DB = BG = BC.")
segment(A, L, couleur="rouge", epaisseur=2)
marque_segment(B, C)
marque_segment(A, L)
@pause(1000)
@instruction("Le segment [AL] a la même longueur que [BC] : un compas qui se ferme suffit pour reporter une longueur.")
@pause(2000)
`;

const MIDPOINT_COMPASS_ONLY = `# Milieu d’un segment au compas seul
@instruction("On veut placer le milieu M du segment [AB] avec le compas seul, sans règle. Mohr (1672) et Mascheroni (1797) ont montré que tout ce qui se construit à la règle et au compas se construit au compas seul.")
@pause(1000)
A = point(-4.5, 0)
B = point(-1.5, 0)
segment(A, B)
@pause(1000)
@instruction("1. Pointe en B, écartement BA, on trace le cercle de centre B qui passe par A.")
cercle(B, passant=A)
@pause(1000)
@instruction("2. Même écartement, on reporte trois fois le rayon sur ce cercle à partir de A : D, E, puis C. C est diamétralement opposé à A, donc AC = 2 × AB.")
_d = rotation(A, centre=B, angle=-60, visible=faux)
D = point(A, longueur=distance(A, B), direction=_d) @euclide
_e = rotation(A, centre=B, angle=-120, visible=faux)
E = point(D, longueur=distance(A, B), direction=_e) @euclide
_c = rotation(A, centre=B, angle=180, visible=faux)
C = point(E, longueur=distance(A, B), direction=_c) @euclide
@pause(1000)
@instruction("3. Pointe en A, on trace le cercle qui passe par B. Pointe en C, écartement CA, on trace un arc qui coupe ce cercle en F et en G.")
k = cercle(A, passant=B)
arc(C, rayon=6, debut=150, fin=210)
_l = cercle(C, passant=A, visible=faux)
F = intersection(k, _l, 1)
G = intersection(k, _l, 2)
@pause(1000)
@instruction("4. Pointe en F, écartement FA, on trace un arc ; pointe en G, écartement GA, un autre arc. Ils se recoupent en M.")
arc(F, rayon=3, debut=245, fin=295)
arc(G, rayon=3, debut=65, fin=115)
_f = cercle(F, passant=A, visible=faux)
_g = cercle(G, passant=A, visible=faux)
M = intersection(_f, _g, 1)
@pause(1000)
@instruction("M est le milieu de [AB] : AM × AC = AB², donc AM = AB²/(2 × AB) = AB/2. On code les deux moitiés.")
marque_segment(A, M)
marque_segment(M, B)
@pause(2000)
`;

const EULER_LINE = `# Droite d’Euler
@instruction("On veut construire le centre O du cercle circonscrit, le centre de gravité G et l’orthocentre H du triangle ABC, puis montrer qu’ils sont alignés.")
@pause(1000)
A = point(-5, -2.5)
B = point(5, -2.5)
C = point(-2.5, 3.5)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("1. Au compas, on trace les médiatrices de [BC] et de [CA] : elles se coupent en O, le centre du cercle circonscrit.")
m = mediatrice(B, C) @euclide @epure
n = mediatrice(C, A) @euclide @epure
O = intersection(m, n)
masque(m)
masque(n)
@pause(1000)
@instruction("2. À la règle graduée, on place les milieux I de [BC] et J de [CA] : les médianes [AI] et [BJ] se coupent en G, le centre de gravité.")
@vitesse(1.5)
I = milieu(B, C) @mesure
J = milieu(C, A) @mesure
segment(A, I, trait="tirets")
segment(B, J, trait="tirets")
G = intersection(droite(A, I, visible=faux), droite(B, J, visible=faux))
@pause(1000)
@instruction("3. À l’équerre, on trace les hauteurs issues de A et de B : elles se coupent en H, l’orthocentre.")
h = perpendiculaire(A, B, C) @equerre @epure
k = perpendiculaire(B, C, A) @equerre @epure
H = intersection(h, k)
masque(h)
masque(k)
@vitesse(1)
@pause(1000)
@instruction("4. On trace la droite (OH) : elle passe aussi par G. C’est la droite d’Euler du triangle (1765).")
droite(O, H, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("5. De plus, G est au tiers de [OH] en partant de O : HG = 2 × GO. On le code.")
_k = milieu(G, H, visible=faux)
marque_segment(O, G)
marque_segment(G, _k)
marque_segment(_k, H)
@pause(1000)
@instruction("Dans tout triangle non équilatéral, O, G et H sont alignés sur la droite d’Euler, et HG = 2 × GO.")
@pause(2000)
`;

const NINE_POINT_CIRCLE = `# Cercle des neuf points
@instruction("On veut construire le cercle des neuf points du triangle ABC : il passe par les milieux des côtés, par les pieds des hauteurs et par les milieux des segments qui joignent les sommets à l’orthocentre.")
@pause(1000)
A = point(-4.5, -3)
B = point(4.5, -3)
C = point(1, 4)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("1. À la règle graduée, on place les milieux I de [BC], J de [CA] et K de [AB].")
@vitesse(2)
I = milieu(B, C) @mesure
J = milieu(C, A) @mesure
K = milieu(A, B) @mesure
@vitesse(1)
@pause(1000)
@instruction("2. À l’équerre, on trace les trois hauteurs : leurs pieds sont D sur [BC], E sur [CA] et F sur [AB]. Elles se coupent en H, l’orthocentre.")
@vitesse(2)
h = perpendiculaire(A, B, C) @equerre @epure
D = intersection(h, droite(B, C, visible=faux))
k = perpendiculaire(B, C, A) @equerre @epure
E = intersection(k, droite(C, A, visible=faux))
l = perpendiculaire(C, A, B) @equerre @epure
F = intersection(l, droite(A, B, visible=faux))
H = intersection(h, k)
@vitesse(1)
masque(h)
masque(k)
masque(l)
segment(A, D, trait="tirets")
segment(B, E, trait="tirets")
segment(C, F, trait="tirets")
@pause(1000)
@instruction("3. À la règle graduée, on place les milieux P de [AH], Q de [BH] et R de [CH].")
@vitesse(2)
P = milieu(A, H) @mesure
Q = milieu(B, H) @mesure
R = milieu(C, H) @mesure
@vitesse(1)
@pause(1000)
@instruction("4. [IP] est un diamètre du cercle cherché : on place son milieu N à la règle graduée, puis, pointe en N, écartement NI, on trace le cercle.")
segment(I, P, trait="pointilles")
N = milieu(I, P) @mesure
cercle(N, passant=I, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("Le cercle passe par les neuf points I, J, K, D, E, F, P, Q et R ; son rayon est la moitié de celui du cercle circonscrit.")
@pause(2000)
`;

const INSCRIBED_ANGLE_ARC = `# Arc capable
@instruction("On veut tracer l’arc capable : l’ensemble des points M, au-dessus de [AB], d’où l’on voit le segment [AB] sous un angle AMB de 50°.")
@pause(1000)
A = point(-3, -2)
B = point(3, -2)
segment(A, B)
@pause(1000)
@instruction("1. Au compas, on trace la médiatrice de [AB] : le centre de l’arc est dessus.")
m = mediatrice(A, B) @euclide @epure
@pause(1000)
@instruction("2. Au rapporteur, on trace la demi-droite [At) qui fait un angle de 50° avec [AB], sous [AB] : elle sera tangente à l’arc en A.")
t = demidroite(A, B, angle=-50) @mesure @epure
@pause(1000)
@instruction("3. À l’équerre, on trace la perpendiculaire à [At) en A : elle coupe la médiatrice en O.")
_y = rotation(B, centre=A, angle=-50, visible=faux)
_x = homothetie(_y, centre=A, rapport=-1, visible=faux)
p = perpendiculaire(A, _x, _y) @equerre
O = intersection(p, m)
@pause(1000)
@instruction("4. Pointe en O, écartement OA, on trace l’arc de B à A au-dessus de [AB] : c’est l’arc capable.")
masque(p)
masque(m)
segment(O, A, trait="tirets")
arc(B, O, A, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("5. Vérification : on place deux points M et N sur l’arc. Les angles AMB et ANB mesurent tous les deux 50°, comme l’angle entre [AB] et la tangente.")
M = rotation(B, centre=O, angle=140)
N = rotation(B, centre=O, angle=200)
segment(A, M, trait="tirets")
segment(M, B, trait="tirets")
segment(A, N, trait="tirets")
segment(N, B, trait="tirets")
angle(A, M, B)
angle(A, N, B)
@pause(1000)
@instruction("Tous les angles inscrits qui interceptent le même arc sont égaux : de n’importe quel point de l’arc rouge, on voit [AB] sous un angle de 50°.")
@pause(2000)
`;

const APOLLONIUS_CIRCLE = `# Cercle d’Apollonius
@instruction("On veut tracer l’ensemble des points M tels que MA = 2 × MB : c’est un cercle, le cercle d’Apollonius.")
@pause(1000)
A = point(-4.5, -1)
B = point(-0.5, -1)
segment(A, B)
@pause(1000)
@instruction("Ce cercle coupe la droite (AB) en deux points I et J tels que IA = 2 × IB et JA = 2 × JB, et [IJ] en est un diamètre. On place I et J avec le théorème de Thalès.")
@pause(3000)
@instruction("1. On trace une droite (d) qui passe par A puis, à l’équerre et à la règle, sa parallèle (d′) qui passe par B.")
_u = point(A, longueur=4, angle=70, visible=faux)
d = droite(A, _u)
d' = parallele(B, d) @equerre @epure
@pause(1000)
@instruction("2. À la règle graduée, on place P sur (d) à 2 cm de A, puis Q et Q′ sur (d′) à 1 cm de B, de part et d’autre de B (Q du même côté que P).")
P = point(A, longueur=2, direction=_u) @mesure
_v = point(B, longueur=4, angle=70, visible=faux)
Q = point(B, longueur=1, direction=_v) @mesure
_w = point(B, longueur=4, angle=250, visible=faux)
_q = point(B, longueur=1, direction=_w) @mesure
texte(_q, "Q′", dx=0.3, dy=-0.1)
@pause(1000)
@instruction("3. La droite (PQ′) coupe [AB] en I ; la droite (PQ) coupe (AB) en J, au-delà de B. D’après Thalès : IA/IB = PA/Q′B = 2 et JA/JB = PA/QB = 2.")
droite(P, _q, trait="tirets")
droite(P, Q, trait="tirets")
demidroite(A, B, trait="tirets")
I = intersection(droite(P, _q, visible=faux), droite(A, B, visible=faux))
J = intersection(droite(P, Q, visible=faux), droite(A, B, visible=faux))
@pause(1000)
@instruction("4. À la règle graduée, on place le milieu K de [IJ] ; pointe en K, écartement KI, on trace le cercle.")
K = milieu(I, J) @mesure
cercle(K, passant=I, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("5. Vérification : pour le point M du cercle, MA ≈ 5,08 cm et MB ≈ 2,54 cm, soit MA = 2 × MB.")
M = rotation(J, centre=K, angle=110)
segment(M, A, couleur="bleu")
segment(M, B, couleur="bleu")
@pause(1000)
@instruction("Tous les points du cercle rouge vérifient MA = 2 × MB, et eux seuls.")
@pause(2000)
`;

const COMMON_TANGENTS = `# Tangentes communes à deux cercles
@instruction("On veut tracer les tangentes communes au cercle de centre O et de rayon 2,5 cm et au cercle de centre O′ et de rayon 1 cm.")
@pause(1000)
O = point(-3, 0)
_o = point(3, 0)
texte(_o, "O′", dx=0.25, dy=0.35)
cercle(O, rayon=2.5, epaisseur=2)
cercle(_o, rayon=1, epaisseur=2)
@pause(1000)
@instruction("Idée : si on réduit les deux rayons de 1 cm, une tangente extérieure glisse parallèlement à elle-même ; elle devient une tangente issue de O′ au cercle de centre O et de rayon 2,5 − 1 = 1,5 cm.")
@pause(3500)
@vitesse(1.5)
@instruction("1. On trace le cercle de centre O et de rayon 1,5 cm.")
k = cercle(O, rayon=1.5) @mesure
style(k, trait="tirets")
@pause(1000)
@instruction("2. Au compas, on trace la médiatrice de [OO′] : elle coupe [OO′] en son milieu I. Pointe en I, écartement IO, on trace le cercle de diamètre [OO′] : il coupe le cercle de rayon 1,5 cm en U et V.")
segment(O, _o, trait="tirets")
m = mediatrice(O, _o) @euclide @epure
I = intersection(m, droite(O, _o, visible=faux))
masque(m)
w = cercle(I, passant=O, trait="tirets")
U = intersection(k, w, 1)
V = intersection(k, w, 2)
@pause(1000)
@instruction("3. Les demi-droites [OU) et [OV) coupent le grand cercle en E et F. À l’équerre, on trace les parallèles à (OU) et à (OV) qui passent par O′ : elles coupent le petit cercle en K et L, du même côté.")
E = point(O, longueur=2.5, direction=U)
F = point(O, longueur=2.5, direction=V)
segment(O, E, trait="tirets")
segment(O, F, trait="tirets")
p = parallele(_o, O, U) @equerre @epure
_ku = translation(U, vecteur=(O, _o), visible=faux)
K = point(_o, longueur=1, direction=_ku)
masque(p)
q = parallele(_o, O, V) @equerre @epure
_lv = translation(V, vecteur=(O, _o), visible=faux)
L = point(_o, longueur=1, direction=_lv)
masque(q)
segment(_o, K, trait="tirets")
segment(_o, L, trait="tirets")
@pause(1000)
@instruction("4. Les droites (EK) et (FL) sont les deux tangentes communes extérieures.")
droite(E, K, couleur="rouge", epaisseur=2)
droite(F, L, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("5. Tangentes intérieures : même méthode avec le cercle de centre O et de rayon 2,5 + 1 = 3,5 cm. Il coupe le cercle de diamètre [OO′] en W et X ; [OW) et [OX) coupent le grand cercle en G et H ; les parallèles à (OW) et à (OX) par O′ coupent le petit cercle en M et N, du côté opposé.")
@vitesse(2)
k2 = cercle(O, rayon=3.5) @mesure
style(k2, trait="tirets")
W = intersection(k2, w, 1)
X = intersection(k2, w, 2)
G = point(O, longueur=2.5, direction=W)
H = point(O, longueur=2.5, direction=X)
segment(O, G, trait="tirets")
segment(O, H, trait="tirets")
_mw = translation(O, vecteur=(W, _o), visible=faux)
M = point(_o, longueur=1, direction=_mw)
_nx = translation(O, vecteur=(X, _o), visible=faux)
N = point(_o, longueur=1, direction=_nx)
segment(_o, M, trait="tirets")
segment(_o, N, trait="tirets")
@vitesse(1)
@pause(1000)
@instruction("6. Les droites (GM) et (HN) sont les deux tangentes communes intérieures : elles passent entre les deux cercles.")
droite(G, M, couleur="bleu", epaisseur=2)
droite(H, N, couleur="bleu", epaisseur=2)
@pause(1000)
@instruction("Chaque tangente est perpendiculaire aux deux rayons qui aboutissent à ses points de contact : on code les angles droits.")
angle(O, E, K, marque="carre")
angle(_o, K, E, marque="carre")
angle(O, F, L, marque="carre")
angle(_o, L, F, marque="carre")
angle(O, G, M, marque="carre")
angle(_o, M, G, marque="carre")
angle(O, H, N, marque="carre")
angle(_o, N, H, marque="carre")
@pause(2000)
`;

const FERMAT_NAPOLEON = `# Point de Fermat et triangle de Napoléon
@instruction("On veut construire le point de Fermat F du triangle ABC, puis le triangle de Napoléon. Quand les trois angles du triangle mesurent moins de 120°, comme ici, F est le point qui rend la somme FA + FB + FC la plus petite possible.")
@pause(1000)
A = point(-1.8, -1)
B = point(1.8, -1)
C = point(-0.3, 1.8)
segment(A, B)
segment(B, C)
segment(C, A)
@pause(1000)
@instruction("1. Au compas, on construit un triangle équilatéral à l’extérieur sur chaque côté : BCP sur [BC], CAQ sur [CA] et ABR sur [AB].")
@vitesse(1.5)
t1 = triangle_equilateral(C, B) @euclide
P = sommet(t1, 3)
t2 = triangle_equilateral(A, C) @euclide
Q = sommet(t2, 3)
t3 = triangle_equilateral(B, A) @euclide
R = sommet(t3, 3)
@vitesse(1)
@pause(1000)
@instruction("2. On trace [AP], [BQ] et [CR] : ils se coupent en un même point F, le point de Fermat.")
segment(A, P, trait="tirets")
segment(B, Q, trait="tirets")
segment(C, R, trait="tirets")
F = intersection(droite(A, P, visible=faux), droite(B, Q, visible=faux))
@pause(1000)
@instruction("3. Depuis F, on voit chaque côté du triangle sous un angle de 120° : AFB = BFC = CFA = 120°.")
angle(A, F, B)
angle(B, F, C)
angle(C, F, A)
@pause(1000)
@instruction("4. On place les centres U, V et W des trois triangles équilatéraux (points de concours de leurs médianes) et on trace le triangle UVW.")
U = centre_gravite(B, C, P)
V = centre_gravite(C, A, Q)
W = centre_gravite(A, B, R)
polygone(U, V, W, couleur="rouge", epaisseur=2)
@pause(1000)
@instruction("Le triangle UVW est équilatéral, quel que soit le triangle ABC de départ : c’est le triangle de Napoléon.")
marque_segment(U, V)
marque_segment(V, W)
marque_segment(W, U)
@pause(2000)
`;

// ===== Constantes : bibliothèque =====

export const LOT_4_CONSTRUCTIONS: ClassicConstruction[] = [
	{
		id: 'aa8b0631-44d4-48f7-930e-fb70e2ef0cd9',
		title: 'Rosace à six pétales',
		description:
			'Au compas seul et sans changer l’écartement, on trace un cercle puis six arcs centrés sur ses points : ils dessinent une fleur à six pétales.',
		grade: '6',
		group: 'Rosace',
		rank: 126,
		dsl: ROSETTE
	},
	{
		id: '5ef5f17e-afa3-4f7c-bf33-c7a158f66b51',
		title: 'Ogive (arc brisé équilatéral)',
		description:
			'Deux arcs de rayon égal à l’ouverture, centrés à ses deux pieds, se coupent en pointe : c’est l’arc brisé des cathédrales gothiques, dit en tiers-point.',
		grade: '5',
		group: 'Art gothique',
		rank: 251,
		dsl: OGIVE
	},
	{
		id: 'faa9449e-b5e8-48bb-8ef0-217e3d62d723',
		title: 'Rosace trilobée',
		description:
			'Trois lobes centrés aux sommets d’un triangle équilatéral se touchent au milieu de ses côtés ; un cercle centré au centre du triangle, point de concours de ses médianes, les entoure.',
		grade: '5',
		group: 'Art gothique',
		rank: 253,
		dsl: TREFOIL
	},
	{
		id: 'e6cb88ce-ed68-4737-bc5c-35954de0059f',
		title: 'Triangle de Reuleaux',
		description:
			'Trois arcs centrés aux sommets d’un triangle équilatéral forment une figure de largeur constante, qui roule entre deux droites parallèles comme un cercle.',
		grade: '5',
		group: 'Art gothique',
		rank: 255,
		dsl: REULEAUX
	},
	{
		id: 'd160231d-45d9-4791-a80c-43d567326482',
		title: 'Entrelacs de rosaces hexagonales',
		description:
			'On reporte le rayon d’une rosace à six pétales pour trouver les centres de ses voisines : les rosaces du motif se touchent par la pointe de leurs pétales.',
		grade: '5',
		group: null,
		rank: 257,
		dsl: INTERLACE
	},
	{
		id: '373eaac4-54bd-4d08-88af-db7ad6db66fe',
		title: 'Droite d’Euler',
		description:
			'Le centre du cercle circonscrit, le centre de gravité et l’orthocentre d’un triangle sont alignés, et le centre de gravité est au tiers du segment qui joint les deux autres.',
		grade: '5',
		group: 'Euler',
		rank: 258,
		dsl: EULER_LINE
	},
	{
		id: 'e1faacaa-dad0-4608-aba3-620ea1e1c186',
		title: 'Cercle des neuf points',
		description:
			'Les milieux des côtés, les pieds des hauteurs et les milieux des segments qui joignent les sommets à l’orthocentre sont sur un même cercle.',
		grade: '5',
		group: 'Euler',
		rank: 259,
		dsl: NINE_POINT_CIRCLE
	},
	{
		id: '2f123457-4069-45dc-a993-0ff16c8a8b54',
		title: 'Racine carrée d’une longueur',
		description:
			'Dans un demi-cercle, la hauteur issue de l’angle droit est la moyenne géométrique des deux morceaux du diamètre : on construit ainsi un segment de √6 cm.',
		grade: null,
		group: 'Racine carrée',
		rank: 500,
		dsl: SQUARE_ROOT
	},
	{
		id: '77aed3aa-5ea5-4ad7-b5e3-56dd75fad7c4',
		title: 'Spirale de Théodore',
		description:
			'Des triangles rectangles accolés, de côté 1 cm, ont pour hypoténuses √2, √3, √4… jusqu’à √17 cm.',
		grade: null,
		group: 'Racine carrée',
		rank: 505,
		dsl: THEODORUS
	},
	{
		id: '1de5ee03-88d3-4fcc-8be7-27e2fa642d2e',
		title: 'Spirale à quatre centres',
		description:
			'Des quarts de cercle centrés tour à tour sur les sommets d’un petit carré se raccordent en une spirale dont le rayon augmente d’un côté du carré à chaque quart de tour.',
		grade: null,
		group: 'Arcs raccordés',
		rank: 510,
		dsl: FOUR_CENTRE_SPIRAL
	},
	{
		id: '7cce1553-84ec-42eb-b60f-95c6006d77cb',
		title: 'Ovale à quatre centres',
		description:
			'Deux cercles qui passent chacun par le centre de l’autre donnent les quatre centres d’un ovale fait de quatre arcs qui se raccordent.',
		grade: null,
		group: 'Arcs raccordés',
		rank: 515,
		dsl: FOUR_CENTRE_OVAL
	},
	{
		id: '3b62daaf-e64a-4150-ba33-ae0b372dcb74',
		title: 'Section dorée d’un segment et rectangle d’or',
		description:
			'On partage un segment selon le nombre d’or avec un triangle rectangle et deux arcs, puis on construit un rectangle dont les côtés sont dans le rapport φ ≈ 1,618.',
		grade: null,
		group: 'Nombre d’or',
		rank: 520,
		dsl: GOLDEN_SECTION
	},
	{
		id: 'ce183c4f-b796-4635-92ba-1d2862519a9c',
		title: 'Spirale d’or',
		description:
			'On découpe dans un rectangle d’or des carrés de plus en plus petits, et des quarts de cercle tracés dans ces carrés se raccordent en une spirale.',
		grade: null,
		group: 'Nombre d’or',
		rank: 525,
		dsl: GOLDEN_SPIRAL
	},
	{
		id: 'e6315759-2974-4764-b42b-701f770ec8b6',
		title: 'Heptagone approché de Dürer',
		description:
			'La moitié du côté du triangle équilatéral inscrit sert de côté à un heptagone presque régulier : une construction approchée, à 0,2 % près.',
		grade: null,
		group: 'Polygone inscrit',
		rank: 530,
		dsl: DURER_HEPTAGON
	},
	{
		id: '72dc9b58-cfa3-4764-8472-0983f3e523ec',
		title: 'Pentagone dans un cercle (Ptolémée)',
		description:
			'La construction de Ptolémée donne, dans un même triangle rectangle, le côté du pentagone régulier et celui du décagone régulier inscrits dans un cercle.',
		grade: null,
		group: 'Polygone inscrit',
		rank: 535,
		dsl: PTOLEMY_PENTAGON
	},
	{
		id: '040949e2-d53f-47d6-8359-e57343ea6c04',
		title: 'Reporter une longueur avec un compas qui se ferme',
		description:
			'La proposition 2 des Éléments d’Euclide : avec un triangle équilatéral et deux cercles, on reporte une longueur sans jamais transporter l’écartement du compas.',
		grade: null,
		group: null,
		rank: 540,
		dsl: EUCLID_I2
	},
	{
		id: '5d06f06c-6a3d-430b-b883-71b6d3131d24',
		title: 'Milieu d’un segment au compas seul',
		description:
			'Sans règle, avec quatre cercles et quelques arcs, on place le milieu d’un segment (construction de Mohr et Mascheroni).',
		grade: null,
		group: 'Compas seul',
		rank: 545,
		dsl: MIDPOINT_COMPASS_ONLY
	},
	{
		id: 'fa37a435-352b-451f-83d8-893a9ce1f5e9',
		title: 'Arc capable',
		description:
			'On trace l’arc de cercle formé des points d’où l’on voit un segment sous un angle donné, à partir de la tangente à l’une de ses extrémités.',
		grade: null,
		group: 'Lieu de points',
		rank: 560,
		dsl: INSCRIBED_ANGLE_ARC
	},
	{
		id: '094bcb53-ed3e-41fe-bf65-5c6ce3f623b5',
		title: 'Cercle d’Apollonius',
		description:
			'Les points deux fois plus loin de A que de B forment un cercle : on place ses deux points sur (AB) avec le théorème de Thalès.',
		grade: null,
		group: 'Lieu de points',
		rank: 565,
		dsl: APOLLONIUS_CIRCLE
	},
	{
		id: 'ae3cf8d4-79af-4bf5-869a-a817dd05ee90',
		title: 'Tangentes communes à deux cercles',
		description:
			'En réduisant ou en agrandissant les rayons, on ramène les tangentes communes à deux cercles à des tangentes issues d’un point.',
		grade: null,
		group: null,
		rank: 570,
		dsl: COMMON_TANGENTS
	},
	{
		id: '1edb1e12-b4e0-4fa9-8340-9d9b71ac6174',
		title: 'Point de Fermat et triangle de Napoléon',
		description:
			'Trois triangles équilatéraux construits sur les côtés d’un triangle donnent le point de Fermat, d’où l’on voit chaque côté sous 120°, et le triangle équilatéral de Napoléon.',
		grade: null,
		group: null,
		rank: 575,
		dsl: FERMAT_NAPOLEON
	}
];
