/**
 * Catalogue — bloc ```solide (solide en perspective cavalière)
 *
 * Réglages : `src/lib/ubumark/parser/solide-parser.ts`.
 *
 * @module block-catalog/solide
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const solideEntry: BlockCatalogEntry = {
	slug: 'solide',
	title: 'Solide en perspective',
	fences: ['solide'],
	nodeType: 'espace',
	summary:
		'Un cube, un pavé, un prisme, une pyramide, un cylindre, un cône ou une boule dessiné en perspective cavalière, arêtes cachées en tirets : pour reconnaître et nommer un solide, repérer ses faces, ses arêtes et ses sommets, lire ses dimensions.',
	intro:
		'Le bloc dessine le solide en perspective cavalière, comme les assemblages de cubes : la face de devant est en vraie grandeur, les fuyantes partent à 45° vers le haut à droite, réduites de moitié. Les arêtes cachées sont en tirets ; le cylindre, le cône et la boule ont des ellipses à plat, dont la moitié arrière est en tirets. Les dimensions de forme: sont des proportions : le dessin est toujours ramené à 4 cm sur son plus grand côté, à l’écran comme sur la fiche PDF ; avec cotes:, les dimensions sont écrites sur le dessin. Les sommets se nomment dans un ordre fixe, puis se marquent avec marquer:. Le nom du solide n’est jamais lu par le lecteur d’écran : il peut être la réponse. Avec tourner: oui, l’élève peut faire tourner le solide à l’écran pour voir comment ses points, ses arêtes et ses vecteurs sont disposés ; sans cette ligne, la figure est fixe. À l’écran, un bouton « Agrandir » sous la figure l’ouvre en grand (sauf dans un choix à cocher et sur une figure à geste).',
	settingGroups: [
		{
			settings: [
				{
					key: 'forme',
					values:
						'cube a | pave l p h | prisme triangle b h L | prisme triangle-rectangle a b L | prisme pentagone a L (ou hexagone, heptagone, octogone) | pyramide carree a h | pyramide rectangle l p h | pyramide triangle a h | pyramide pentagone a h (ou hexagone, heptagone, octogone) | cylindre r h | cone r h | boule r | assemblage hexagone a (ou triangle, carre, pentagone, heptagone, octogone) | repere 4 4 4',
					defaultValue: null,
					description:
						'Le solide et ses dimensions (nombres positifs, 4 ou 2,5). Pavé : longueur (devant), largeur (en fuyante), hauteur. Prisme : la base est la face de devant, un triangle isocèle de base b et de hauteur h, ou un triangle rectangle en bas à gauche de côtés a et b ; L est la longueur en fuyante. Prisme et pyramide à base de 5 à 8 côtés : la base est un polygone régulier de côté a ; le prisme est debout (base posée, L sa hauteur), sauf avec pose: couche. Pyramide : base horizontale, sommet au-dessus de son centre. Cylindre et cône debout. Assemblage : des solides empilés sur une base régulière de côté a (celui du bas), décrits par etages:. Au plus 1000, 3 chiffres après la virgule, et au plus 10 fois plus grandes les unes que les autres ; la hauteur d’un cône dépasse la moitié de son rayon. Repère de l’espace sans solide (Terminale) : repere suivi du nombre de graduations des abscisses, des ordonnées et des cotes (entiers de 1 à 10) ; trois axes gradués de 1 en 1 partent de O, les abscisses en fuyante vers le bas à gauche, les ordonnées vers la droite, les cotes vers le haut, et la première graduation de chacun s’appelle I, J ou K. Les points se donnent par leurs coordonnées dans points: (positives ou nulles, au plus le nombre de graduations de l’axe) ; O, I, J, K servent comme des points déclarés. Droites et plans s’arrêtent à la boîte du repère ; rien n’est en tirets. Ni sommets:, ni repere:, ni marquer:, ni cotes:, ni section:, ni cachees:, ni graduer: ; tracer: se fait sur O, I, J, K et les points déclarés.'
				},
				{
					key: 'dedans',
					values: 'cylindre h | cone h | cube',
					defaultValue: null,
					description:
						'Boule seulement (forme: boule R) : dessine dans la boule le solide dont le bord touche la sphère. On donne la hauteur du cylindre ou du cône, plus petite que le diamètre ; le rayon de la base et le côté du cube se calculent. La boule est en noir, son équateur en gris, le solide en bleu. sommets: nomme alors, pour un cylindre, O H A (le centre de la boule, le centre de la base du haut, un point de son bord) ; pour un cône, S O H A (le sommet, le centre de la boule, le centre de la base, un point de son bord) ; pour un cube, ses huit sommets, puis le centre de la boule si on veut. marquer: triangle OHA colorie ce triangle (cylindre, cône). Seulement avec sommets:, marquer: et cachees: ; pas de longueurs écrites, de section ni de figure à tourner. Le lecteur d’écran lit « solide dans une boule », jamais le nom du solide.'
				},
				{
					key: 'pose',
					values: 'debout | couche',
					defaultValue: 'couche pour un prisme à base triangulaire, debout sinon',
					description:
						'Prisme seulement. debout : une base posée au sol, l’axe vertical. couche : une base devant, le prisme posé sur une face rectangulaire, l’axe en fuyante (pour reconnaître un prisme qui n’est pas dans sa position habituelle).'
				},
				{
					key: 'etages',
					values:
						'prisme h | pyramide h | tronc h c (de 1 à 3, du bas vers le haut, séparés par des virgules)',
					defaultValue: null,
					description:
						'Assemblage seulement (obligatoire). Chaque étage part du côté où s’arrête le précédent : prisme garde le côté sur la hauteur h ; tronc (tronc de pyramide) le fait passer à c ; pyramide ferme le solide en pointe, seulement en premier (pointe en bas, sa base au côté a) ou en dernier (pointe en haut). Pour compter faces, arêtes et sommets : prisme 3, pyramide 2 (prisme surmonté d’une pyramide) ; pyramide 2, pyramide 2 (deux pyramides accolées par leur base) ; tronc 1 3, tronc 1 1 avec forme: assemblage carre 1 (deux troncs accolés par leur grande base). Refusés : une pyramide au milieu, un étage seul qui est déjà un solide (un prisme, une pyramide), deux étages qui n’en font qu’un (même pente), un solide creux (qui rentre puis ressort).'
				},
				{
					key: 'sommets',
					values: 'des noms séparés par des espaces : A B C D E F G H',
					defaultValue: null,
					description:
						'Un nom par sommet (une majuscule, puis éventuellement ’ ou un nombre), - pour un sommet sans nom. Cube, pavé : ABCD la face du bas (A devant à gauche, B devant à droite, C au fond à droite, D au fond à gauche), EFGH au-dessus (E sur A). Prisme couché : ABC la face de devant (A en bas à gauche), DEF derrière (D derrière A) ; prisme debout : la base du bas (A devant à gauche, puis B devant à droite, en tournant vers le fond ; prisme triangulaire isocèle debout : A au fond à gauche, B devant, C au fond à droite), puis celle du haut (la première sur A). Une base de 5 à 8 côtés suit le même ordre (ABCDEF puis GHIJKL pour un hexagone). Pyramide : le sommet, puis la base comme celle du pavé (S A B C D). Assemblage : étage par étage, du bas vers le haut, chaque base dans le même ordre que celle d’un prisme debout, une pointe en un seul nom (S A B C D T pour deux pyramides accolées à base carrée). Cône : S puis O, le centre de la base ; cylindre : O (bas) puis O’ (haut) ; boule : O ; solide dans une boule : voir dedans:. Un centre nommé est marqué d’un point.'
				},
				{
					key: 'marquer',
					values: 'face ABCD | face dessus | arete AE | sommet G (séparés par des virgules)',
					defaultValue: null,
					description:
						'face : teintée en gris (les arêtes cachées restent visibles) ; une face se désigne par ses sommets, ou sans noms par sa place : devant, derriere, dessus, dessous, gauche, droite (cube, pavé, prisme triangulaire couché ; prisme debout : dessous, dessus, devant (sauf le triangulaire isocèle) ; prisme couché à base de 5 à 8 côtés : devant, derriere, dessous ; dessous pour une pyramide ; assemblage : dessous si le bas n’est pas une pointe, dessus si le haut n’en est pas une). arete : tracée épaisse. sommet : marqué d’un point. Cylindre, cône, boule : seuls les sommets nommés se marquent.'
				},
				{
					key: 'cotes',
					values: 'cm | mm | m | oui | non',
					defaultValue: 'non',
					description:
						'Écrit les dimensions de forme: sur le dessin, avec l’unité (oui : sans unité). Pavé : longueur sous l’arête du bas, largeur le long de la fuyante, hauteur à droite. Pyramide, cône : la hauteur est tracée en tirets. Cylindre : un rayon sur le dessus ; cône, boule : un rayon en tirets. Pas sur un assemblage : on y compte faces et arêtes.'
				},
				{
					key: 'cachees',
					values: 'oui | non',
					defaultValue: 'oui',
					description:
						'non : les arêtes cachées en trait plein, comme si le solide était en fil de fer (pour « laquelle de ces perspectives est juste ? »).'
				},
				{
					key: 'section',
					values:
						'parallele ABCD 2 | parallele dessus 2 IJKL (cube, pavé) | perpendiculaire 2 | parallele 1 (cylindre) | 1 (boule)',
					defaultValue: null,
					description:
						'Coupe le solide par un plan ; la section est teintée, le plan n’est pas dessiné. Cube, pavé : plan parallèle à une face (par ses sommets ou sa place), à la distance donnée de cette face ; quatre noms à la fin nomment les sommets de la section (le premier sur l’arête qui part du premier sommet de la face). Cylindre : perpendiculaire à l’axe, à la hauteur donnée au-dessus de la base du bas ; ou parallèle à l’axe, plan de face à la distance donnée de l’axe (0 : par l’axe). Boule : plan horizontal à la distance donnée du centre (0 : un grand cercle). Sans distance, le plan passe au milieu. Avec cotes:, la distance est écrite ; les dimensions de la section jamais, ni sa nature au lecteur d’écran : ce sont les réponses.'
				},
				{
					key: 'points',
					values:
						'I milieu AE | O centre ABCD | O centre ABCDEFGH | M tel que AM = 1/3 AB | M (1 ; 0,5 ; 1) | K intersection (IG) (BDE) (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : des points de plus, marqués d’un point et nommés (une majuscule, puis éventuellement ’ ou un nombre). milieu : le milieu de deux points, sommets ou points déjà déclarés (J milieu IG). centre : le centre d’une face, ou pour un cube ou un pavé ses huit sommets, le centre du solide. M tel que AM = 1/3 AB : le point de [AB] au tiers en partant de A ; toute fraction entre 0 et 1, dénominateur au plus 10 (2/3, 3/4, 2/5), sur deux points distincts quelconques, sommets ou points déjà déclarés (J tel que IJ = 1/3 IG) ; le lecteur d’écran lit « M tel que AM = un tiers de AB ». M (1 ; 0,5 ; 1) : le point par ses coordonnées dans le repère de repere: (nombres séparés par des points-virgules, virgule ou point pour les décimales, au plus 3 chiffres après la virgule, négatifs permis) ; il doit rester dans le solide, ou tout près. K intersection (IG) (BDE) : le point où la droite (IG) perce le plan (BDE) ; K intersection (AG) (BH) : le point où deux droites se croisent. La droite et le plan n’ont pas besoin d’être dessinés ; refusé quand ils ne se coupent pas en un seul point (parallèles, droite dans le plan, droites qui ne se rencontrent pas), quand le point tombe loin du solide, et avec section:. Va avec tracer: : le point se touche. Les sommets doivent être nommés ; au plus 8 points.'
				},
				{
					key: 'vecteurs',
					values: 'AB | u = AE (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : des flèches entre deux points nommés (sommets ou points de points:). u = AE écrit la lettre u près de la flèche, sous une petite flèche (une minuscule, puis éventuellement un chiffre). Les flèches sont en trait plein, même à travers le solide. Au plus 8 vecteurs.'
				},
				{
					key: 'droites',
					values: '(AG) | d = (IG) (séparées par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : des droites qui passent par deux points nommés (sommets ou points de points:), dessinées en bleu. Chaque droite traverse le solide et le dépasse un peu des deux côtés. Elle est en tirets là où une face du solide passe devant elle, en trait plein ailleurs ; avec cachees: non, en trait plein partout. d = (IG) écrit (d) près d’un bout de la droite (une minuscule, puis éventuellement un chiffre ou ’). Les parenthèses sont facultatives. Les sommets doivent être nommés ; au plus 4 droites. Le lecteur d’écran lit « droite (IG) », jamais si deux droites se coupent ou sont parallèles : ce peut être la réponse. Pas encore avec section: ; va avec tracer:.'
				},
				{
					key: 'segments',
					values: '[AG] | [EG], [AG] (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : des segments entre deux points nommés (sommets ou points de points:), dessinés en bleu d’un point à l’autre, comme la diagonale [AG] d’un cube. Un segment est en tirets là où une face du solide passe devant lui, en trait plein ailleurs ; avec cachees: non, en trait plein partout. Une arête ne se donne pas en segment : marquer: arete AE la trace épaisse. Les crochets sont facultatifs. Les sommets doivent être nommés ; au plus 6 segments. Le lecteur d’écran lit « segment [AG] », jamais sa longueur : ce peut être la réponse. Pas encore avec section: ; va avec tracer:.'
				},
				{
					key: 'angles-droits',
					values: 'AEG | AEG, SOA (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : code un angle droit par un petit carré bleu, au sommet de l’angle, la lettre du milieu (AEG : l’angle droit en E, entre [EA] et [EG]). Le carré est dans le plan des trois points : en perspective, il devient un petit losange penché. Il est en tirets là où une face du solide passe devant lui. L’angle doit être droit dans le solide, sinon le bloc le refuse. Au plus 3 angles droits. Le lecteur d’écran lit « angle droit en E ». Pas encore avec section: ; va avec tracer:.'
				},
				{
					key: 'graduer',
					values: 'AB 3 | AB 3, [EH] 4 (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : partage un segment en parts égales par de petits traits en travers (AB 3 : deux traits, aux tiers de [AB]). Le segment est une arête, ou un segment de segments: ; de 2 à 10 parts, au plus 4 segments gradués. Les crochets sont facultatifs. Avec points: M tel que AM = 1/3 AB, le point tombe sur un trait. Le lecteur d’écran lit « [AB] partagé en 3 parts égales ».'
				},
				{
					key: 'plans',
					values: '(BDE) | P = (ACG) (séparés par des virgules)',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : des plans qui passent par trois points nommés non alignés (sommets ou points de points:). On voit la partie du plan qui est dans le solide, teintée : le triangle BDE pour (BDE) dans un cube ; un plan qui contient une face teinte cette face. Le bord est en tirets là où une face du solide passe devant lui, en trait plein ailleurs ; avec cachees: non, en trait plein partout. P = (BDE) écrit (P) dans le plan (une majuscule qui n’est pas le nom d’un point, puis éventuellement un chiffre ou ’). Les parenthèses sont facultatives. Le premier plan est vert, le second violet ; au plus 2 plans. Va avec droites: ; le point où une droite perce un plan n’est pas dessiné : ce peut être la réponse. Le lecteur d’écran lit « plan (BDE) », jamais une position relative. Pas encore avec section: ; va avec tracer:.'
				},
				{
					key: 'repere',
					values: 'A ; AB, AD, AE',
					defaultValue: null,
					description:
						'Cube, pavé, prisme, pyramide : le repère du solide. Une origine, un point-virgule, puis trois vecteurs qui partent de cette origine et ne sont pas dans un même plan (sommets, ou points de points: déclarés par milieu ou centre avant tout point à coordonnées). Les trois vecteurs sont dessinés en flèches depuis l’origine. Le repère permet de déclarer un point par ses coordonnées dans points: (M (1 ; 0,5 ; 1)), qui sert ensuite comme un autre point dans vecteurs:, droites: et plans:. Les parenthèses autour sont facultatives. Le lecteur d’écran lit « repère d’origine A ». Pas encore avec section: ; va avec tracer: (« trace le vecteur AM », M donné par ses coordonnées).'
				},
				{
					key: 'tracer',
					values: 'vecteur AB + AD + AE | vecteur AB + AD depuis A | vecteur 2 u - v',
					defaultValue: null,
					description:
						'Geste de l’élève, dans une question : il touche un point pour l’origine, puis un point pour l’extrémité, et une flèche se dessine. La combinaison : au plus 6 vecteurs entre points nommés, ou nommés dans vecteurs: (2 u - v), signes + et -, coefficients entiers ou fractions irréductibles de dénominateur 2, 3 ou 4 (2 AB, 1/2 AE, 1/3 SA). depuis A impose l’origine (posée d’office, l’élève ne touche que l’extrémité) ; sans lui, tout représentant du vecteur est juste. Les points à toucher : les sommets nommés, puis les points de points: (pas de milieux automatiques) ; l’extrémité doit tomber sur l’un d’eux. Droites, segments, angles droits, plans et repère sont dessinés et ne se touchent pas ; un point d’intersection se touche. Polyèdres seulement, sommets nommés, ou repère sans solide (forme: repere : O, I, J, K et les points déclarés se touchent). Faux : une phrase, et la flèche juste en vert. Réponse de la case : les noms des deux points (A/G).'
				},
				{
					key: 'tourner',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : l’élève peut faire tourner la figure à l’écran, en la faisant glisser du doigt ou de la souris, ou avec les flèches du clavier. Elle s’ouvre en perspective cavalière, comme sans cette ligne, puis passe en douceur à une vue sans déformation ; les arêtes cachées sont recalculées à chaque angle, les noms, les points, les vecteurs et les marques suivent. On peut la regarder par-dessus et par-dessous, pas la renverser. Un bouton « Vue de départ » (ou la touche Échap) la ramène à la cavalière ; chaque nouvelle question repart de la vue de départ. Tourner la figure ne compte pas dans la réponse. Sur la fiche PDF, la figure est toujours la vue de départ. Éteint par défaut : lire la perspective est souvent ce qu’on évalue. Cylindre, cône, boule : la figure part du dessin à plat ; basculer ouvre les ovales jusqu’au cercle (vue de dessus), le bord caché est recalculé, les deux traits du cône disparaissent quand le sommet passe dans l’ovale ; tourner à gauche ou à droite ne change rien, un solide rond a le même aspect tout autour de son axe. Solide coté (cotes:) : les longueurs écrites ne se voient qu’à la vue de départ, elles s’effacent dès que la figure tourne ; les traits en tirets qui les accompagnent (hauteur d’une pyramide, rayon) restent et tournent. Solide coupé (section:) : la section, toujours teintée avec son contour épais, tourne avec le solide ; le rectangle d’un cylindre coupé parallèlement à son axe tourne autour de l’axe. Avec tracer: (vecteur à tracer) : toucher un point sans glisser le pose, glisser tourne la figure, même si le doigt part d’un point ; la flèche de l’élève suit, tourner ne change pas sa réponse. Deux points au même endroit de l’écran : le toucher pose celui de devant. Après la correction, la figure de l’élève et celle de la correction tournent encore, chacune de son côté.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Un pavé nommé',
			source: fence('solide', 'forme: pave 4 2 3', 'sommets: A B C D E F G H'),
			explanation:
				'ABCD est la face du bas, EFGH celle du dessus. Les trois arêtes qui partent de D sont cachées.'
		},
		{
			title: 'Une face, une arête, un sommet marqués',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'marquer: face BCGF, arete AE, sommet H'
			),
			explanation: 'La face de droite est teintée, l’arête [AE] épaisse, le sommet H pointé.'
		},
		{
			title: 'Un pavé coté',
			source: fence('solide', 'forme: pave 5 2 3', 'cotes: cm'),
			explanation: 'Pour calculer un volume : les trois dimensions sont écrites sur le dessin.'
		},
		{
			title: 'Un prisme droit à base triangulaire',
			source: fence('solide', 'forme: prisme triangle-rectangle 3 4 6', 'cotes: cm'),
			explanation:
				'La base est la face de devant, un triangle rectangle ; la longueur est en fuyante.'
		},
		{
			title: 'Une pyramide à base carrée',
			source: fence('solide', 'forme: pyramide carree 4 3', 'sommets: S A B C D'),
			explanation: 'Le sommet S est au-dessus du centre de la base ABCD.'
		},
		{
			title: 'Un prisme à base triangulaire, debout',
			source: fence('solide', 'forme: prisme triangle 4 3 5', 'pose: debout', 'cotes: cm'),
			explanation:
				'Le triangle est posé au sol ; sa hauteur est tracée en tirets sur la base du haut.'
		},
		{
			title: 'Un prisme à base hexagonale, debout',
			source: fence('solide', 'forme: prisme hexagone 2 4', 'cotes: cm'),
			explanation: 'La base est un hexagone régulier posé au sol ; la longueur est la hauteur.'
		},
		{
			title: 'Un prisme à base pentagonale, couché',
			source: fence('solide', 'forme: prisme pentagone 2 5', 'pose: couche'),
			explanation:
				'Le pentagone est devant, le prisme posé sur une face rectangulaire : un prisme qui n’est pas dans sa position habituelle.'
		},
		{
			title: 'Une pyramide à base hexagonale',
			source: fence('solide', 'forme: pyramide hexagone 2 4', 'cotes: cm'),
			explanation: 'Le sommet est au-dessus du centre de l’hexagone régulier.'
		},
		{
			title: 'Un prisme surmonté d’une pyramide',
			source: fence('solide', 'forme: assemblage hexagone 2', 'etages: prisme 3, pyramide 2'),
			explanation:
				'Un assemblage : le prisme debout, puis la pyramide posée sur sa base du haut (6 + 6 + 1 = 13 faces).'
		},
		{
			title: 'Deux pyramides accolées par leur base',
			source: fence('solide', 'forme: assemblage carre 3', 'etages: pyramide 2, pyramide 2'),
			explanation: 'La première pointe vers le bas, la seconde vers le haut : 8 faces, 12 arêtes.'
		},
		{
			title: 'Deux troncs de pyramide accolés par leur grande base',
			source: fence('solide', 'forme: assemblage carre 2', 'etages: tronc 1,5 3, tronc 1,5 2'),
			explanation:
				'Le côté passe de 2 à 3, puis revient à 2 : deux bases, huit faces latérales (10 faces).'
		},
		{
			title: 'Un cylindre dans une boule',
			source: fence(
				'solide',
				'forme: boule 6',
				'dedans: cylindre 9',
				'sommets: O H A',
				'marquer: triangle OHA'
			),
			explanation:
				'Les bords des deux bases sont sur la sphère. Dans le triangle OHA, rectangle en H : OA est le rayon de la boule, HA celui du cylindre, OH la moitié de sa hauteur.'
		},
		{
			title: 'Un cône dans une boule',
			source: fence('solide', 'forme: boule 6', 'dedans: cone 8', 'sommets: S O H A'),
			explanation: 'Le sommet S et le bord de la base sont sur la sphère de centre O.'
		},
		{
			title: 'Un cube dans une boule',
			source: fence('solide', 'forme: boule 3', 'dedans: cube', 'sommets: A B C D E F G H'),
			explanation:
				'Ses huit sommets sont sur la sphère. Il est vu du même œil que la boule, pas en perspective cavalière.'
		},
		{
			title: 'Un cylindre',
			source: fence('solide', 'forme: cylindre 2 5', 'cotes: cm'),
			explanation: 'Le rayon est tracé sur le disque du dessus ; la hauteur est à droite.'
		},
		{
			title: 'Un cône',
			source: fence('solide', 'forme: cone 2 4', 'sommets: S O', 'cotes: cm'),
			explanation: 'La hauteur [SO] et le rayon sont à l’intérieur : ils sont en tirets.'
		},
		{
			title: 'Une boule',
			source: fence('solide', 'forme: boule 3', 'sommets: O'),
			explanation: 'Un cercle et son équateur, dont la moitié arrière est en tirets ; le centre O.'
		},
		{
			title: 'Un pavé coupé parallèlement à une face',
			source: fence(
				'solide',
				'forme: pave 6 4 3',
				'sommets: A B C D E F G H',
				'section: parallele ABCD 2 IJKL',
				'cotes: cm'
			),
			explanation:
				'Le plan est parallèle à la face du bas, à 2 cm ; la section IJKL est teintée, I sur [AE], J sur [BF].'
		},
		{
			title: 'Un cylindre coupé perpendiculairement à son axe',
			source: fence('solide', 'forme: cylindre 2 5', 'section: perpendiculaire 3'),
			explanation: 'La section est un disque, dessiné en ellipse à plat à la hauteur 3.'
		},
		{
			title: 'Un cylindre coupé parallèlement à son axe',
			source: fence('solide', 'forme: cylindre 2 5', 'section: parallele 1', 'cotes: cm'),
			explanation:
				'Plan de face à 1 cm de l’axe : la section est un rectangle, vu en vraie grandeur.'
		},
		{
			title: 'Une boule coupée par un plan',
			source: fence('solide', 'forme: boule 3', 'sommets: O', 'section: 2', 'cotes: cm'),
			explanation: 'Le plan est à 2 cm du centre ; section: 0 donne un grand cercle.'
		},
		{
			title: 'Des vecteurs sur un cube',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: I milieu EF',
				'vecteurs: u = AB, v = AD, w = AI'
			),
			explanation:
				'Trois vecteurs donnés, nommés u, v et w ; I est le milieu de [EF]. Pour représenter u + v ou AB + ½ AE.'
		},
		{
			title: 'Un point au tiers d’une arête',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: M tel que AM = 1/3 AB',
				'graduer: AB 3'
			),
			explanation:
				'M est sur [AB], au tiers en partant de A ; l’arête est partagée en trois par deux petits traits.'
		},
		{
			title: 'Le centre d’une face d’un tétraèdre',
			source: fence(
				'solide',
				'forme: pyramide triangle 4 3',
				'sommets: S A B C',
				'points: G centre ABC',
				'vecteurs: SG'
			),
			explanation: 'G est le centre de gravité de la base ABC ; la flèche va du sommet S à G.'
		},
		{
			title: 'Un vecteur à tracer, origine imposée',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: I milieu CG',
				'tracer: vecteur AB + AD + 1/2 AE depuis A'
			),
			explanation:
				'L’élève touche l’extrémité, ici I, le milieu de [CG] : l’origine A est posée d’office. Les huit sommets et I se touchent.'
		},
		{
			title: 'Un vecteur à tracer, origine libre',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'tracer: vecteur AB + AD'
			),
			explanation:
				'L’élève touche l’origine puis l’extrémité : A puis C est juste, comme E puis G : toute flèche égale à AB + AD est juste.'
		},
		{
			title: 'Une combinaison de vecteurs donnés',
			source: fence(
				'solide',
				'forme: pyramide triangle 4 3',
				'sommets: S A B C',
				'points: G centre ABC',
				'vecteurs: u = SA, v = SB, w = SC',
				'tracer: vecteur 1/3 u + 1/3 v + 1/3 w depuis S'
			),
			explanation:
				'Les vecteurs u, v, w sont dessinés et nommés ; l’élève touche l’extrémité, ici G, le centre de gravité de ABC. Une phrase de correction écrit la combinaison avec u, v, w.'
		},
		{
			title: 'Un pavé que l’élève peut tourner',
			source: fence(
				'solide',
				'forme: pave 4 2 3',
				'sommets: A B C D E F G H',
				'points: I milieu CG',
				'vecteurs: AG, u = AI',
				'tourner: oui'
			),
			explanation:
				'Faire glisser la figure la fait tourner : on voit que les flèches AG et AI ne sont pas dans une même face. « Vue de départ » revient à la perspective cavalière.'
		},
		{
			title: 'Un cône que l’élève peut tourner',
			source: fence('solide', 'forme: cone 2 4', 'sommets: S O', 'tourner: oui'),
			explanation:
				'Faire glisser la figure vers le bas montre le cône de dessus : l’ovale de la base s’ouvre, puis les deux traits disparaissent quand le sommet passe au-dessus du disque. Vers le haut, on le voit par-dessous.'
		},
		{
			title: 'Un pavé coupé et coté que l’élève peut tourner',
			source: fence(
				'solide',
				'forme: pave 4 2 3',
				'sommets: A B C D E F G H',
				'section: parallele dessus 1 IJKL',
				'cotes: cm',
				'tourner: oui'
			),
			explanation:
				'Au départ, les longueurs sont écrites. Dès que la figure tourne, elles s’effacent ; la section IJKL suit le pavé. « Vue de départ » les fait revenir.'
		},
		{
			title: 'Un cylindre coupé parallèlement à son axe, à tourner',
			source: fence('solide', 'forme: cylindre 2 4', 'section: parallele 1', 'tourner: oui'),
			explanation:
				'Faire glisser la figure de côté fait tourner le rectangle autour de l’axe : de face on le voit en vraie grandeur, de profil il se réduit à un trait.'
		},
		{
			title: 'Un vecteur à tracer sur un pavé que l’élève peut tourner',
			source: fence(
				'solide',
				'forme: pave 4 2 3',
				'sommets: A B C D E F G H',
				'tracer: vecteur AB + AD + AE depuis A',
				'tourner: oui'
			),
			explanation:
				'Toucher un point pose l’extrémité ; faire glisser le doigt tourne le pavé, même en partant d’un point. La flèche tracée suit la rotation : on voit que AG traverse le pavé.'
		},
		{
			title: 'Deux droites dans un cube que l’élève peut tourner',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: I milieu AE',
				'droites: d = (IG), (BH)',
				'tourner: oui'
			),
			explanation:
				'Pour « les droites (IG) et (BH) sont-elles sécantes ? » : chaque droite est en tirets dans le cube, en trait plein dehors. En tournant la figure, l’élève voit si elles se croisent vraiment.'
		},
		{
			title: 'Une droite et un plan dans un cube que l’élève peut tourner',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: I milieu AE',
				'droites: (IG)',
				'plans: P = (BDE)',
				'tourner: oui'
			),
			explanation:
				'Pour « la droite (IG) et le plan (BDE) sont-ils sécants ? » : le plan est montré par sa partie dans le cube, le triangle BDE. Le point où la droite le perce n’est pas dessiné ; en tournant la figure, l’élève voit la droite traverser le plan.'
		},
		{
			title: 'Un repère du cube et un point par ses coordonnées',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'repere: A ; AB, AD, AE',
				'points: M (1 ; 0,5 ; 1)',
				'droites: (AM)',
				'tourner: oui'
			),
			explanation:
				'Dans le repère (A ; AB, AD, AE), M a pour coordonnées (1 ; 0,5 ; 1) : c’est le milieu de [FG]. Les trois flèches partent de A ; le point sert à la droite (AM) comme un sommet.'
		},
		{
			title: 'Un repère de l’espace sans solide',
			source: fence(
				'solide',
				'forme: repere 4 4 4',
				'points: A (2 ; 0 ; 0), B (0 ; 3 ; 0), C (0 ; 0 ; 2), M (1 ; 1 ; 1)',
				'plans: (ABC)',
				'droites: (OM)',
				'tourner: oui'
			),
			explanation:
				'Le repère (O ; I, J, K), gradué jusqu’à 4 sur chaque axe : les points se placent par leurs coordonnées. Le plan (ABC) est teinté dans la boîte du repère, la droite (OM) s’y arrête ; l’élève fait tourner la figure pour voir où (OM) perce le plan.'
		},
		{
			title: 'Le point où une droite perce un plan',
			source: fence(
				'solide',
				'forme: cube 3',
				'sommets: A B C D E F G H',
				'points: I milieu AE, K intersection (IG) (BDE)',
				'droites: (IG)',
				'plans: P = (BDE)',
				'tourner: oui'
			),
			explanation:
				'Pour un corrigé, ou une question qui part de K : le point d’intersection de la droite (IG) et du plan (BDE) est marqué et nommé. Sans intersection dans points:, il n’est jamais dessiné.'
		},
		{
			title: 'Un vecteur à tracer vers le point où une droite perce un plan',
			source: fence(
				'solide',
				'forme: cube 4',
				'sommets: A B C D E F G H',
				'points: I milieu AE, K intersection (IG) (BDE)',
				'droites: (IG)',
				'plans: (BDE)',
				'tracer: vecteur AK depuis A',
				'tourner: oui'
			),
			explanation:
				'« Trace le vecteur AK » : la droite et le plan sont dessinés, ils ne se touchent pas ; l’élève touche K, l’origine A est posée d’office. À la correction, la flèche juste est dessinée avec la droite et le plan.'
		},
		{
			title: 'Une diagonale du cube et son triangle rectangle',
			source: fence(
				'solide',
				'forme: cube 5',
				'sommets: A B C D E F G H',
				'segments: [HF], [DF]',
				'angles-droits: DHF',
				'cotes: cm'
			),
			explanation:
				'Pour calculer DF avec Pythagore : [HF] est la diagonale de la face du dessus, [DF] traverse le cube, en tirets. Le triangle DHF est rectangle en H. La diagonale [AG] se dessinerait sur l’arête [FG] : dans un cube en perspective cavalière, elle passe par F.'
		},
		{
			title: 'La demi-diagonale d’une pyramide',
			source: fence(
				'solide',
				'forme: pyramide carree 4 3',
				'sommets: S A B C D',
				'points: O centre ABCD',
				'segments: [SO], [OA]',
				'angles-droits: SOA'
			),
			explanation:
				'O, le centre de la base, est le pied de la hauteur [SO] ; le triangle SOA est rectangle en O : de quoi calculer l’arête [SA].'
		},
		{
			title: 'Sans arêtes cachées',
			source: fence('solide', 'forme: pave 4 2 3', 'cachees: non'),
			explanation: 'Toutes les arêtes en trait plein : une perspective à corriger.'
		}
	],
	mistakes: [
		{
			title: 'Une forme inconnue',
			source: fence('solide', 'forme: sphere 3'),
			message: 'formes possibles',
			explanation: 'Une sphère pleine se dit boule.'
		},
		{
			title: 'Une dimension manquante',
			source: fence('solide', 'forme: pave 4 2'),
			message: '3 dimensions',
			explanation: 'Un pavé a une longueur, une largeur et une hauteur.'
		},
		{
			title: 'Trop peu de noms',
			source: fence('solide', 'forme: pave 4 2 3', 'sommets: A B C D'),
			message: '8 noms attendus',
			explanation: 'Un nom par sommet, - pour un sommet sans nom.'
		},
		{
			title: 'Une face qui n’en est pas une',
			source: fence('solide', 'forme: pave 4 2 3', 'sommets: A B C D E F G H', 'marquer: face ABD'),
			message: 'n’est pas une face',
			explanation: 'Les quatre sommets d’une face, dans n’importe quel ordre.'
		},
		{
			title: 'Marquer sans nommer',
			source: fence('solide', 'forme: cube 2', 'marquer: arete AE'),
			message: 'nomme les sommets',
			explanation: 'Sans sommets:, une face se désigne par sa place : marquer: face dessus.'
		},
		{
			title: 'Un vecteur vers un point inconnu',
			source: fence('solide', 'forme: cube 2', 'sommets: A B C D E F G H', 'vecteurs: AI'),
			message: 'aucun point ne s’appelle I',
			explanation: 'Déclarer d’abord le point : points: I milieu EF.'
		},
		{
			title: 'Un vecteur à tracer qui n’arrive nulle part',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'tracer: vecteur AB + 1/2 AE depuis A'
			),
			message: 'l’extrémité ne tombe sur aucun point',
			explanation: 'Déclarer le milieu : points: I milieu BF, puis il devient un point à toucher.'
		},
		{
			title: 'Une fraction à simplifier',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'points: I milieu AE',
				'tracer: vecteur 2/4 AE depuis A'
			),
			message: 'écrire 1/2',
			explanation: 'La phrase de correction reprend l’écriture : 1/2 AE.'
		},
		{
			title: 'La même droite écrite deux fois',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'points: O centre ABCDEFGH',
				'droites: (AG), (AO)'
			),
			message: 'même droite',
			explanation: 'O, le centre du cube, est sur (AG) : (AO) et (AG) sont une seule droite.'
		},
		{
			title: 'Un point hors du repère',
			source: fence('solide', 'forme: repere 4 4 4', 'points: A (5 ; 0 ; 0)'),
			message: 'hors du repère',
			explanation:
				'Chaque coordonnée va de 0 au nombre de graduations de son axe : forme: repere 5 4 4 pour placer A.'
		},
		{
			title: 'Une arête donnée en segment',
			source: fence('solide', 'forme: cube 2', 'sommets: A B C D E F G H', 'segments: [AE]'),
			message: 'est une arête',
			explanation: 'Pour faire ressortir une arête : marquer: arete AE.'
		},
		{
			title: 'Un angle qui n’est pas droit',
			source: fence('solide', 'forme: cube 2', 'sommets: A B C D E F G H', 'angles-droits: AGE'),
			message: 'n’est pas droit',
			explanation:
				'Dans le triangle AEG, l’angle droit est en E : la lettre du milieu est le sommet de l’angle (AEG).'
		},
		{
			title: 'Un cylindre trop haut pour la boule',
			source: fence('solide', 'forme: boule 6', 'dedans: cylindre 12'),
			message: 'plus petite que le diamètre',
			explanation: 'La boule a pour diamètre 12 : la hauteur du cylindre reste en dessous.'
		},
		{
			title: 'Trois points alignés pour un plan',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'points: I milieu AE',
				'plans: (AIE)'
			),
			message: 'alignés',
			explanation:
				'I est le milieu de [AE] : A, I et E sont sur une même droite, ils ne donnent pas un plan.'
		},
		{
			title: 'Un repère dont les trois vecteurs sont dans un même plan',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'repere: A ; AB, AD, AC'
			),
			message: 'même plan',
			explanation:
				'AB, AD et AC sont tous les trois dans la face ABCD : il faut un vecteur qui en sort, comme AE.'
		},
		{
			title: 'Une droite parallèle au plan',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'points: K intersection (EG) (ABC)'
			),
			message: 'ne se coupent pas en un seul point',
			explanation: 'La droite (EG) est parallèle au plan (ABC) : il n’y a pas de point à marquer.'
		},
		{
			title: 'Des coordonnées sans repère',
			source: fence(
				'solide',
				'forme: cube 2',
				'sommets: A B C D E F G H',
				'points: M (1 ; 0,5 ; 1)'
			),
			message: 'demandent un repère',
			explanation: 'Les coordonnées se lisent dans un repère : ajoute repere: A ; AB, AD, AE.'
		},
		{
			title: 'Un assemblage creux',
			source: fence('solide', 'forme: assemblage carre 2', 'etages: tronc 2 1, tronc 2 3'),
			message: 'creux',
			explanation:
				'Le solide rentre (2 → 1) puis ressort (1 → 3) : ses arêtes cachées seraient fausses. Un assemblage reste bombé : en montant, il peut s’élargir puis se resserrer, jamais l’inverse.'
		},
		{
			title: 'Un plan qui ne coupe pas le solide',
			source: fence('solide', 'forme: pave 6 4 3', 'section: parallele dessous 3'),
			message: 'le plan ne coupe pas',
			explanation:
				'La distance à la face est plus petite que la hauteur du pavé (ici, entre 0 et 3).'
		}
	],
	tryIt: fence('solide', 'forme: pave 4 2 3', 'sommets: A B C D E F G H')
};
