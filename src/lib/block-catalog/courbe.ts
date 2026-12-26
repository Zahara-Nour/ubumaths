/**
 * Catalogue — bloc ```courbe (courbe de fonction)
 *
 * Réglages : `src/lib/ubumark/parser/courbe-parser.ts`.
 *
 * @module block-catalog/courbe
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const courbeEntry: BlockCatalogEntry = {
	slug: 'courbe',
	title: 'Courbe de fonction',
	fences: ['courbe'],
	nodeType: 'courbe',
	summary: 'Courbes de fonctions, suites, points, asymptotes, tangentes et aires dans un repère.',
	intro:
		'Le bloc trace une ou plusieurs courbes dans un repère. Il faut donner la fenêtre (x et y) puis au moins une fonction. Les expressions s’écrivent comme dans les autres blocs : 2*x+1, x^2-3, 1/(x-2), sqrt(x), \\pi. Le séparateur entre deux valeurs est le point-virgule, le séparateur décimal est le point. En cas d’erreur, le bloc reste affiché avec des messages « Ligne N : … » et sans figure.',
	settingGroups: [
		{
			title: 'Le repère',
			settings: [
				{
					key: 'x',
					values: 'min ; max (-4 ; 6)',
					defaultValue: null,
					description: 'Fenêtre horizontale. min doit être plus petit que max.'
				},
				{
					key: 'y',
					values: 'min ; max (-8 ; 12)',
					defaultValue: null,
					description: 'Fenêtre verticale.'
				},
				{
					key: 'grille',
					values: 'un pas, ou deux pas x ; y (1 ou 1 ; 2)',
					defaultValue: 'aucune grille',
					description: 'Pas du quadrillage. Un seul pas vaut pour les deux axes.'
				},
				{
					key: 'taille',
					values: 'petite | moyenne | grande',
					defaultValue: 'moyenne',
					description: 'Taille de la figure.'
				},
				{
					key: 'repere',
					values: 'orthonormé',
					defaultValue: 'figure en 4:3',
					description:
						'Même longueur d’unité sur les deux axes : la fenêtre x et y reste celle écrite, c’est la forme de la figure qui change (carrée pour x: 0 ; 4 et y: 0 ; 4). Utile pour une symétrie par rapport à la droite y = x, un angle droit, un cercle. Refusé si une étendue fait plus de 4 fois l’autre.'
				},
				{
					key: 'description',
					values: 'une phrase',
					defaultValue: 'aucune',
					description: 'Texte alternatif de la figure, lu par les lecteurs d’écran.'
				}
			]
		},
		{
			title: 'Les fonctions',
			settings: [
				{
					key: 'f(x) = …',
					values: 'une expression en x ; 10 fonctions au plus',
					defaultValue: null,
					description: 'Une ligne par fonction. Le nom est libre (f, g, h, k1…), la variable est x.'
				},
				{
					key: 'sur [a ; b]',
					values: '[a ; b], ]a ; b], [a ; b[ ou ]a ; b[',
					defaultValue: 'tout le repère',
					description: 'En fin d’expression : domaine de tracé. Un crochet ouvert exclut la borne.'
				},
				{
					key: 'couleur',
					values: 'bleu, rouge, vert, orange, violet, jaune, cyan, marron, rose, gris, noir, blanc',
					defaultValue: 'bleu',
					description: 'Mot en fin de ligne. Les noms anglais (red, blue…) passent aussi.'
				},
				{
					key: 'pointillé',
					values: 'le mot pointillé',
					defaultValue: 'trait plein',
					description: 'Mot en fin de ligne : courbe en pointillés.'
				},
				{
					key: 'nom=',
					values: 'C_f, C_{g}, \\mathcal{C}_f ou une lettre',
					defaultValue: 'aucun nom',
					description: 'Mot en fin de ligne : nom écrit près de la courbe.'
				}
			]
		},
		{
			title: 'Les suites',
			settings: [
				{
					key: 'u(n) = … pour n de a à b',
					values: 'suite explicite en n ; nuage de points',
					defaultValue: null,
					description:
						'Une lettre pour nom. Le nom ne peut être ni x, ni y, ni n. 10 suites au plus, 200 termes chacune.'
				},
				{
					key: 'v(0) = … ; v(n+1) = … pour n de a à b',
					values: 'suite récurrente d’ordre 1',
					defaultValue: null,
					description:
						'Premier terme, un point-virgule, puis la relation avec v(n). Le calcul s’arrête si un terme dépasse 10^12 en valeur absolue.'
				},
				{
					key: 'escalier',
					values: 'le mot escalier',
					defaultValue: 'nuage de points',
					description:
						'Mot en fin de ligne d’une suite récurrente : construction en escalier, repère (uₙ ; uₙ₊₁). La relation ne doit pas contenir n.'
				},
				{
					key: 'termes',
					values: 'le mot termes',
					defaultValue: 'sans les rappels',
					description: 'Avec escalier : rappels et étiquettes u_0, u_1… sur l’axe des abscisses.'
				}
			]
		},
		{
			title: 'Points et repères',
			settings: [
				{
					key: 'points',
					values: 'Nom(x ; y), séparés par des virgules ; 50 au plus',
					defaultValue: 'aucun',
					description:
						'Points nommés. Une ordonnée peut appeler une fonction : M(2 ; f(2)) place M sur la courbe de f.'
				},
				{
					key: 'asymptotes',
					values: 'x=2 ; y=1 (plusieurs, séparées par ;)',
					defaultValue: 'aucune',
					description: 'Droites verticales (x=…) ou horizontales (y=…). 20 au plus.'
				},
				{
					key: 'tangente',
					values: 'f ; abscisse (f ; 1)',
					defaultValue: 'aucune',
					description:
						'Tangente (en pointillés) à la courbe de f au point d’abscisse donnée. La ligne peut se répéter, 10 au plus.'
				},
				{
					key: 'aire',
					values: 'f ; a ; b (f ; 0 ; 2) ou f ; g ; a ; b, puis hachures',
					defaultValue: 'aucune',
					description:
						'Colore l’aire sous la courbe de f entre a et b, ou entre les courbes de f et de g. Le mot hachures, en fin de ligne, remplace la couleur par des hachures. La ligne peut se répéter, 10 au plus.'
				},
				{
					key: 'axes',
					values: 'x = titre ; y = titre ; droite = titre (un axe ou plusieurs)',
					defaultValue: 'aucun titre',
					description:
						'Titre de chaque axe, pour représenter des données : axes: x = Durée (min) ; y = Température (°C). 60 caractères au plus par titre. droite = … seulement avec droite:.'
				}
			]
		},
		{
			title: 'Des données',
			settings: [
				{
					key: 'données',
					values: '(x ; y) ; (x ; y) ; … (2 à 25 points), puis une couleur',
					defaultValue: 'aucune',
					description:
						'Courbe de données : les points, reliés de gauche à droite, un disque par point. Une couleur en fin de ligne (bleu par défaut). Quand la courbe passe sous 0, les nombres des abscisses s’écrivent sous le repère. Se lit seulement : jamais avec placer:, tracer: ni construire.'
				},
				{
					key: 'droite',
					values: 'min ; max (0 ; 1000)',
					defaultValue: 'pas d’axe de droite',
					description:
						'Second axe vertical, au bord droit du repère, pour une seconde série lue sur sa propre échelle. Ses nombres tombent en face des lignes de la grille de gauche : la fenêtre doit se partager comme elle (y: 0 ; 50 de 10 en 10 et droite: 0 ; 1000 donnent 0, 200, 400…), sinon refusé. Toujours avec données: et données droite:.'
				},
				{
					key: 'données droite',
					values: 'comme données:, puis une couleur',
					defaultValue: 'aucune',
					description:
						'Seconde série, lue sur l’axe de droite (rouge par défaut). Chaque axe vertical prend la couleur de sa série : les deux séries ont des couleurs différentes.'
				}
			]
		},
		{
			title: 'Dans une question : construire l’escalier',
			settings: [
				{
					key: 'construire N',
					values:
						'construire 1 à construire 6, à la place d’escalier sur la ligne d’une suite récurrente',
					defaultValue: 'aucun',
					description:
						'Le repère montre la courbe de la relation, la droite y = x et u₀ sur l’axe des abscisses. L’élève touche l’axe pour u₁, u₂… (étiquettes sous le repère) ; sa marche se dessine après chaque terme. Chaque terme compte pour une case, juste s’il est à moins de 3 % de la largeur de la fenêtre de f(son terme précédent) : une erreur ne coûte qu’une case. Les rangs partent du premier terme et couvrent N termes (pour n de 0 à N). Refusé : un coin (uₖ₋₁ ; uₖ) hors de la fenêtre, deux termes consécutifs à moins de 6 % de la largeur, escalier sur la même ligne, deux suites à construire, placer:, tracer: ou données: dans le même repère. Sur le PDF, le repère sans l’escalier : l’enfant le trace à la main.'
				}
			]
		},
		{
			title: 'Dans une question : placer des points',
			settings: [
				{
					key: 'placer',
					values: 'A=(2 ; 3) ; B=(-1 ; 2) (6 points au plus), ou un point seul sans nom : (2 ; 3)',
					defaultValue: 'aucun',
					description:
						'L’élève touche le repère pour y poser chaque point (il se pose sur le nœud de grille le plus proche) : chaque point compte pour une case, juste s’il est sur ses coordonnées. Chaque point doit être sur un nœud de la grille (régler grille:) et dans la fenêtre. Jamais écrit à l’écran. Sur le PDF, le repère sans les points : l’enfant fait ses croix.'
				}
			]
		},
		{
			title: 'Dans une question : tracer une droite',
			settings: [
				{
					key: 'tracer',
					values:
						'y = 2x - 1, x = 3, ou 2x + 3y - 6 = 0 (fraction en ligne : y = 1/2x + 1 ; variables permises)',
					defaultValue: 'aucune',
					description:
						'L’élève pose deux points sur les nœuds de la grille ; la droite qui passe par eux se dessine. Une case, juste si les deux points sont distincts et sur la droite, quels qu’ils soient. La droite doit passer par au moins deux nœuds de la grille dans la fenêtre. Jamais avec placer: dans le même repère. Jamais écrite à l’écran avant la correction.'
				},
				{
					key: 'tracer: vecteur',
					values:
						'vecteur (3 ; -2), vecteur u = (3 ; -2), vecteur (3 ; -2) depuis A, vecteur (3 ; -2) vers B (A, B donnés dans points:) ; des nombres seulement (variables permises)',
					defaultValue: 'aucune',
					description:
						'L’élève pose l’origine puis l’extrémité sur les nœuds de la grille (étiquettes Origine / Extrémité) ; une flèche les relie. Une case, juste si l’extrémité moins l’origine donne le vecteur, où qu’il soit. Avec depuis A, l’origine est A, déjà dessiné : l’élève ne pose que l’extrémité. Avec vers B, l’extrémité est B, déjà dessiné : l’élève ne pose que l’origine (« trace le représentant qui arrive en B ») ; jamais depuis et vers ensemble, vers seulement avec des coordonnées (pas une combinaison). Coordonnées multiples du pas de la grille ; le vecteur doit tenir dans la fenêtre. Le nom (une minuscule) n’apparaît que dans la phrase de correction. Jamais avec placer: dans le même repère, ni avec une fonction dessinée qui passe par les points de la courbe (elle dessinerait la réponse).'
				},
				{
					key: 'tracer: vecteur (combinaison)',
					values:
						'vecteur u + v, vecteur 2u - AC depuis A : vecteurs de vecteurs: ou couples de points de points:, coefficients entiers de -3 à 3 (pas 0), au plus 4 termes',
					defaultValue: 'aucune',
					description:
						'Le même geste ; le vecteur attendu est calculé à partir des vecteurs nommés. Phrases de correction nommées pour deux termes (u⃗ seul, u⃗ − v⃗, mauvais sens) ; la correction ajoute la construction en pointillés : parallélogramme si les deux vecteurs donnés partent de l’origine de la flèche juste, sinon le second mis au bout du premier. Rien à masquer dans une évaluation : la combinaison est la tâche.'
				},
				{
					key: 'tracer: courbe',
					values:
						'courbe y = x^2 - 1, courbe f(x) = 2x + 1 sur [-2 ; 2], … avec 5 points (variables permises ; x² accepté)',
					defaultValue: 'aucune',
					description:
						'L’élève trace la courbe point par point : il touche le repère pour poser ses points sur les nœuds de la grille, ils se relient de gauche à droite par une ligne brisée. Un point par abscisse (en poser un sur la même verticale le remplace) ; toucher un point le retire, le glisser le déplace. Une case, juste si les points sont tous sur la courbe, vont du début à la fin de l’intervalle (sans sur : la fenêtre en x) et sont assez nombreux : par défaut, autant que de nœuds de la courbe d’abscisse entière, sinon N (avec N points, au moins 3). Les bornes doivent tomber sur des nœuds. Faux : une phrase par point faux (« f(−2) = 3 » si la fonction est nommée), la vraie courbe en vert. Rien à masquer dans une évaluation : l’expression est la tâche. Jamais avec placer: dans le même repère, ni avec une fonction dessinée qui passe par les points de la courbe (elle dessinerait la réponse).'
				},
				{
					key: 'vecteurs',
					values: 'u = AB, v = AC, ou AB sans nom (au plus 4 ; points pris dans points:)',
					defaultValue: 'aucun',
					description:
						'Flèches données, dessinées dans l’énoncé (écran et PDF) ; le nom (une minuscule) est écrit près du milieu de la flèche. Sert aussi de vocabulaire à tracer: vecteur u + v.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Une parabole',
			source: fence('courbe', 'x: -4 ; 6', 'y: -8 ; 12', 'f(x) = -(x+2)*(x-4)'),
			explanation: 'La fenêtre, puis une fonction : bleue, en trait plein par défaut.'
		},
		{
			title: 'Un repère orthonormé',
			source: fence(
				'courbe',
				'x: 0 ; 4',
				'y: 0 ; 4',
				'grille: 1',
				'repere: orthonormé',
				'f(x) = x^2   bleu   nom=C_f',
				'g(x) = sqrt(x)   rouge   nom=C_g',
				'd(x) = x   gris pointillé'
			),
			explanation:
				'Une unité a la même longueur sur les deux axes : la figure devient carrée et la symétrie par rapport à la droite y = x se voit.'
		},
		{
			title: 'Placer des points (question)',
			source: fence(
				'courbe',
				'x: -5 ; 5',
				'y: -4 ; 4',
				'grille: 1',
				'placer: A=(2 ; 3) ; B=(-1 ; 2) ; C=(0 ; -3)'
			),
			explanation:
				'Dans une question, l’élève choisit l’étiquette A, B ou C sous le repère, puis touche le repère ; chaque point compte pour une case. La consigne (« Place les points A(2 ; 3)… ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Tracer une droite (question)',
			source: fence('courbe', 'x: -5 ; 5', 'y: -5 ; 5', 'grille: 1', 'tracer: y = 2x - 1'),
			explanation:
				'Dans une question, l’élève pose deux points de la droite (étiquettes 1 et 2 sous le repère) ; la droite se dessine. La consigne (« Trace la droite d’équation y = 2x − 1 ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Tracer un vecteur (question)',
			source: fence('courbe', 'x: -5 ; 5', 'y: -5 ; 5', 'grille: 1', 'tracer: vecteur (3 ; -2)'),
			explanation:
				'Dans une question, l’élève pose l’origine où il veut, puis l’extrémité ; une flèche se dessine. La consigne (« Représente le vecteur de coordonnées (3 ; −2) ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Tracer un vecteur depuis un point (question)',
			source: fence(
				'courbe',
				'x: -5 ; 5',
				'y: -5 ; 5',
				'grille: 1',
				'points: A(-1 ; 2)',
				'tracer: vecteur u = (3 ; -2) depuis A'
			),
			explanation:
				'Origine imposée : A est dessiné, l’élève ne pose que l’extrémité. Le nom u sert à la phrase de correction.'
		},
		{
			title: 'Tracer un vecteur qui arrive en un point (question)',
			source: fence(
				'courbe',
				'x: -5 ; 5',
				'y: -5 ; 5',
				'grille: 1',
				'points: B(2 ; 0)',
				'tracer: vecteur u = (3 ; -2) vers B'
			),
			explanation:
				'Extrémité imposée : B est dessiné, l’élève ne pose que l’origine. S’il compte le vecteur en partant de B, la correction dit « mauvais sens ».'
		},
		{
			title: 'Tracer la somme de deux vecteurs (question)',
			source: fence(
				'courbe',
				'x: -6 ; 6',
				'y: -6 ; 6',
				'grille: 1',
				'points: A(-2 ; -1), B(1 ; 0), C(-1 ; 2)',
				'vecteurs: u = AB, v = AC',
				'tracer: vecteur u + v depuis A'
			),
			explanation:
				'Les flèches u et v sont dessinées ; l’élève trace u + v depuis A. La correction nomme l’erreur (« u⃗ seul », « u⃗ − v⃗ ») et dessine le parallélogramme en pointillés.'
		},
		{
			title: 'Tracer une courbe point par point (question)',
			source: fence('courbe', 'x: -3 ; 3', 'y: -2 ; 8', 'grille: 1', 'tracer: courbe y = x^2 - 1'),
			explanation:
				'L’élève calcule les images de −3 à 3 et pose les 7 points ; la ligne brisée se dessine au fur et à mesure. La consigne (« Calcule les images puis trace la courbe de f ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Construire l’escalier d’une suite (question)',
			source: fence(
				'courbe',
				'x: 0 ; 4',
				'y: 0 ; 4',
				'u(0) = 0 ; u(n+1) = sqrt(2*u(n)+3) pour n de 0 à 3 construire 3'
			),
			explanation:
				'Dans une question, l’élève construit u₁, u₂ et u₃ en touchant l’axe des abscisses ; la correction dessine le vrai escalier en vert. La consigne (« Construis sur l’axe des abscisses les termes u₁, u₂ et u₃ ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Des données dans un repère',
			source: fence(
				'courbe',
				'x: 0 ; 10',
				'y: 0 ; 30',
				'grille: 1 ; 5',
				'axes: x = Durée (min) ; y = Température (°C)',
				'points: A(0 ; 5), B(2 ; 10), C(4 ; 15)'
			),
			explanation: 'axes: écrit le titre de chaque axe, utile pour un graphique de données.'
		},
		{
			title: 'Deux séries, deux axes verticaux',
			source: fence(
				'courbe',
				'x: 2016 ; 2024',
				'y: 0 ; 50',
				'droite: 0 ; 1000',
				'grille: 1 ; 10',
				'axes: x = Année ; y = Abonnés (milliers) ; droite = Recettes (k€)',
				'données: (2016 ; 12) ; (2018 ; 20) ; (2020 ; 31) ; (2022 ; 38) ; (2024 ; 45)   bleu',
				'données droite: (2016 ; 900) ; (2018 ; 700) ; (2020 ; 640) ; (2022 ; 500) ; (2024 ; 420)   rouge'
			),
			explanation:
				'La série bleue se lit sur l’axe de gauche, la rouge sur celui de droite ; chaque axe a la couleur de sa série.'
		},
		{
			title: 'Deux fonctions et une grille',
			source: fence(
				'courbe',
				'x: -3 ; 5',
				'y: -3 ; 9',
				'grille: 1',
				'f(x) = x^2-2*x   bleu   nom=C_f',
				'g(x) = x+2   rouge pointillé   nom=C_g'
			),
			explanation: 'Position relative de deux courbes. La droite g est en pointillés.'
		},
		{
			title: 'Points remarquables et tangente',
			source: fence(
				'courbe',
				'x: -2 ; 6',
				'y: -2 ; 8',
				'grille: 1',
				'f(x) = -(x-2)^2+6',
				'points: A(0 ; 2), S(2 ; f(2))',
				'tangente: f ; 1'
			),
			explanation: 'S est placé grâce à f(2). La tangente est tracée en x = 1.'
		},
		{
			title: 'Fonction inverse et asymptotes',
			source: fence(
				'courbe',
				'x: -6 ; 6',
				'y: -5 ; 5',
				'f(x) = 1/(x-2)+1   vert',
				'asymptotes: x=2 ; y=1'
			),
			explanation: 'x=2 et y=1 sont les deux asymptotes.'
		},
		{
			title: 'Aire sous une courbe, sur un intervalle',
			source: fence(
				'courbe',
				'x: -1 ; 5',
				'y: -1 ; 5',
				'grille: 1',
				'f(x) = sqrt(x) sur [0 ; 4]   orange',
				'aire: f ; 1 ; 4',
				'taille: grande'
			),
			explanation: 'La courbe n’existe que sur [0 ; 4]. L’aire est colorée entre 1 et 4.'
		},
		{
			title: 'Suite récurrente en escalier',
			source: fence(
				'courbe',
				'x: 0 ; 5',
				'y: 0 ; 5',
				'v(0) = 1 ; v(n+1) = 0.5*v(n)+2 pour n de 0 à 6   rouge escalier termes'
			),
			explanation: 'Le repère est (uₙ ; uₙ₊₁), donc la fenêtre sert aux deux axes.'
		}
	],
	mistakes: [
		{
			title: 'Fenêtre oubliée',
			source: fence('courbe', 'x: -3 ; 3', 'f(x) = x^2'),
			message: 'Fenêtre manquante : ajouter une ligne « y: min ; max »',
			explanation: 'Les deux lignes x et y sont obligatoires. Ajoute par exemple y: -1 ; 9.'
		},
		{
			title: 'Fonction écrite en t',
			source: fence('courbe', 'x: -3 ; 3', 'y: -1 ; 9', 'f(t) = t^2'),
			message: 'Ligne 3 : la fonction f doit être écrite en x, pas en t',
			explanation: 'La variable est toujours x : écris f(x) = x^2.'
		},
		{
			title: 'Virgule à la place du point-virgule',
			source: fence('courbe', 'x: -3, 3', 'y: -1 ; 9', 'f(x) = x^2'),
			message: 'Ligne 1 : x attend deux valeurs séparées par « ; »',
			explanation: 'Les bornes se séparent par un point-virgule : x: -3 ; 3.'
		}
	],
	tryIt: fence(
		'courbe',
		'x: -4 ; 6',
		'y: -8 ; 12',
		'grille: 1 ; 2',
		'f(x) = -(x+2)*(x-4)   bleu   nom=C_f',
		'g(x) = 2*x+1   rouge pointillé   nom=C_g',
		'points: A(-2 ; 0), B(4 ; 0)'
	)
};
