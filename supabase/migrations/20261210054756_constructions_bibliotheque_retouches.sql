-- ============================================================================
-- Bibliothèque de constructions : 5 scripts du lot 1 refaits avec les gestes du lot 2
-- ============================================================================
-- Chantier constructions-bibliotheque, PR C du lot 2 (journal
-- docs/wip/constructions-bibliotheque-progress.md § 8 et § 11) : décision de David
-- (2026-12-10) de refaire le carré, le rectangle et les pages qui prenaient un
-- écartement de compas par un « arc de 1° », avec la règle graduée (G1) et le report
-- au compas (G3).
--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/classiques.ts — ne pas éditer à la main.
--
-- ⚠️ Ces constructions sont PUBLIÉES et les nouveaux scripts utilisent les gestes
-- G1 à G4 (#3832) : à jouer en prod seulement quand ce code y est (deploy:prod).
--
-- Constructions retouchées :
--   « Cercle de centre O passant par A »
--   « Carré de côté donné »
--   « Rectangle de dimensions données »
--   « Symétrique d’un point au compas »
--   « Symétrique d’un point par rapport à un point »
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change, aucune ligne ne change de visibilité : seul le script de
-- ces constructions change. Aucune donnée d'élève.
--
-- ── DONNÉES ─────────────────────────────────────────────────────────────────
-- Chaque update ne touche sa ligne que si elle porte encore le script d'avant : une
-- construction retouchée par le prof dans l'éditeur n'est pas écrasée ; rejouée, la
-- migration ne fait rien.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- Les mêmes updates, scripts d'avant et d'après échangés.
-- ============================================================================

-- « Cercle de centre O passant par A »
update public.constructions
set dsl_script = $dsl$# Cercle de centre O passant par A
@instruction("On veut tracer le cercle de centre O qui passe par le point A.")
@pause(1000)
O = point(0, -0.5)
A = point(2.4, 1.3)
@pause(1000)
@instruction("1. On pique la pointe du compas sur le centre O et on écarte le compas jusqu’au point A. 2. Sans changer l’écartement, on fait tourner le compas autour de O : la mine trace le cercle.")
c = cercle(O, passant=A)
@pause(1000)
@instruction("3. Le segment [OA] est un rayon du cercle : ici OA = 3 cm.")
segment(O, A, trait="tirets")
@pause(1000)
@instruction("Tous les points du cercle sont à 3 cm du centre O.")
@pause(2000)
$dsl$
where id = '6d4d2b3d-22d1-4940-a05c-290a87d7825f'
	and dsl_script = $dsl$# Cercle de centre O passant par A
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
$dsl$;

-- « Carré de côté donné »
update public.constructions
set dsl_script = $dsl$# Carré de côté donné
@instruction("On veut construire un carré ABCD de 4 cm de côté.")
@pause(1000)
@instruction("Un carré a quatre angles droits et quatre côtés de même longueur.")
@pause(1500)
@instruction("1. On trace un côté [AB] de 4 cm à la règle graduée.")
A = point(-2, -2.5)
_e = point(6, -2.5, visible=faux)
B = point(A, longueur=4, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. Avec l’équerre, on trace la droite perpendiculaire à (AB) qui passe par A.")
p = perpendiculaire(A, B, _e) @equerre
@pause(500)
@instruction("3. On prend au compas l’écartement AB, puis on le reporte sur cette droite, à partir de A : on obtient D.")
_h = point(-2, 3, visible=faux)
D = point(A, longueur=distance(A, B), direction=_h) @euclide +arcs
@pause(1000)
@instruction("4. On recommence en B : perpendiculaire à (AB) passant par B, puis report de la même longueur. On obtient C.")
F = point(-6, -2.5, visible=faux)
q = perpendiculaire(B, A, F) @equerre
_k = point(2, 3, visible=faux)
C = point(B, longueur=distance(A, B), direction=_k) @euclide +arcs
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
$dsl$
where id = '6d07626f-67fa-4618-b8a2-f589a2084efd'
	and dsl_script = $dsl$# Carré de côté donné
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
$dsl$;

-- « Rectangle de dimensions données »
update public.constructions
set dsl_script = $dsl$# Rectangle de dimensions données
@instruction("On veut construire un rectangle ABCD de longueur 6 cm et de largeur 3,5 cm.")
@pause(1000)
@instruction("Un rectangle a quatre angles droits ; ses côtés opposés ont la même longueur.")
@pause(1500)
@instruction("1. On trace la longueur [AB] de 6 cm à la règle graduée.")
A = point(-3, -2)
_e = point(6.5, -2, visible=faux)
B = point(A, longueur=6, direction=_e) @mesure
segment(A, B)
@pause(1000)
@instruction("2. Avec l’équerre, on trace la droite perpendiculaire à (AB) qui passe par A.")
p = perpendiculaire(A, B, _e) @equerre
@pause(500)
@instruction("3. On pose la règle graduée sur cette droite, le 0 en A, on marque D à 3,5 cm et on trace la largeur [AD].")
_h = point(-3, 3, visible=faux)
D = point(A, longueur=3.5, direction=_h) @mesure
segment(A, D)
@pause(1000)
@instruction("4. Même chose en B : perpendiculaire à (AB) passant par B, puis la largeur [BC] de 3,5 cm.")
F = point(-6.5, -2, visible=faux)
q = perpendiculaire(B, A, F) @equerre
_k = point(3, 3, visible=faux)
C = point(B, longueur=3.5, direction=_k) @mesure
segment(B, C)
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
$dsl$
where id = '256db0d4-7c34-4c69-99f7-2c2956ac8a21'
	and dsl_script = $dsl$# Rectangle de dimensions données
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
$dsl$;

-- « Symétrique d’un point au compas »
update public.constructions
set dsl_script = $dsl$# Symétrique d’un point au compas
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
_s = symetrie(M, axe=d, visible=faux)
_n = point(N, longueur=distance(N, M), direction=_s, visible=faux) @euclide +arcs
@pause(1000)
@instruction("3. Pointe du compas en P, on prend l’écartement PM, puis on trace un arc qui coupe le premier.")
_m = point(P, longueur=distance(P, M), direction=_s) @euclide +arcs
@pause(1000)
@instruction("4. Les deux arcs se coupent au point M′ : c’est le symétrique de M par rapport à (d).")
texte(_m, "M′", dx=0.2, dy=-0.15)
@pause(1000)
@instruction("Vérification : (d) est la médiatrice du segment [MM′].")
segment(M, _m, trait="tirets")
_h = intersection(d, droite(M, _m, visible=faux), visible=faux)
angle(V, _h, M, marque="carre")
marque_segment(M, _h, traits=2)
marque_segment(_h, _m, traits=2)
@pause(2000)
$dsl$
where id = '260f44db-fc9f-4450-9d2b-ed6a8c0fc45f'
	and dsl_script = $dsl$# Symétrique d’un point au compas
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
$dsl$;

-- « Symétrique d’un point par rapport à un point »
update public.constructions
set dsl_script = $dsl$# Symétrique d’un point par rapport à un point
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
@instruction("2. Pointe du compas en O, on prend l’écartement OM, puis on le reporte de l’autre côté de O : l’arc coupe la demi-droite en M′.")
_d = point(5, -2, visible=faux)
_m = point(O, longueur=distance(O, M), direction=_d) @euclide +arcs
texte(_m, "M′", dx=0.2, dy=0.35)
@pause(1000)
@instruction("On code les longueurs égales : OM = OM′, O est le milieu de [MM′].")
marque_segment(M, O)
marque_segment(O, _m)
@pause(2000)
$dsl$
where id = '604633bf-8a22-4d1e-a03b-145e7018c6a4'
	and dsl_script = $dsl$# Symétrique d’un point par rapport à un point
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
$dsl$;
