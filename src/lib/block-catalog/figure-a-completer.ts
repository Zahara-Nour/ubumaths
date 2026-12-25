/**
 * Catalogue — bloc ```figure-a-completer (case « figure »)
 *
 * Réglages : `src/lib/ubumark/parser/construction-parser.ts` (lignes propres au
 * bloc) ; le reste est l'en-tête et le langage de ```figure.
 *
 * @module block-catalog/figure-a-completer
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const figureACompleterEntry: BlockCatalogEntry = {
	slug: 'figure-a-completer',
	title: 'Figure à compléter',
	fences: ['figure-a-completer'],
	nodeType: 'figure',
	summary: 'Une figure de départ sur laquelle l’élève trace ; sa figure est corrigée seule.',
	intro:
		'Dans une question, le bloc est à la fois la figure de départ et la case réponse : l’élève touche un point puis un autre, la droite (ou le segment) se trace, et « Valider » la juge. On écrit la figure comme un bloc figure (fenêtre, puis les points après ---), et on dit ce qu’il faut vérifier. Hors d’une question, ou dans une fiche imprimée, seule la figure de départ s’affiche.',
	settingGroups: [
		{
			settings: [
				{
					key: 'verifier',
					values:
						"droite_par A ; B · carre A ; B · rectangle A ; B ; C · carre A ; B ; C ; D · rectangle A ; B ; C ; D : BC = 3 cm · rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm · symetrique par d · symetrique A ; B ; C par d · translation de A vers B · translation E ; F ; G de A vers B · point A' = symetrie(A, axe=d) · point A' = rotation(A, centre=O, angle=50) · point A' = homothetie(A, centre=O, rapport=1.5) · point M' = translation(M, vecteur=(A, B)) · droite m = mediatrice(A, B) · droite d = bissectrice(A, O, B) · cercle c = cercle_circonscrit(A, B, C) · cercle c = cercle(O, passant=A) · cercle c = cercle(O, rayon=distance(D, E)) · cercle c = cercle(O, rayon=4 cm) · segment AB = 6 cm · segment AB = 6 cm sur [Ax) · angle AOy = 50 · mesure AOB · mesure AOB, rapporteur posé · mesure AB · mesure AB en mm · triangle ABC : AC = u ; BC = v · triangle ABC : CAB = 40 ; ABC = 65 · triangle ABC : CAB = 40 ; ACB = 75 · triangle ABC : AC = u ; CAB = 40 · triangle ABC : AC = 4 cm ; BC = 5 cm · triangle ABC : CAB = 50 ; AC = 4 cm · triangle ABC : … suivi de « · mesure MC » (jusqu’à trois mesures) · triangle ABC : … puis cercle c = cercle_circonscrit(A, B, C) · demidroite [CD) · point F sur (AB) hors de [AB] · codes AB = AC ; angle droit A · codes AB = AC ; angle B = angle C · codes angle droit AHB · codes angle BAD = angle DAC · codes symetrique A ; B par d · pave A ; B ; C ; D ; E · pave A ; B ; C ; D ; E ; F ; G ; H",
					defaultValue: null,
					description:
						"Ce que la figure de l’élève doit contenir. droite_par : une droite qui passe par les deux points nommés (une ligne par droite ; toute droite en plus est fausse). carre : le côté [AB] est tracé, l’élève trace les trois autres, d’un côté ou de l’autre. rectangle : les côtés [AB] et [BC] sont tracés, l’élève trace les deux autres. Sur papier uni, carre A ; B ; C ; D et rectangle A ; B ; C ; D : BC = 3 cm : [AB] est tracé, l’élève construit les angles droits à l’équerre et les longueurs à la règle graduée (voir l’exemple). Sans équerre, rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm : la diagonale [AC] est tracée, l’élève construit B et D au compas et à la règle graduée, par les diagonales (voir l’exemple). symetrique par d : l’élève trace le symétrique de tout ce qui est tracé (segments, polygones, droites, demi-droites, cercles) sauf l’axe d ; la droite image à l’outil droite, la demi-droite à l’outil demidroite, le cercle au compas (les écrire dans outils:) ; par O (un point) : symétrie centrale ; symetrique A ; B ; C par d : seulement les segments entre ces points. Sur quadrillage (grille:), le symétrique dans la fenêtre et sur les nœuds. Sur papier triangulaire ou hexagonal (papier:), seulement point A' = … et symetrique, sur les points du réseau (voir l’exemple). Un seul carré, rectangle ou symétrique par figure. translation de A vers B : l’élève trace au segment l’image de tout ce qui est tracé (segments, polygones) par la translation qui transforme A en B, la flèche de A vers B exceptée (vecteur(A, B), ou segment [AB]) ; translation E ; F ; G de A vers B : seulement les segments entre ces points. Sur quadrillage seulement, l’image dans la fenêtre et sur les nœuds, seule dans la figure, au segment seul ; pas de droite ni de cercle à transformer (sinon lister les points) (voir l’exemple). point A' = <expression> : l’élève place un point là où l’expression du langage des figures le met (symetrie, milieu, intersection…) ; une ligne par point, l’élève ne les nomme pas ; A' n’est pas un nom de la figure, il sert à la correction et aux messages. Sur quadrillage (grille:), le point dans la fenêtre et sur un nœud. Sans quadrillage (papier uni), l’élève construit avec la règle, l’équerre et le compas : seulement un symétrique (symetrie(A, axe=d) ou symetrie(A, centre=O)), l’axe dans la fenêtre, ou l’image par une rotation (rotation(A, centre=O, angle=50) : angle en degrés entiers, de -180 à 180, positif dans le sens inverse des aiguilles d’une montre ; O et A visibles ; le rapporteur posé en O sur [OA) dans la fenêtre, fenêtre au plus deux fois plus large que haute, sauf à 180° ; la palette reçoit le rapporteur ; pas dans un programme de construction ; voir l’exemple), ou l’image par une homothétie (homothetie(A, centre=O, rapport=1.5) : rapport ni 0 ni 1, négatif de l’autre côté de O ; O et A visibles ; OA et OA’ tombent sur un millimètre et tiennent sur la règle ; la palette reçoit la règle graduée ; pas dans un programme de construction ; voir l’exemple), ou l’image par une translation (translation(M, vecteur=(A, B)) : M’ est le 4e sommet du parallélogramme ABM’M, construit par deux reports ; A, B et M visibles, M hors de la droite (AB) ; outils: doit garder le report ; pas dans un programme de construction ; voir l’exemple) ; un point qui n’est ni un point de la figure ni une intersection de traits est « placé à l’œil », faux même s’il est bien placé. Le symétrique d’une figure se construit aussi sur papier uni, et le milieu (milieu(A, B)) par la médiatrice. droite m = <expression> : une des droites que trace l’élève (règle, équerre) doit être celle de l’expression (mediatrice, perpendiculaire…) ; ses autres droites et ses cercles sont des traits de construction ; m sert à la correction. Sur papier uni, la droite passe par deux points construits (ou, à l’équerre, par un point construit) : sinon elle est « tracée à l’œil ». Sans quadrillage, seulement une médiatrice (mediatrice(A, B)), avec au moins 2 unités de médiatrice dans la fenêtre (l’élève y croise deux cercles de même rayon, centrés en A et B), ou une bissectrice (bissectrice(A, O, B), sommet O au milieu ; O, A, B visibles et non alignés, les deux côtés de l’angle tracés (demi-droites, droites ou segments partant de O vers A et vers B), au moins 2 unités de bissectrice dans la fenêtre ; papier uni seulement, outils: peut y ajouter le rapporteur, la bissectrice est alors admise à 1° près) ; sur quadrillage, toute droite qui passe par deux nœuds, la règle et l’équerre allant aux nœuds. Plusieurs droites à construire se tracent dans une même figure ; avec un point, un segment, un cercle… elles forment un programme de construction (papier uni), et point O = intersection(m, m') reprend les droites m et m' des étapes d’avant par leur nom (voir l’exemple). Seule, une droite à construire a une palette qui ne prend que la règle, l’équerre, le compas et le report (le report sur papier uni seulement : il garde l’écartement des deux cercles égaux). cercle c = cercle_circonscrit(A, B, C) : un des cercles que trace l’élève (compas ou report) doit être le cercle circonscrit, son centre et son point de passage construits (sinon « tracé à l’œil ») ; ses autres cercles et ses droites sont des traits de construction. Papier uni seulement ; les sommets visibles, le cercle entier dans la fenêtre, et au moins deux médiatrices constructibles dans la fenêtre (2 unités de médiatrice dans la fenêtre). Le centre seul : point O = centre(cercle_circonscrit(A, B, C)). Mêmes règles de mélange et de palette que la droite. cercle c = cercle(O, passant=A) : l’élève pique le compas en O et l’ouvre jusqu’à A (palette : le compas) ; sur papier uni ou sur quadrillage (O et A sur des nœuds). cercle c = cercle(O, rayon=distance(D, E)) : l’élève prend l’écartement [DE] au report et le pique en O (palette : compas, report) ; papier uni seulement. cercle c = cercle(O, rayon=4 cm) : l’élève pose la règle graduée en O, pique le compas en O et l’ouvre sur une graduation (palette : règle graduée, compas ; papier uni seulement ; voir l’exemple). Les points nommés visibles, le cercle entier dans la fenêtre ; les autres cercles et droites de l’élève sont des traits de construction. segment AB = 6 cm : l’élève trace à la règle graduée, depuis le point A de la figure, un segment de 6 cm (aussi 5 cm 3 mm, 5,3 cm, 72 mm : au millimètre près) ; B nomme l’autre bout (voir l’exemple) ; suivi de « sur [Ax) », le long de la demi-droite x d’origine A (voir l’exemple). angle AOy = 50 : l’élève construit au rapporteur le côté [Oy) (voir l’exemple). mesure AOB : l’angle est tracé, l’élève le mesure au rapporteur et tape sa mesure sous la figure (voir l’exemple) ; mesure AOB, rapporteur posé : le rapporteur est déjà posé, l’élève lit seulement (voir l’exemple). mesure AB : le segment [AB] est tracé, l’élève le mesure à la règle graduée et tape sa longueur sous la figure, en cm entiers (mesure AB en mm : en mm entiers ; voir l’exemple). triangle ABC : … : [AB] est tracé, l’élève construit C par deux données, trois longueurs (compas, report), un côté et deux angles (rapporteur ; l’angle en C, ACB = 75, avec un angle en A ou en B : l’élève calcule d’abord l’autre), ou deux côtés et l’angle compris (voir les exemples) ; sur papier uni, les longueurs aussi en cm, à la règle graduée (AC = 4 cm ; BC = 5 cm, ou CAB = 50 ; AC = 4 cm : toutes en cm ou toutes par un segment à reporter ; voir les exemples) ; triangle rectangle : CAB = 90 à l’équerre, seul ou avec la longueur de [AC], et sur quadrillage AC = 3 carreaux ou AC = AB, et sur papier uni AC = 4 cm à la règle graduée (voir les exemples). Triangle puis mesures, sur la même ligne : triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC (une à trois mesures, séparées par « · », après un seul triangle de papier uni) : l’élève construit C, puis tape chaque mesure dans une case sous la figure ; une mesure nomme des points visibles de la figure (M = milieu(A, B)) ou le sommet C ; la longueur en cm (une décimale permise ; mesure MC en mm : en mm), juste à 1 mm près de la longueur de SON triangle arrondie au mm, l’angle (mesure ACB, le sommet au milieu) à 1° près ; le triangle est jugé d’abord, avec ses messages, et les mesures seulement s’il est juste ; la palette du triangle reçoit la règle graduée (longueur) et le rapporteur (angle), jamais notés (voir l’exemple). Triangle puis autres étapes, une ligne verifier: chacune : triangle ABC : AC = u ; BC = v, puis cercle c = cercle_circonscrit(A, B, C) (ou un point, une droite, un segment…) : un programme de construction sur papier uni ; le C des étapes d’après est celui que l’élève a construit, d’un côté de (AB) ou de l’autre ; chaque étape d’après doit se construire pour les deux C possibles (le cercle entier dans la fenêtre, d’un côté comme de l’autre) ; C doit être fixé par les données (pas CAB = 90 seul) ; pas avec les mesures du triangle (voir l’exemple). Pour un angle, à construire ou à mesurer : papier uni, seul dans la figure, et une fenêtre au plus deux fois plus large que haute (ou l’inverse), sinon le rapporteur serait illisible sur un petit écran. demidroite [CD) : l’élève trace à l’outil demi-droite la demi-droite d’origine C qui passe par D (outils: demidroite) ; la droite (CD), [DC) ou le segment [CD] ont chacun leur message. point F sur (AB) hors de [AB] : l’élève place un point qui remplit la condition, n’importe lequel (sur une droite (AB), un segment [AB] ou une demi-droite [AB), « hors de … » facultatif ; les bouts d’un segment en font partie) ; sur quadrillage seulement, et au moins un nœud de la fenêtre doit la remplir. Avec droite_par, segment [AC] et point E = intersection(droite(A, B), demidroite(C, D)), ils forment un programme de construction : chaque ligne est une étape, jugée dans l’ordre (« Étape 3 : … ») ; ce programme se trace aussi sur quadrillage (voir l’exemple). codes AB = AC ; angle droit A : les faits de l’énoncé sur un polygone tracé (côtés égaux, AB = AC = BC pour trois, au plus trois égalités ; angles égaux, angle B = angle C, au plus trois égalités ; angles droits) ; au sommet de plus de deux côtés (pied H d’une hauteur posé sur [BC], deux segments coupés en O : segment(O, C)), l’angle se nomme par trois lettres, le sommet au milieu (angle droit AHB, angle BAD = angle DAC) et chaque coin se code à part ; avec l’outil codes, l’élève les code (traits, petits arcs, petit carré), avec l’outil noms il nomme les sommets (voir les exemples) ; seul dans la figure. codes symetrique A ; B par d : la construction du symétrique de chaque point est tracée (l’axe d, A’, [AA’]) ; l’élève code l’angle droit au pied de [AA’] et ses deux moitiés (voir l’exemple) ; seule sur la ligne, outils: codes seul."
				},
				{
					key: 'outils',
					values:
						'droite, segment, point, equerre, compas, report, rapporteur, regle, colorier, noms, codes',
					defaultValue: 'celui de la vérification ; sans quadrillage, les instruments',
					description:
						'Les outils proposés à l’élève : droite (la règle) pour droite_par, demidroite pour demidroite [CD), segment pour carre, rectangle, symetrique et translation, point pour point ; un seul outil pour droite_par, carre, rectangle ; droite m = … reçoit la règle, l’équerre et le compas, avec ou sans quadrillage, et le report sur papier uni ; cercle c = cercle_circonscrit(…) la règle, l’équerre, le compas et le report, sans quadrillage ; cercle c = cercle(O, passant=A) le compas, avec ou sans quadrillage ; cercle c = cercle(O, rayon=distance(D, E)) le compas et le report, sans quadrillage ; segment AB = 6 cm la règle graduée (regle) et le segment, sans quadrillage, la règle graduée ne servant qu’à lui, au cercle de rayon donné en cm (cercle(O, rayon=4 cm) : règle graduée et compas) au triangle coté en cm (CAB = 90 ; AC = 4 cm : segment, équerre, règle graduée ; AC = 4 cm ; BC = 5 cm : segment, compas, règle graduée ; CAB = 50 ; AC = 4 cm : segment, rapporteur, règle graduée, compas) au carré ou rectangle coté (carre A ; B ; C ; D : segment, équerre, règle graduée), au rectangle sans équerre (AB = 4 cm ; AC = 6 cm : segment, compas, règle graduée), au losange (losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm : segment, compas, règle graduée ; DAB = 60 : segment, rapporteur, compas, règle graduée) et au segment à mesurer (mesure AB : la règle graduée seule). Avec un quadrillage (grille:) et le segment ou le point, chaque toucher va au nœud le plus proche. Sans quadrillage, point et symetrique reçoivent une palette d’instruments (droite, equerre, compas, et point ou segment ; le rapporteur en plus pour un point image par une rotation, la règle graduée pour un point image par une homothétie ; le report, déjà dans la palette, sert au point image par une translation) : l’équerre trace la perpendiculaire à une droite par un point, le compas un cercle par son centre et un point ; chaque toucher s’aimante sur un point, une intersection de deux traits ou un trait. Écrire outils: pour restreindre la palette.'
				},
				{
					key: 'gestes',
					values: 'un nombre entier de 1 à 20',
					defaultValue: 'aucun budget',
					description:
						'Fait de la figure une épure : une construction à la règle et au compas seuls, sur papier uni, en un nombre de gestes visé. Un geste est un trait encore là à la fin (droite, segment, cercle, report) ; un trait effacé ou un point placé ne compte pas. Une construction juste mais plus longue reste juste, avec le message « Construite en 5 gestes, on peut en 4. » ; le nombre visé n’est pas montré avant de valider. Une seule vérification, parmi droite m = …, point M = …, cercle c = …, triangle ABC : … et regulier 4 sur A ; B (de côté [AB], déjà tracé, d’un côté ou de l’autre) ou regulier 6 dans O ; A (inscrit dans le cercle de centre O, de sommet A) : un polygone régulier de 3, 4 ou 6 côtés, tracés en segments ; la perpendiculaire et la parallèle s’y construisent sans équerre. Une droite ou un point y admet toute expression, comme la tangente droite t = perpendiculaire(A, droite(O, A)). Pour une droite ou un point à construire, l’élève peut partir d’un point quelconque d’un cercle déjà tracé. Les points cachés (visible=faux) ne servent pas de départ. Demande la solution (tracer:). Une épure n’est jamais tirée dans un jeu de classe.'
				},
				{
					key: 'tracer',
					values:
						'c = cercle(A, passant=B) · c = cercle(O, rayon=distance(A, B)) · d = droite(P, Q) · s = segment(P, Q) · P = intersection(c, d, 1)',
					defaultValue: null,
					description:
						'La solution de l’épure, une ligne par trait, dans l’ordre : autant de traits que gestes:. Une ligne P = intersection(…) nomme un croisement (1 ou 2 quand il y en a deux) et ne compte pas ; il doit être dans la fenêtre. La solution est jugée comme celle d’un élève à chaque tirage : une solution fausse ou infaisable refuse le modèle. Elle sert de corrigé.'
				},
				{
					key: 'nommer',
					values: 'des points séparés par des virgules, comme P, R',
					defaultValue: 'aucun point nommé',
					description:
						'Les points que le texte de la correction cite : un croisement d’une ligne tracer:, ou un point caché de la figure (visible=faux). Ils sont marqués et nommés sur la figure du corrigé seulement, à l’écran et au PDF. Un point déjà visible, le point à construire, un point hors de la fenêtre ou un croisement qui tombe sur un point visible sont refusés (prendre alors l’autre croisement).'
				},
				{
					key: 'fenetre, taille…',
					values: 'comme pour le bloc figure',
					defaultValue: 'comme pour le bloc figure',
					description:
						'L’en-tête de la figure de départ, sans deplacable: ni rendu: (elle ne se déplace jamais). Sans repère ni quadrillage, l’élève trace sur une feuille blanche.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Tracer la droite (AB), avec un point piège',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'outils: droite',
				'verifier: droite_par A ; B',
				'---',
				'A = point(1, 2)',
				'B = point(7, 2)',
				'C = point(4, 5)'
			),
			explanation:
				'Le point C ne doit pas être pris : sans lui, l’élève ne pourrait pas se tromper (le doigt est aimanté sur les points).'
		},
		{
			title: 'Épure : la médiatrice en 3 gestes, à la règle et au compas',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite m = mediatrice(A, B)',
				'gestes: 3',
				'tracer: c = cercle(A, passant=B)',
				'tracer: d = cercle(B, passant=A)',
				'tracer: P = intersection(c, d, 1)',
				'tracer: Q = intersection(c, d, 2)',
				'tracer: m = droite(P, Q)',
				'---',
				'A = point(3, 3)',
				'B = point(7, 4)'
			),
			explanation:
				'gestes: 3 : deux cercles et une droite. Les lignes tracer: donnent la solution de l’auteur : elle est jugée à l’écriture et sert de corrigé. Un élève qui laisse un trait de plus a juste, et lit « Construite en 4 gestes, on peut en 3. »'
		},
		{
			title: 'Épure : le triangle équilatéral inscrit dans un cercle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: regulier 3 dans O ; A',
				'gestes: 5',
				'tracer: d = droite(O, A)',
				'tracer: D = intersection(d, c, 1)',
				'tracer: k = cercle(D, passant=O)',
				'tracer: B = intersection(c, k, 1)',
				'tracer: C = intersection(c, k, 2)',
				'tracer: x = segment(A, B)',
				'tracer: y = segment(B, C)',
				'tracer: z = segment(C, A)',
				'---',
				'O = point(5, 4)',
				'A = point(7, 4.6)',
				'c = cercle(O, passant=A)'
			),
			explanation:
				'regulier 3 dans O ; A : trois côtés, dans le cercle de centre O, de sommet A. Les côtés comptent comme des gestes et se tracent en segments ; un côté tracé en droite dépasse, la réponse est fausse. « regulier 4 sur A ; B » demande le carré de côté [AB].'
		},
		{
			title: 'Droite, segment, demi-droite et point sous condition',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'grille: 1',
				'outils: droite, segment, demidroite, point',
				'verifier: droite_par A ; B',
				'verifier: segment [AC]',
				'verifier: demidroite [CD)',
				'verifier: point E = intersection(droite(A, B), demidroite(C, D))',
				'verifier: point F sur (AB) hors de [AB]',
				'---',
				'A = point(1, 2)',
				'B = point(3, 2)',
				'C = point(5, 6)',
				'D = point(5, 4)'
			),
			explanation:
				'Tracer (AB), [AC] et [CD), placer E à l’intersection de (AB) et [CD), puis un point F sur (AB) qui n’est pas sur [AB] : tout nœud de (AB) hors de [AB] est juste ; sur A ou sur B, c’est faux.'
		},
		{
			title: 'Deux droites à tracer',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'verifier: droite_par A ; B',
				'verifier: droite_par A ; C',
				'---',
				'A = point(2, 1)',
				'B = point(8, 2)',
				'C = point(4, 5)'
			),
			explanation: 'Une ligne par droite attendue ; il faut toutes les tracer, et rien de plus.'
		},
		{
			title: 'Terminer un carré sur quadrillage, sans lettres',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'outils: segment',
				'verifier: carre A ; B',
				'---',
				'A = point(2, 4, visible=faux)',
				'B = point(5, 4, visible=faux)',
				'ab = segment(A, B)'
			),
			explanation:
				'Le côté [AB] est tracé, ses sommets sont cachés. Un côté tracé en plusieurs morceaux est accepté ; un trait qui dépasse ou qui ne suit pas les lignes est faux.'
		},
		{
			title: 'Terminer un carré sur papier pointé',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'papier: pointé',
				'outils: segment',
				'verifier: carre A ; B',
				'---',
				'A = point(2, 4, visible=faux)',
				'B = point(5, 4, visible=faux)',
				'ab = segment(A, B)'
			),
			explanation:
				'papier: pointé dessine un point à chaque nœud, sans lignes. Le reste est celui du quadrillage : chaque toucher va au point le plus proche, la correction et les messages sont les mêmes (les longueurs en carreaux). Toute vérification sur quadrillage se fait aussi sur papier pointé.'
		},
		{
			title: 'Symétrique sur papier triangulaire',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 8 ; 0 ; 6',
				'grille: 1',
				'papier: triangulaire',
				'outils: segment',
				'verifier: symetrique par d',
				'---',
				'P = point(4, 0, visible=faux)',
				'Q = point(4.5, sqrt(3)/2, visible=faux)',
				'd = droite(P, Q)',
				'A = point(5, 0)',
				'B = point(7, 0)',
				'C = point(6.5, sqrt(3)/2)',
				'ab = segment(A, B)',
				'bc = segment(B, C)'
			),
			explanation:
				'papier: triangulaire dessine les points d’un réseau de triangles équilatéraux ; chaque toucher va au point le plus proche. Les hauteurs des rangées s’écrivent avec sqrt(3)/2. L’axe suit une ligne du réseau (ici à 60°) ou lui est perpendiculaire : le symétrique tombe sur des points. Sur ce papier (et sur papier hexagonal), seulement des points à placer (symétrie, rotation de 60° ou 120°) et le symétrique d’une figure ; un point attendu hors du réseau est refusé.'
		},
		{
			title: 'Compléter un pavé en perspective cavalière, sur quadrillage',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 14 ; 0 ; 10',
				'grille: 1',
				'verifier: pave A ; B ; C ; D ; E ; F ; G ; H',
				'---',
				'A = point(3, 2)',
				'B = point(8, 2)',
				'C = point(8, 6)',
				'D = point(3, 6)',
				'E = point(5, 4)',
				'polygone(A, B, C, D)',
				'segment(A, E, trait="tirets")'
			),
			explanation:
				'La face de devant ABCD (un rectangle aux bords du quadrillage, sommets dans l’ordre ; un carré pour un cube) et la fuyante [AE] sont tracées ; l’élève trace les sept autres arêtes au segment, de nœud en nœud, avec un interrupteur Trait plein · Tirets. E, F, G, H sont derrière A, B, C, D. Le sommet caché est celui du fond qui est derrière le coin d’où part la fuyante vers l’intérieur de la face (fuyante vers le haut à droite : E, derrière A) : ses trois arêtes se tracent en tirets, et [AE] aussi quand c’est elle (le bloc refuse sinon, avec la ligne à écrire). F ; G ; H nomment les sommets du fond dans les messages et la correction (ils ne sont pas dans la figure) ; sans eux, ou avec A à E en visible=faux, les messages disent où est l’arête. Faux : un trait qui n’est pas une arête (diagonale, fuyante de travers, trait qui dépasse), une arête oubliée, une arête dans le mauvais style ; une arête donnée repassée ne compte pas. Seul dans la figure, au segment seul.'
		},
		{
			title: 'Tracer le symétrique d’un triangle (axe vertical)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'verifier: symetrique par d',
				'---',
				'P = point(6, 0, visible=faux)',
				'Q = point(6, 8, visible=faux)',
				'd = droite(P, Q)',
				'A = point(2, 2)',
				'B = point(4, 2)',
				'C = point(4, 6)',
				'polygone(A, B, C)'
			),
			explanation:
				'L’élève trace le triangle retourné de l’autre côté de d. Une figure seulement glissée reçoit « Ta figure a glissé » ; un trait repassé sur le triangle ou sur l’axe ne compte pas. Pour « compléter une figure pour la rendre symétrique », donner la moitié qui touche l’axe (segments) : l’élève trace l’autre moitié.'
		},
		{
			title: 'Tracer le symétrique d’une droite et d’un cercle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'outils: segment, droite, compas',
				'verifier: symetrique par d',
				'---',
				'P = point(6, 0, visible=faux)',
				'Q = point(6, 8, visible=faux)',
				'd = droite(P, Q)',
				'A = point(1, 1)',
				'B = point(3, 2)',
				'droite(A, B)',
				'O = point(3, 5)',
				'M = point(3, 7)',
				'cercle(O, passant=M)'
			),
			explanation:
				'Les droites, demi-droites et cercles de la figure se transforment aussi : l’élève trace la droite image à l’outil droite, la demi-droite à l’outil demidroite, le cercle au compas (son centre est l’image de O, même rayon). Messages : un segment sur la droite image (« Une droite ne s’arrête pas »), une demi-droite à l’envers, un cercle de même centre mais d’un autre rayon, ou de même rayon mais mal placé. Chaque outil d’image s’écrit dans outils: (sinon le bloc le demande).'
		},
		{
			title: 'Symétrie centrale',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'verifier: symetrique par O',
				'---',
				'O = point(6, 4)',
				'A = point(2, 2)',
				'B = point(4, 2)',
				'C = point(4, 3)',
				'segment(A, B)',
				'segment(B, C)'
			),
			explanation: 'Après « par », un point : le symétrique fait un demi-tour autour de O.'
		},
		{
			title: 'Tracer l’image d’un triangle par une translation',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'verifier: translation de A vers B',
				'---',
				'E = point(4, 3)',
				'F = point(7, 3)',
				'G = point(4, 5)',
				'polygone(E, F, G)',
				'A = point(1, 6)',
				'B = point(4, 7)',
				'vecteur(A, B)'
			),
			explanation:
				'L’élève trace au segment l’image du triangle EFG par la translation qui transforme A en B (3 carreaux à droite, 1 en haut). La flèche n’est pas à transformer ; un trait repassé sur le triangle ou sur la flèche ne compte pas, une image en morceaux est juste. Messages : une figure glissée dans le mauvais sens (de B vers A), glissée d’un autre vecteur (« compte les carreaux »), retournée (« sans la retourner »), la flèche déplacée (« elle ne se déplace pas »), incomplète, ou qui dépasse.'
		},
		{
			title: 'Placer le symétrique d’un point (axe oblique)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'grille: 1',
				"verifier: point A' = symetrie(A, axe=d)",
				'---',
				'P = point(1, 1, visible=faux)',
				'Q = point(7, 7, visible=faux)',
				'd = droite(P, Q)',
				'A = point(2, 5)'
			),
			explanation:
				'L’élève place A’ en (5 ; 2). À la même distance de l’axe mais à l’horizontale de A, il lit « Le segment [AA’] doit être perpendiculaire à l’axe » ; sur la perpendiculaire mais trop près ou trop loin, « A’ doit être à la même distance de l’axe que A ». Plusieurs points : une ligne « verifier: point … » par point.'
		},
		{
			title: 'Construire le symétrique d’un point sur papier uni',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				"verifier: point A' = symetrie(A, axe=d)",
				'---',
				'P = point(1, 1, visible=faux)',
				'Q = point(7, 7, visible=faux)',
				'd = droite(P, Q)',
				'A = point(2, 5)'
			),
			explanation:
				'Sans grille:, l’élève reçoit la règle, l’équerre, le compas et le point. Il trace la perpendiculaire à d par A (équerre), pique le compas au pied de cette perpendiculaire et l’ouvre jusqu’à A, puis place A’ à l’autre intersection. Deux cercles centrés sur l’axe et passant par A donnent aussi A’. Un point posé à l’œil, même pile au bon endroit, est faux : « Ton point est placé à l’œil : construis-le avec tes instruments. »'
		},
		{
			title: 'Construire l’image d’un point par une rotation sur papier uni',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				"verifier: point A' = rotation(A, centre=O, angle=50)",
				'---',
				'O = point(4, 4)',
				'A = point(8, 4)'
			),
			explanation:
				'Sans grille:, l’élève reçoit le rapporteur en plus des instruments. Il pose le rapporteur en O, sa base vers A, marque 50°, trace la droite de O par ce repère, puis le cercle de centre O passant par A ; A’ est à leur intersection. Messages : tourné dans l’autre sens (« Tu as tourné dans le mauvais sens : … »), à la bonne distance mais au mauvais angle (« L’angle AOA’ doit mesurer 50°. »), dans la bonne direction mais à la mauvaise distance (« OA’ doit être égal à OA : garde l’écartement du compas. »). À la correction : [OA] et [OA’] codés égaux, et l’arc de l’angle. Angle négatif : sens des aiguilles d’une montre.'
		},
		{
			title: 'Construire l’image d’un point par une homothétie sur papier uni',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				"verifier: point A' = homothetie(A, centre=O, rapport=1.5)",
				'---',
				'O = point(4, 4)',
				'A = point(8, 4)'
			),
			explanation:
				'Sans grille:, l’élève reçoit la règle graduée en plus des instruments. Il mesure OA (4 cm), calcule OA’ = 1,5 × 4 = 6 cm, pose la règle graduée 0 en O le long de (OA) et marque A’ sur la graduation 6 cm (rapport négatif : de l’autre côté de O, la règle posée le long de la droite (OA) tracée). Messages : pas sur (OA) (« O, A et A’ doivent être alignés. »), du mauvais côté de O (« Le rapport est positif : A’ est du même côté de O que A. »), à la mauvaise graduation (« OA’ doit mesurer 1,5 fois OA. »). À la correction : [OA] et [OA’] en pointillés. OA et OA’ doivent tomber sur un millimètre.'
		},
		{
			title: 'Construire l’image d’un point par une translation sur papier uni',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				"verifier: point M' = translation(M, vecteur=(A, B))",
				'---',
				'A = point(1, 6)',
				'B = point(4, 7)',
				'vecteur(A, B)',
				'M = point(5, 2)'
			),
			explanation:
				'Sans grille:, M’ est le 4e sommet du parallélogramme ABM’M. L’élève prend l’écartement AM au report et le pique en B, puis l’écartement AB et le pique en M ; M’ est à l’intersection des deux arcs (les parallèles à l’équerre marchent aussi). Messages : glissé dans l’autre sens (« Tu as fait glisser dans le mauvais sens : la translation va de A vers B. »), à l’autre intersection (« Avec ce point, ABM’M est croisé : prends l’autre intersection. »). À la correction : [AM], [BM’] et [MM’] en pointillés, côtés opposés codés. M ne doit pas être sur la droite (AB) (parallélogramme aplati).'
		},
		{
			title: 'Construire la médiatrice d’un segment',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite m = mediatrice(A, B)',
				'---',
				'A = point(3, 4)',
				'B = point(6, 5)',
				'segment(A, B)'
			),
			explanation:
				'L’élève reçoit la règle, l’équerre, le compas et le report. Il trace deux cercles de même rayon centrés en A et en B (compas ouvert de A à B, ou un écartement pris au report), puis la droite par leurs deux intersections. Une droite perpendiculaire à [AB] hors du milieu : « Ta droite est perpendiculaire à [AB] mais ne passe pas par son milieu » ; une droite tracée sans passer par des points construits : « Ta droite est tracée à l’œil ». À la correction, la médiatrice en pointillés, l’angle droit et les moitiés codés.'
		},
		{
			title: 'Deux médiatrices et leur point d’intersection',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 10',
				'outils: droite, compas, point',
				'verifier: droite m = mediatrice(A, B)',
				"verifier: droite m' = mediatrice(A, C)",
				"verifier: point O = intersection(m, m')",
				'---',
				'A = point(3, 3)',
				'B = point(7, 3)',
				'C = point(4, 7)',
				'polygone(A, B, C)'
			),
			explanation:
				'Un programme de construction : chaque ligne est une étape, jugée dans l’ordre. L’élève construit au compas la médiatrice de [AB], puis celle de [AC], et marque leur point d’intersection O ; le point reprend les droites par leur nom (m, m’). Une médiatrice tracée à l’œil : « Étape 2 : Ta droite est tracée à l’œil : construis-la avec tes instruments. » ; O posé ailleurs qu’au croisement : « Étape 3 : … ». Une troisième médiatrice avant le point en fait une étape de plus (les médiatrices d’un triangle sont concourantes). Papier uni seulement ; un point qui nomme une droite d’une étape d’après est refusé.'
		},
		{
			title: 'Construire la bissectrice d’un angle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: droite d = bissectrice(A, O, B)',
				'---',
				'O = point(2, 2)',
				'A = point(8, 3)',
				'B = point(4, 7)',
				'x = demidroite(O, A)',
				'y = demidroite(O, B)'
			),
			explanation:
				'L’élève reçoit la règle, l’équerre, le compas et le report. Il pique le compas en O, ouvert comme il veut : l’arc coupe [OA) et [OB) en deux points ; il trace deux arcs de même rayon centrés en ces points (compas de l’un à l’autre, ou un écartement pris au report), puis la droite de O à leur intersection. Une droite tracée sans passer par des points construits : « Ta bissectrice est tracée à l’œil » ; une droite qui ne part pas de O : « Ta bissectrice doit partir du sommet O » ; des arcs piqués sur le prolongement d’un côté : « Ta droite partage l’angle voisin, pas l’angle AOB ». Avec outils: droite, compas, rapporteur, la bissectrice se trace aussi au rapporteur (repère à la moitié de la mesure), à 1° près. À la correction, la bissectrice en pointillés, les deux demi-angles codés et les arcs de la construction en traits fins.'
		},
		{
			title: 'Construire le cercle circonscrit à un triangle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: cercle c = cercle_circonscrit(A, B, C)',
				'---',
				'A = point(3, 4)',
				'B = point(7, 4)',
				'C = point(4, 7)',
				'triangle(A, B, C)'
			),
			explanation:
				'L’élève reçoit la règle, l’équerre, le compas et le report. Il construit deux médiatrices (deux cercles de même rayon centrés aux bouts d’un côté, au compas ou au report, la droite par leurs intersections), pique le compas à leur intersection et l’ouvre jusqu’à un sommet. Un cercle dont le centre n’est pas construit : « Ton cercle est tracé à l’œil » ; le bon centre mais pas le bon rayon : « Ton cercle a le bon centre mais ne passe pas par les sommets du triangle » ; un centre sur une seule médiatrice : « Ton cercle passe par A et B mais pas par C ». À la correction, le cercle et son centre en pointillés, et deux médiatrices en traits fins.'
		},
		{
			title: 'Construire un triangle, puis son cercle circonscrit',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 13',
				'outils: segment, droite, compas, report',
				'verifier: triangle ABC : AC = u ; BC = v',
				'verifier: cercle c = cercle_circonscrit(A, B, C)',
				'---',
				'A = point(3, 6)',
				'B = point(9, 6)',
				's = segment(A, B)',
				'u = segment(point(1, 12.5), point(6, 12.5))',
				'v = segment(point(7, 12.5), point(11, 12.5))'
			),
			explanation:
				'Un programme de construction en deux étapes. L’élève construit C au report (les longueurs u et v piquées en A et en B), trace [AC] et [BC], puis deux médiatrices de SON triangle et le cercle de centre leur croisement ; C au-dessus ou au-dessous de (AB), les deux sont justes. C placé à l’œil : « Étape 1 : … » (le message du triangle), le cercle n’est pas jugé ; un cercle dont le centre n’est pas construit : « Étape 2 : Ton cercle est tracé à l’œil… ». Papier uni seulement ; le cercle doit tenir dans la fenêtre pour les deux C possibles. Le triangle rectangle (CAB = 90 ; AC = u, à l’équerre) se suit aussi de son cercle.'
		},
		{
			title: 'Tracer un cercle de centre donné, sur quadrillage',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'grille: 1',
				'verifier: cercle c = cercle(O, passant=A)',
				'---',
				'O = point(5, 4)',
				'A = point(7, 5)'
			),
			explanation:
				'L’élève reçoit le compas ; chaque toucher va au nœud le plus proche. Il pique en O et ouvre jusqu’à A (ou jusqu’à un autre nœud du même cercle). Compas piqué ailleurs : « Pique ton compas en O » ; bon centre mais pas jusqu’à A : « Ton cercle a le bon centre mais ne passe pas par A ». Sans grille:, la même vérification sur papier uni : le compas s’aimante sur O et A ; ouvert à l’œil au bon rayon : « Ton compas est ouvert à l’œil : ouvre-le jusqu’à A ».'
		},
		{
			title: 'Tracer un cercle de rayon donné par un segment',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: cercle c = cercle(O, rayon=distance(D, E))',
				'---',
				'O = point(3, 4)',
				'D = point(6, 1)',
				'E = point(8, 1)',
				'segment(D, E)'
			),
			explanation:
				'L’élève reçoit le compas et le report. Il prend l’écartement [DE] au report et le pique en O. Rayon pris au compas à l’œil, ou autre longueur reportée : « Ton cercle a le bon centre mais pas le bon rayon : reporte la longueur DE ».'
		},
		{
			title: 'Construire un triangle de trois longueurs données',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 9',
				'verifier: triangle ABC : AC = u ; BC = v',
				'---',
				'A = point(2, 2)',
				'B = point(8, 2)',
				's = segment(A, B)',
				'u = segment(point(1, 8), point(5, 8))',
				'v = segment(point(7, 8), point(10, 8))',
				'texte(2.5, 8.5, "4 cm")',
				'texte(8, 8.5, "3 cm")'
			),
			explanation:
				'Le côté [AB] est tracé ; les longueurs de [AC] et [BC] sont données par les segments u et v (ou par deux points : « AC = AB » pour un triangle isocèle). L’élève reçoit le segment, le compas, le report et la règle : avec le report, il prend l’écartement de u (ses deux bouts s’aimantent), pique en A, puis fait de même avec v en B ; il trace [AC] et [BC] jusqu’à une intersection. Les deux triangles, de part et d’autre de (AB), sont justes. Un sommet hors d’une intersection de cercles construits : « Ton sommet C est placé à l’œil » ; un côté trop long ou trop court : « Ton côté [AC] n’a pas la bonne longueur ». Trois longueurs qui ne font pas un triangle sont refusées à la publication. À la correction, les côtés en pointillés, les arcs de report en traits fins, les longueurs codées.'
		},
		{
			title: 'Construire un triangle par un côté et deux angles (rapporteur)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : CAB = 40 ; ABC = 65',
				'---',
				'A = point(3, 2)',
				'B = point(9, 2)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] est tracé ; « CAB = 40 ; ABC = 65 » donne l’angle en A et l’angle en B (le sommet au milieu, mesures entières de 1 à 179, une variable du modèle convient : CAB = {{a}}). L’énoncé dit les mesures à l’élève. Il reçoit le rapporteur, la règle et le segment : il pose le rapporteur en A sur [AB), place un repère à 40, trace à la règle la droite de A au repère, fait de même en B, puis trace [AC] et [BC] jusqu’au croisement des deux droites. Les deux triangles, de part et d’autre de (AB), sont justes. Un sommet hors du croisement de deux côtés tracés depuis un repère : « Ton sommet C est placé à l’œil » ; un angle d’un côté de [AB] et l’autre de l’autre : « Tes deux angles sont tracés de part et d’autre de [AB] » ; 115° au lieu de 65° : « tu as lu la mauvaise graduation du rapporteur ». Refusés à la publication : deux angles qui font 180° ou plus, un rapporteur qui sort de la figure en A ou en B (le rayon est 0,35 du plus petit côté de la fenêtre), les deux sommets C hors de la fenêtre. À la correction, les côtés en pointillés et les deux angles codés.'
		},
		{
			title: 'Construire un triangle dont un angle donné n’est pas sur [AB]',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : CAB = 40 ; ACB = 75',
				'---',
				'A = point(3, 2)',
				'B = point(9, 2)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] est tracé ; « CAB = 40 ; ACB = 75 » donne l’angle en A et l’angle en C, qui n’est pas sur [AB] : l’élève calcule d’abord l’angle en B (180 − 40 − 75 = 65°), puis construit comme pour un côté et deux angles, au rapporteur en A et en B. L’énoncé dit les deux mesures données. Message propre : 75° posé en B, « 75°, c’est l’angle en C : calcule d’abord l’angle en B. » ; les autres messages sont ceux du triangle par un côté et deux angles. L’angle en C se donne avec un angle en A ou en B, jamais avec une longueur ; refusés à la publication : deux angles qui font 180° ou plus. À la correction, les côtés en pointillés et les angles en A et en B codés.'
		},
		{
			title: 'Construire un triangle par deux côtés et l’angle compris',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : AC = u ; CAB = 50',
				'---',
				'A = point(3, 2)',
				'B = point(9, 2)',
				's = segment(A, B)',
				'u = segment(point(0.5, 7.5), point(4.5, 7.5))',
				'texte(2.5, 7.9, "4 cm")'
			),
			explanation:
				'Le côté [AB] est tracé, la longueur de [AC] est donnée par le segment u, l’angle en A par sa mesure (l’angle compris entre [AB] et [AC] : avec « AC = u », l’angle en A ; avec « BC = v », l’angle en B). L’élève reçoit le rapporteur, la règle, le segment, le report et le compas : repère à 50 en A, droite de A au repère, report de u piqué en A, puis [AC] et [BC] jusqu’au croisement de la droite et de l’arc. Un sommet pris de l’autre côté de A : « Ton angle CAB mesure 130° au lieu de 50° » ; une mauvaise longueur : « Ton côté [AC] n’a pas la bonne longueur ».'
		},
		{
			title: 'Construire un triangle rectangle à l’équerre',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : CAB = 90 ; AC = u',
				'---',
				'A = point(3, 2)',
				'B = point(9, 2)',
				's = segment(A, B)',
				'u = segment(point(6, 6.5), point(10, 6.5))',
				'texte(8, 6.9, "4 cm")'
			),
			explanation:
				'Le côté [AB] est tracé ; « CAB = 90 » demande l’angle droit en A, construit à l’équerre (pas au rapporteur), et « AC = u » la longueur de [AC] (ou « AC = AB », deux points). L’élève reçoit le segment, l’équerre et le report : équerre le long de (AB) en A, report de u piqué en A, puis [AC] et [BC] jusqu’au croisement de la perpendiculaire et de l’arc. Les deux côtés de (AB) sont justes. « CAB = 90 » seul : un triangle rectangle quelconque, C n’importe où sur la perpendiculaire (palette : segment, équerre). L’angle droit se donne seul ou avec le côté qui le porte (ni l’hypoténuse, ni un autre angle). Un côté sans équerre : « Ton côté [AC] est tracé à l’œil : utilise l’équerre » ; un angle qui n’est pas droit : « Ton angle en A n’est pas droit : trace la perpendiculaire à (AB) avec l’équerre ». À la correction, la perpendiculaire et l’arc en traits fins, l’angle droit codé.'
		},
		{
			title: 'Construire un triangle rectangle sur quadrillage',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'grille: 1',
				'verifier: triangle ABC : CAB = 90 ; AC = 4 carreaux',
				'---',
				'A = point(2, 2)',
				'B = point(8, 2)',
				's = segment(A, B)'
			),
			explanation:
				'Sur quadrillage, sans instrument : l’élève trace [AC] et [BC] au segment, de nœud en nœud. « AC = 4 carreaux » (l’unité est obligatoire) demande [AB] sur une ligne du quadrillage ; pour [AB] en oblique, donner « AC = AB » (le triangle rectangle isocèle : pas de (3 ; 1) → (−1 ; 3)) ; « CAB = 90 » seul : C sur n’importe quel nœud de la perpendiculaire. A et B sur des nœuds. Le report d’un segment (« AC = u ») se fait sur papier uni. Messages : « Ton angle en A n’est pas droit », « Ton côté [AC] mesure 5 carreaux au lieu de 4 ».'
		},
		{
			title: 'Construire un triangle rectangle coté en cm (règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : CAB = 90 ; AC = 4 cm',
				'---',
				'A = point(3, 2)',
				'B = point(9, 2)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] est tracé ; « CAB = 90 » demande l’angle droit en A, à l’équerre, et « AC = 4 cm » la longueur de [AC] à la règle graduée (aussi « 3,5 cm », « 3 cm 5 mm », « 35 mm » : au millimètre près ; une unité de la figure vaut 1 cm). L’élève reçoit le segment, l’équerre et la règle graduée : équerre le long de (AB) en A, règle posée le 0 en A le long de la perpendiculaire, [AC] arrêté sur la graduation, puis [BC]. Les deux côtés de (AB) sont justes. Messages : « Ton côté [AC] est tracé à l’œil : utilise l’équerre » ; un C hors d’une graduation d’une règle posée en A avant le côté : « Ton point C est placé à l’œil : arrête [AC] sur une graduation de la règle » ; « Ton côté [AC] mesure 3,8 cm au lieu de 4 cm » (lu au bout du trait : [AC] prolongé au-delà de C mesure ce qu’il montre) ; plusieurs C : « Trace un seul triangle ABC ». Papier uni seulement ; refusés à la publication : un côté plus long que la règle, C hors de la fenêtre des deux côtés. À la correction, la perpendiculaire, la règle posée en A et l’angle droit codé.'
		},
		{
			title: 'Construire un triangle rectangle dont l’hypoténuse est donnée (équerre et compas)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: triangle ABC : CAB = 90 ; BC = 5 cm',
				'---',
				'A = point(3, 2)',
				'B = point(7, 2)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] est tracé ; « CAB = 90 » demande l’angle droit en A, à l’équerre, et « BC = 5 cm » la longueur de l’hypoténuse [BC], le côté opposé à l’angle droit. L’élève reçoit le segment, l’équerre, le compas et la règle graduée : équerre le long de (AB) en A, compas ouvert sur 5 cm à la règle et piqué en B, C au croisement de l’arc et de la perpendiculaire, puis [AC] et [BC]. Aussi « BC = w » (un segment de la figure à reporter : segment, équerre et report, report de w piqué en B). Les deux côtés de (AB) sont justes. Messages : « Ton côté [AC] est tracé à l’œil : utilise l’équerre » ; C sans arc du compas piqué en B (la règle tournée autour de B, par exemple) : « Ton sommet C est placé à l’œil : construis-le avec ton compas » ; un compas (ou le report) piqué en A qui passe par C : « Ton compas est piqué en A : c’est [BC] qui mesure 5 cm, pique-le en B » ; compas ouvert sans la règle : le message du compas ; « Ton côté [BC] mesure 6 cm au lieu de 5 cm » ; plusieurs C : « Trace un seul triangle ABC ». Papier uni seulement ; refusés à la publication : une hypoténuse pas plus longue que [AB], plus longue que la règle, C hors de la fenêtre des deux côtés. À la correction, la perpendiculaire, l’arc du compas, la règle posée en B et l’angle droit codé.'
		},
		{
			title: 'Construire un triangle de trois longueurs en cm (compas et règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 9',
				'verifier: triangle ABC : AC = 4 cm ; BC = 5 cm',
				'---',
				'A = point(3, 4)',
				'B = point(9, 4)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] (6 cm) est tracé ; « AC = 4 cm ; BC = 5 cm » donne les deux autres longueurs, au millimètre près (aussi « 3,5 cm », « 3 cm 5 mm », « 35 mm » ; une unité de la figure vaut 1 cm). L’élève reçoit le segment, le compas et la règle graduée (pas le report : la longueur se prend sur la règle) : règle posée le 0 en A, compas piqué en A et ouvert sur la graduation de 4 cm (l’ouverture s’y aimante), de même en B à 5 cm, puis [AC] et [BC] jusqu’au croisement. Les deux côtés de (AB) sont justes. Messages : « Ton sommet C est placé à l’œil : construis-le avec ton compas » ; un compas qui n’est pas ouvert sur une graduation d’une règle posée à son centre avant lui : « Ton compas est ouvert à l’œil : ouvre-le sur une graduation de la règle » ; « Ton côté [AC] mesure 3,8 cm au lieu de 4 cm » (lu au bout du trait : [AC] prolongé au-delà de C mesure ce qu’il montre) ; plusieurs C : « Trace un seul triangle ABC ». Papier uni seulement ; toutes les longueurs en cm ou toutes par un segment à reporter ; refusés à la publication : un triangle impossible, un côté plus long que la règle, C hors de la fenêtre des deux côtés. À la correction, les règles posées en A et en B et les arcs de 4 cm et 5 cm.'
		},
		{
			title: 'Construire un triangle par deux côtés en cm et l’angle compris',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 13 ; 0 ; 9',
				'verifier: triangle ABC : CAB = 50 ; AC = 4 cm',
				'---',
				'A = point(4, 4)',
				'B = point(9, 4)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] (5 cm) est tracé ; « CAB = 50 » demande l’angle en A, au rapporteur, et « AC = 4 cm » la longueur de [AC], au millimètre près. L’élève reçoit le segment, le rapporteur, la règle graduée et le compas : rapporteur posé en A sur [AB], repère à 50°, puis C à 4 cm de A sur le côté de l’angle, au choix sur la graduation de la règle posée le 0 en A le long du côté, ou à l’arc du compas ouvert à 4 cm sur la règle ; puis [AC] et [BC]. Les deux côtés de (AB) sont justes. Messages : « Ton sommet C est placé à l’œil : trace ses côtés avec le rapporteur » ; « Ton point C est placé à l’œil : arrête [AC] sur une graduation de la règle » ; « Ton compas est ouvert à l’œil : ouvre-le sur une graduation de la règle » ; « Ton côté [AC] mesure 3,8 cm au lieu de 4 cm » ; « Ton angle CAB mesure 40° au lieu de 50° » ; plusieurs C : « Trace un seul triangle ABC ». Papier uni seulement ; refusés à la publication : un côté plus long que la règle, le rapporteur qui sort de la figure, C hors de la fenêtre des deux côtés. À la correction, la règle posée en A le long du côté et l’angle codé.'
		},
		{
			title: 'Construire un carré coté en cm, papier uni (équerre et règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 9',
				'verifier: carre A ; B ; C ; D',
				'---',
				'A = point(3, 1)',
				'B = point(9, 1)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] (6 cm) est tracé ; C et D nomment les deux autres sommets (absents de la figure, ils servent aux messages). L’élève reçoit le segment, l’équerre et la règle graduée : perpendiculaire à (AB) en B à l’équerre, règle posée le 0 en B, [BC] arrêté sur la graduation de 6 cm ; de même en A pour D (ou D au croisement de la perpendiculaire en A et de la perpendiculaire à (BC) en C) ; puis [CD]. Les deux côtés de (AB) sont justes. Rectangle : « rectangle A ; B ; C ; D : BC = 3 cm » (au millimètre près). Messages : « Il manque le côté [BC] », « Ta figure n’est pas fermée », « Trace un seul carré ABCD », « Ton côté [BC] est tracé à l’œil : utilise l’équerre », « Ton point C est placé à l’œil : arrête [BC] sur une graduation de la règle », « Ton côté [BC] mesure 5,8 cm au lieu de 6 cm », puis trait de trop, trait qui dépasse. Papier uni seulement, seul dans la figure ; refusés à la publication : [AB] pas au millimètre près, C ou D déjà dans la figure, un côté plus long que la règle, la figure hors de la fenêtre des deux côtés. À la correction, les perpendiculaires, les règles posées en B et en A et les angles droits codés.'
		},
		{
			title: 'Construire un rectangle sans équerre (diagonales)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 9',
				'verifier: rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm',
				'---',
				'A = point(3, 4.5)',
				'C = point(9, 4.5)',
				'd = segment(A, C)'
			),
			explanation:
				'La diagonale [AC] (6 cm) est tracée ; B et D nomment les deux autres sommets (absents de la figure, ils servent aux messages). « AB = 4 cm ; AC = 6 cm » donne le côté [AB] et la diagonale [AC] (dans n’importe quel ordre, au millimètre près) ; [AC] doit mesurer dans la figure la longueur écrite. L’élève reçoit le segment, le compas et la règle graduée, sans équerre : règle posée le 0 en A, compas ouvert à 3 cm → O, milieu de [AC] ; cercle de centre O passant par A (le cercle de diamètre [AC]) ; compas ouvert à 4 cm en A → B ; règle posée de B vers O, [BD] arrêté à 6 cm → D ; puis les côtés. Toute construction juste passe (O par la médiatrice, D au compas…), pourvu que B et D soient construits (croisement de traits, ou graduation d’une règle posée sur un point construit et dirigée vers un point construit). Les deux côtés de (AC) sont justes ; les segments sur les diagonales et sur la médiatrice de [AC] (entre les croisements de deux cercles de même rayon centrés en A et en C) sont des traits de construction. Messages : « Trace les côtés du rectangle ABCD », « Ta figure n’est pas fermée », « Trace un seul rectangle ABCD », « Ton sommet B est placé à l’œil : construis-le avec ton compas ou ta règle », « Ton côté [AB] mesure 4,5 cm au lieu de 4 cm », « Ton angle ABC n’est pas droit : B doit être sur le cercle de diamètre [AC] », puis D placé à l’œil, « Tes diagonales n’ont pas la même longueur… », « Tes diagonales n’ont pas le même milieu… », trait de trop, trait qui dépasse. Papier uni seulement, seul dans la figure ; refusés à la publication : un autre côté que [AB], le côté aussi long que la diagonale, [AC] pas tracé ou d’une autre longueur, B ou D déjà dans la figure, la diagonale plus longue que la règle, la figure hors de la fenêtre des deux côtés. À la correction, le cercle de diamètre [AC], l’arc de centre A et la diagonale [BD].'
		},
		{
			title: 'Construire un losange par un côté et une diagonale (compas)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 10',
				'verifier: losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm',
				'---',
				'A = point(2, 5)',
				'C = point(10, 5)',
				'd = segment(A, C)'
			),
			explanation:
				'La diagonale [AC] (8 cm) est tracée ; B et D nomment les deux autres sommets (absents de la figure, ils servent aux messages). « AB = 5 cm ; AC = 8 cm » donne le côté et la diagonale, au millimètre près (aussi « CA = 8 cm ; AB = 5 cm »). L’élève reçoit le segment, le compas et la règle graduée : compas ouvert sur 5 cm à la règle, piqué en A puis en C, un arc de chaque côté de [AC] ; B et D aux croisements, puis les quatre côtés. Le juge regarde le résultat : B et D construits, quatre côtés de 5 cm, toute méthode juste passe ; la diagonale [BD] est admise. Messages : « Ton sommet B est placé à l’œil : construis-le avec ton compas » ; « Ton côté [BC] mesure 4,5 cm au lieu de 5 cm » ; un côté manquant : « Ta figure n’est pas fermée » ; plusieurs losanges : « Trace un seul losange ABCD ». Papier uni seulement, seul dans la figure ; refusés à la publication : un côté pas plus long que la moitié de la diagonale (les arcs ne se coupent pas), un losange presque plat, B ou D hors de la fenêtre (le « côté 10 cm, diagonale 8 cm » du programme de CM2 est trop haut pour un téléphone : réduire les mesures). À la correction, les arcs centrés en A et en C et les côtés codés.'
		},
		{
			title: 'Construire un losange par un côté et un angle (rapporteur et compas)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 13 ; 0 ; 9',
				'verifier: losange A ; B ; C ; D : DAB = 60',
				'---',
				'A = point(4, 3)',
				'B = point(9, 3)',
				's = segment(A, B)'
			),
			explanation:
				'Le côté [AB] (5 cm) est tracé : sa longueur est le côté du losange, au millimètre près. « DAB = 60 » demande l’angle en A (aussi « BAD = 60 »), en degrés entiers de 1 à 179 : 60 ou 120 selon le losange voulu. L’élève reçoit le segment, le rapporteur, le compas et la règle graduée : rapporteur posé en A sur [AB], repère à 60°, D à 5 cm de A sur le côté de l’angle (graduation de la règle posée en A, ou arc du compas piqué en A et passant par B), puis C au croisement des arcs de rayon AB centrés en B et en D, et les côtés [AD], [DC], [CB]. Le juge regarde le résultat : toute méthode juste passe ; le côté de l’angle peut dépasser D, les diagonales sont admises. Messages : « Ton sommet D est placé à l’œil : trace [AD] avec le rapporteur » ; « Ton point D est placé à l’œil : arrête [AD] sur une graduation de la règle » ; « Ton angle DAB mesure 120° au lieu de 60° : tu as lu la mauvaise graduation du rapporteur » ; « Ton côté [AD] mesure 4 cm au lieu de 5 cm » ; « Ton sommet C est placé à l’œil : construis-le avec ton compas » ; plusieurs losanges : « Trace un seul losange ABCD ». Papier uni seulement, seul dans la figure ; refusés à la publication : [AB] pas en millimètres entiers, un losange presque plat, le rapporteur qui sort de la figure des deux côtés, C ou D hors de la fenêtre. À la correction, les arcs centrés en B et en D, l’angle codé en A et les côtés codés.'
		},
		{
			title: 'Tracer un segment de longueur donnée (règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: segment AB = 6 cm',
				'---',
				'A = point(2, 4)'
			),
			explanation:
				'« segment AB = 6 cm » demande un segment de 6 cm partant du point A (aussi « 5 cm 3 mm », « 5,3 cm », « 72 mm » : au millimètre près) ; B nomme l’autre bout dans les messages et ne doit pas exister dans la figure. Une unité de la figure vaut 1 cm : la règle est graduée à l’échelle de la figure (ce n’est pas un vrai centimètre de l’écran, l’énoncé ne doit pas inviter à mesurer l’écran). L’élève reçoit la règle graduée et le segment : il touche A pour y mettre le 0 de la règle, puis un point dans la direction voulue (Retourner change le bord de la règle) ; au segment, il trace de A jusqu’à la règle, le bout s’arrête sur la graduation du millimètre la plus proche, ‹ › l’ajustent d’un millimètre. Toutes les directions sont justes. Le segment jugé est celui que l’élève voit : des segments superposés ou mis bout à bout depuis A n’en font qu’un, jugé par son bout le plus loin ; plusieurs segments depuis A, dans des directions différentes : « Trace un seul segment [AB] depuis le point A ». Un bout hors d’une graduation de la règle posée en A : « Ton segment est tracé à l’œil » ; 5,8 cm au lieu de 6 cm : « Ton segment mesure 5,8 cm au lieu de 6 cm » (dans l’unité de l’auteur : 58 mm, 5 cm 8 mm). La règle mesure le plus grand côté de la fenêtre, en centimètres entiers, 20 cm au plus. Refusés à la publication : quadrillage, fenêtre absente, A absent ou invisible, un autre point de la figure déjà à la longueur demandée de A, une longueur plus grande que la règle, ou qui ne tient pas dans la fenêtre depuis A. À la correction, la règle posée en A et le segment en pointillés.'
		},
		{
			title: 'Tracer un segment de longueur donnée sur une demi-droite (règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: segment AB = 6 cm sur [Ax)',
				'---',
				'A = point(2, 3)',
				'X = point(6, 6, visible=faux)',
				'x = demidroite(A, X)'
			),
			explanation:
				'« sur [Ax) » : le segment de 6 cm se trace le long de la demi-droite x de la figure, d’origine A (« x = demidroite(A, X) », X peut rester invisible). En posant la règle, le second toucher s’aimante à la demi-droite. Un segment dans une autre direction, ou derrière A : « Trace ton segment sur la demi-droite [Ax) » ; ensuite les messages du segment de longueur donnée (tracé à l’œil, mauvaise longueur). Refusés à la publication, en plus : demi-droite absente, qui ne part pas de A, invisible, sans direction, coupée par un trait de la figure à la longueur demandée, ou trop courte dans la fenêtre pour la longueur demandée. À la correction, la règle le long de [Ax) et le segment en pointillés.'
		},
		{
			title: 'Tracer un cercle de rayon donné en cm (règle graduée et compas)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: cercle c = cercle(O, rayon=3 cm)',
				'---',
				'O = point(5, 4)'
			),
			explanation:
				'« cercle(O, rayon=3 cm) » demande le cercle de centre O et de rayon 3 cm (aussi « 3,5 cm », « 3 cm 5 mm », « 35 mm » : au millimètre près) ; une unité de la figure vaut 1 cm, comme pour le segment de longueur donnée. L’élève reçoit la règle graduée et le compas : il pose la règle (le 0 en O, puis une direction), pique le compas en O et l’ouvre jusqu’à la règle : l’ouverture s’arrête sur la graduation du millimètre la plus proche, ‹ › l’ajustent d’un millimètre. Messages, dans l’ordre : pas de cercle (« Trace le cercle de centre O et de rayon 3 cm ») ; compas piqué ailleurs (« Pique ton compas en O ») ; plusieurs cercles de centre O de rayons différents (« Trace un seul cercle de centre O ») ; ouverture hors d’une graduation d’une règle posée en O (« Ton compas est ouvert à l’œil : ouvre-le sur une graduation de la règle ») ; 2,9 cm au lieu de 3 cm (« Ton cercle a un rayon de 2,9 cm au lieu de 3 cm », dans l’unité de l’auteur). Les cercles d’un autre centre sont des traits de construction. Plusieurs cercles de même centre (« cercle(O, rayon=2 cm) » et « cercle(O, rayon=4 cm) ») : une ligne verifier: par cercle. Refusés à la publication : quadrillage, fenêtre absente, O absent ou invisible, un rayon plus grand que la règle (le plus grand côté de la fenêtre, 20 cm au plus) ou un cercle qui sort de la fenêtre. À la correction, la règle posée en O et le cercle en pointillés.'
		},
		{
			title: 'Construire un angle de mesure donnée (rapporteur)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: angle AOy = 50',
				'---',
				'O = point(4, 3)',
				'A = point(9, 4)',
				'x = demidroite(O, A)'
			),
			explanation:
				'Le côté [OA) est tracé ; « angle AOy = 50 » demande le côté [Oy) tel que l’angle AOy mesure 50° (une mesure entière, de 1 à 179). L’élève reçoit le rapporteur et le segment : il pique le centre du rapporteur en O, touche le côté [OA) pour y poser la base, puis touche le bord du rapporteur à la graduation voulue (‹ › ajustent d’un degré, Retourner passe de l’autre côté) ; il trace au segment le côté de O jusqu’au repère. Les deux côtés de (OA) sont justes. Le rapporteur a pour rayon 0,35 du plus petit côté de la fenêtre : posé en O, il doit tenir entier dans la figure d’un côté de (OA) au moins, sinon la figure est refusée à la publication (éloigner O du bord). Un côté sans repère : « Ton côté est tracé à l’œil » ; 130° au lieu de 50° : « tu as lu la mauvaise graduation du rapporteur ». À la correction, le côté en pointillés et l’arc de l’angle codé de sa mesure.'
		},
		{
			title: 'Mesurer un angle (rapporteur)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: mesure AOB',
				'---',
				'O = point(4, 3)',
				'A = point(9, 3)',
				'B = rotation(A, angle=50, centre=O)',
				'x = demidroite(O, A)',
				'y = demidroite(O, B)'
			),
			explanation:
				'L’angle AOB est tracé (ses deux côtés) ; « mesure AOB » demande sa mesure, que l’élève tape sous la figure en degrés entiers. La bonne réponse est calculée sur la figure : placer B avec rotation(A, angle=…, centre=O) (une variable du modèle convient, angle={{a}}) ; un angle dont la mesure n’est pas un nombre entier de degrés est refusé à la publication. L’élève reçoit le rapporteur seul : il le pique en O, touche un côté pour y poser la base, et lit (Retourner passe le rapporteur de l’autre côté) ; ses repères ne sont pas notés. Les deux côtés doivent être tracés au moins jusqu’au bord du rapporteur, et le rapporteur posé en O tenir entier dans la figure sur l’un des côtés. Juste : la mesure exacte ; 130 au lieu de 50 : « tu as lu la mauvaise graduation du rapporteur ». À la correction, l’arc de l’angle codé de sa mesure.'
		},
		{
			title: 'Lire un angle sur un rapporteur déjà posé',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: mesure AOB, rapporteur posé',
				'---',
				'O = point(4, 3)',
				'A = point(9, 3)',
				'B = rotation(A, angle=50, centre=O)',
				'x = demidroite(O, A)',
				'y = demidroite(O, B)'
			),
			explanation:
				'Comme « mesure AOB », mais le rapporteur est déjà posé : centre en O, base sur le premier côté nommé ([OA) pour AOB), du côté de B. L’élève n’a aucun outil : il lit et tape la mesure sous la figure. L’ordre des lettres choisit la pose, donc l’échelle à lire : « mesure BOA, rapporteur posé » pose la base sur [OB). Si le rapporteur posé sort de la figure, la publication est refusée et le message propose l’autre pose. Ne pas écrire outils:. Juste : la mesure exacte ; 130 au lieu de 50 : « tu as lu la mauvaise graduation du rapporteur ». À la correction, l’arc codé, le rapporteur toujours posé.'
		},
		{
			title: 'Construire un triangle, puis mesurer un segment',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 9',
				'verifier: triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC',
				'---',
				'A = point(3, 4)',
				'B = point(9, 4)',
				's = segment(A, B)',
				'M = milieu(A, B)'
			),
			explanation:
				'Le côté [AB] (6 cm) est tracé avec son milieu M ; l’élève construit C comme pour « triangle ABC : AC = 4 cm ; BC = 5 cm » (mêmes outils, mêmes messages), puis pose la règle graduée de M vers C et tape la longueur de [MC] sous la figure, en cm (« 3,4 » ou « 3.4 » ; « mesure MC en mm » : en mm). Il n’a pas à tracer [MC] ; la règle posée pour mesurer n’est pas notée. La bonne réponse est calculée sur le triangle de l’élève (son C, d’un côté de (AB) ou de l’autre), arrondie au mm : ici MC ≈ 3,39 cm, donc 3,4 attendu, 3,3 à 3,5 justes. Le triangle est jugé d’abord : faux, son message, la mesure n’est pas jugée ; juste, « Tape la longueur du segment [MC], en cm. » si la case est vide, « Le segment [MC] mesure 3,4 cm, pas 3,2 cm. » si elle est fausse. Jusqu’à trois mesures (« · mesure AC · mesure BC · mesure ACB ») : chacune sa case, jugées dans l’ordre ; un angle (« mesure ACB », le sommet au milieu) se lit au rapporteur, ajouté à la palette, à 1° près. Refusés : une mesure avec d’autres vérifications qu’un triangle, plus d’une construction, plus de trois mesures, une mesure avant le triangle, un point ni visible dans la figure ni sommet du triangle, deux points confondus. À la correction, les mesures écrites sur la figure corrigée.'
		},
		{
			title: 'Mesurer un segment (règle graduée)',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 6',
				'verifier: mesure AB',
				'---',
				'A = point(2, 3)',
				'B = point(8, 3)',
				's = segment(A, B)'
			),
			explanation:
				'Le segment [AB] est tracé ; « mesure AB » demande sa longueur, que l’élève tape sous la figure en centimètres entiers (« mesure AB en mm » : en millimètres entiers). Une unité de la figure vaut 1 cm, comme pour le segment de longueur donnée ; la bonne réponse est calculée sur la figure : une longueur qui n’est pas un nombre entier de cm (de mm) est refusée à la publication. L’élève reçoit la règle graduée seule : il touche A pour y mettre le 0, puis un point dans la direction de B, et lit la graduation en B (Retourner change le bord) ; la règle n’est pas notée. Juste : la longueur exacte. Une règle posée le long de [AB] sans son 0 en A (ni en B) et la graduation de B tapée : « Le 0 de la règle doit être sur A : le segment [AB] mesure 6 cm, pas 7 cm » ; sinon « Le segment [AB] mesure 6 cm, pas 5 cm ». Papier uni seulement, seul dans la figure ; refusés à la publication : A ou B absent, invisible ou hors de la fenêtre, [AB] non tracé (segment, demi-droite ou droite qui le porte), plus long que la règle (le plus grand côté de la fenêtre, 20 cm au plus). À la correction, la règle posée en A le long de [AB] et la longueur écrite.'
		},
		{
			title: 'Coder un triangle isocèle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 7',
				'outils: codes',
				'verifier: codes AB = AC',
				'---',
				'A = point(5, 6)',
				'B = point(2, 1)',
				'C = point(8, 1)',
				'polygone(A, B, C)'
			),
			explanation:
				'L’élève touche un côté pour y mettre un trait ; le toucher encore : deux traits, trois, puis rien. Il touche un coin, à l’intérieur, pour le petit carré de l’angle droit. Juste : [AB] et [AC] codés du même nombre de traits. Un code juste que l’énoncé ne demande pas est accepté ; un code faux fait perdre : « [AB] et [BC] n’ont pas la même longueur : ne les code pas de la même façon », « L’angle en B n’est pas droit : retire son code ». Un code qui manque : « [AB] et [AC] ont la même longueur : code-les de la même façon », « L’angle en A est droit : code-le ». À la publication, chaque fait doit être vrai sur le dessin (longueurs à 1,5 % près, angles droits à 1,5° près), chaque côté nommé tracé, et le sommet d’un angle droit avoir deux côtés tracés.'
		},
		{
			title: 'Coder les angles égaux d’un triangle isocèle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 7',
				'outils: codes',
				'verifier: codes AB = AC ; angle B = angle C',
				'---',
				'A = point(5, 6)',
				'B = point(2, 1)',
				'C = point(8, 1)',
				'polygone(A, B, C)'
			),
			explanation:
				'Toucher un coin fait tourner son code : petit carré, un arc, deux arcs, trois arcs, puis rien. Même nombre d’arcs = même mesure, jugé comme les traits des côtés. Juste : un trait sur [AB] et [AC], un arc (ou deux) en B et en C. Un code faux : « Les angles en A et en B n’ont pas la même mesure : ne les code pas de la même façon ». Un code qui manque : « Les angles en B et en C ont la même mesure : code-les de la même façon ». Un coin porte un seul code : un angle de l’énoncé ne peut pas être à la fois dans angle droit et dans une égalité d’angles. Deux angles droits dont l’énoncé ne dit que l’égalité (angle A = angle B) se codent d’arcs. À la publication, chaque égalité doit être vraie sur le dessin (à 1,5° près) et chaque angle au sommet de deux côtés tracés.'
		},
		{
			title: 'Coder la construction d’un symétrique',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 7',
				'outils: codes',
				'verifier: codes symetrique A ; B par d',
				'---',
				'P = point(5, 0, visible=faux)',
				'Q = point(5, 7, visible=faux)',
				'd = droite(P, Q)',
				'A = point(2, 5)',
				"A' = point(8, 5)",
				'B = point(3, 2)',
				"B' = point(7, 2)",
				'segment(A, A\', trait="pointilles")',
				'segment(B, B\', trait="pointilles")'
			),
			explanation:
				'L’élève touche une moitié de [AA’] (de A au pied sur l’axe, ou du pied à A’) pour y mettre un trait, et un des quatre coins du pied pour le petit carré ; l’axe ne prend pas de trait. Juste : pour chaque point, les deux moitiés du même nombre de traits et le carré au pied ; deux points à la même distance de l’axe peuvent avoir le même code. Un code qui manque : « Les deux moitiés de [AA’] ont la même longueur : code-les de la même façon », « [AA’] coupe l’axe à angle droit : code cet angle droit ». Un code faux : « La moitié de [AA’] et la moitié de [BB’] n’ont pas la même longueur : ne les code pas de la même façon ». Un à trois points, d’une lettre ; à la publication, l’axe doit être une droite tracée, chaque segment(A, A’) tracé, A hors de l’axe et A’ son symétrique. Seule sur la ligne (pas d’autres faits), outils: codes seul. À la correction, 1, 2, 3 traits par point et le carré au pied.'
		},
		{
			title: 'Nommer et coder un rectangle',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'outils: noms, codes',
				'verifier: codes angle droit A ; angle droit B ; angle droit C ; angle droit D',
				'---',
				'A = point(1, 1)',
				'B = point(8, 1)',
				'C = point(8, 4)',
				'D = point(1, 4)',
				'polygone(A, B, C, D)'
			),
			explanation:
				'Avec l’outil noms, les noms des sommets sont cachés (à l’écran et au PDF) : l’élève touche une lettre, puis un sommet. Les faits doivent être vrais avec SES noms : tout nommage qui tourne autour de la figure est juste ici ; en croix, « Nomme les sommets dans l’ordre, en tournant autour de la figure ». Pour un triangle isocèle en A, le sommet principal doit s’appeler A (B et C dans l’ordre qu’on veut), sinon « Sur la figure, [AB] et [AC] n’ont pas la même longueur ». outils: noms seul : les codes sont déjà dessinés (marque_segment, angle(…, marque="carre")), l’élève ne pose que les noms. Les sommets s’appellent d’une lettre majuscule. À la correction, les bons noms et les bons codes, en vert.'
		},
		{
			title: 'Placer le 4e sommet d’un parallélogramme',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 8',
				'verifier: point D = sommet(parallelogramme(A, B, C), 4)',
				'---',
				'A = point(2, 2)',
				'B = point(7, 2)',
				'C = point(8, 6)',
				'segment(A, B)',
				'segment(B, C)'
			),
			explanation:
				'L’élève reçoit le point, la règle, l’équerre, le compas et le report. Trois chemins sont justes : reporter BC depuis A et AB depuis C, puis placer le point à l’intersection ; par les diagonales (milieu de [AC], compas centré au milieu passant par B) ; par les parallèles (équerre deux fois). Le point à l’autre intersection des reports : « Avec ce point, ABCD est croisé : prends l’autre intersection. »'
		},
		{
			title: 'Vérifier un alignement, puis répondre oui ou non',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'outils: droite',
				'verifier: droite_par A ; B',
				'---',
				'A = point(2, 3)',
				'B = point(8, 5)',
				'C = point(5, 4.25)'
			),
			explanation:
				'C est à un quart de carreau de la droite (AB) : invisible à l’œil, net une fois la droite tracée. Dans la question, une case [_] suit le bloc pour « oui » ou « non » (majuscules acceptées) ; Valider reste grisé tant que la droite manque. Une coordonnée décimale s’écrit avec un point (4.25) : une variable calculée par eval: donnerait une fraction, que la figure ne lit pas (la vérification du modèle refuse alors les tirages).'
		}
	],
	mistakes: [
		{
			title: 'Vérification oubliée',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'---',
				'A = point(1, 2)',
				'B = point(7, 2)'
			),
			message: 'Vérification manquante',
			explanation:
				'Sans « verifier: », rien ne dit ce qu’il faut tracer : ajouter « verifier: droite_par A ; B ».'
		},
		{
			title: 'Un seul point dans la vérification',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'verifier: droite_par A',
				'---',
				'A = point(1, 2)',
				'B = point(7, 2)'
			),
			message: 'droite_par attend deux points',
			explanation: 'Une droite passe par deux points : les nommer tous les deux, séparés par « ; ».'
		},
		{
			title: 'Symétrique sans « par »',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				'verifier: symetrique d',
				'---',
				'P = point(6, 0)',
				'Q = point(6, 8)',
				'd = droite(P, Q)'
			),
			message: 'symetrique attend un axe ou un centre',
			explanation: 'Écrire « symetrique par d » (l’axe) ou « symetrique par O » (le centre).'
		},
		{
			title: 'Translation sans quadrillage',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'verifier: translation de A vers B',
				'---',
				'E = point(4, 3)',
				'F = point(7, 3)',
				'segment(E, F)',
				'A = point(1, 6)',
				'B = point(4, 7)',
				'vecteur(A, B)'
			),
			message: 'translation : l’image se trace sur quadrillage',
			explanation:
				'L’image par une translation se trace de nœud en nœud : ajouter « grille: 1 ». Sur papier uni, seulement l’image d’un point, par deux reports : point M’ = translation(M, vecteur=(A, B)) (voir l’exemple).'
		},
		{
			title: 'Point sans expression',
			source: fence(
				'figure-a-completer',
				'fenetre: 0 ; 12 ; 0 ; 8',
				'grille: 1',
				"verifier: point A'",
				'---',
				'A = point(2, 5)'
			),
			message: 'point attend un nom et une expression',
			explanation: "Écrire où va le point : « point A' = symetrie(A, axe=d) »."
		}
	],
	tryIt: fence(
		'figure-a-completer',
		'fenetre: 0 ; 10 ; 0 ; 6',
		'verifier: droite_par A ; B',
		'---',
		'A = point(2, 4)',
		'B = point(8, 1)',
		'C = point(6, 5)'
	),
	seeAlso: { href: '/aide-ecriture/geometrie', label: 'Le langage des figures' }
};
