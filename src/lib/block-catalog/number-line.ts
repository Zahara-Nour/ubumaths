/**
 * Catalogue — bloc ```line (droite graduée)
 *
 * Réglages : `src/lib/ubumark/parser/number-line-parser.ts`.
 *
 * @module block-catalog/number-line
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const numberLineEntry: BlockCatalogEntry = {
	slug: 'droite-graduee',
	title: 'Droite graduée',
	fences: ['line'],
	nodeType: 'number-line',
	summary:
		'Une droite graduée avec des points nommés, des intervalles et des repères cachés ; dans une question, l’élève y place un point.',
	intro:
		'Le bloc dessine une droite entre deux bornes, avec une graduation régulière. On y place des points nommés, des intervalles colorés et des repères à retrouver. Les nombres s’écrivent comme dans les autres blocs : 1/3, sqrt(2), \\pi, 2.5. Le séparateur décimal est le point, et la virgule sépare les éléments d’une liste.',
	settingGroups: [
		{
			title: 'La droite',
			settings: [
				{
					key: 'start',
					values: 'un nombre, une fraction ou une expression (-3, 1/2, \\pi)',
					defaultValue: null,
					description: 'Borne de gauche. Elle doit être plus petite que end.'
				},
				{
					key: 'end',
					values: 'un nombre, une fraction ou une expression',
					defaultValue: null,
					description: 'Borne de droite.'
				},
				{
					key: 'step',
					values: 'un nombre positif (1, 0.5, 1/4)',
					defaultValue: null,
					description: 'Écart entre deux graduations. 500 graduations au plus.'
				},
				{
					key: 'major',
					values: 'un entier positif',
					defaultValue: '1',
					description: 'Une grande graduation, avec son nombre écrit, toutes les major graduations.'
				},
				{
					key: 'scale',
					values: 'linear | log',
					defaultValue: 'linear',
					description: 'Échelle logarithmique : start et end doivent alors être positifs.'
				},
				{
					key: 'arrows',
					values: 'true | false',
					defaultValue: 'false',
					description: 'Des flèches aux deux bouts. Toute autre valeur que true vaut false.'
				}
			]
		},
		{
			title: 'Les nombres écrits',
			settings: [
				{
					key: 'labels',
					values: 'des nombres séparés par des virgules (0, 1/3, 2)',
					defaultValue: 'les grandes graduations',
					description: 'Seuls ces nombres sont écrits sous la droite.'
				},
				{
					key: 'hidden',
					values: 'des nombres séparés par des virgules',
					defaultValue: 'aucun',
					description:
						'Ces nombres sont remplacés par « ? » : l’élève doit les retrouver. Ils doivent figurer parmi les nombres écrits.'
				}
			]
		},
		{
			title: 'Points et intervalles',
			settings: [
				{
					key: 'points',
					values: 'Nom=nombre [couleur], séparés par des virgules (A=1/2 rouge, B=-1)',
					defaultValue: 'aucun',
					description:
						'Un point nommé, couleur facultative en dernier (bleu, rouge, vert, orange, violet, jaune, cyan, marron, rose, gris, noir, blanc, ou #rrggbb). Le point doit être entre start et end.'
				},
				{
					key: 'segments',
					values: '[a, b] ou ]a, b[ [couleur], séparés par des virgules',
					defaultValue: 'aucun',
					description:
						'Un intervalle, couleur facultative en dernier comme pour un point. Crochet tourné vers l’intervalle : fermé ; vers l’extérieur : ouvert, comme en cours. a doit être plus petit que b.'
				}
			]
		},
		{
			title: 'Zooms',
			settings: [
				{
					key: 'zoom',
					values:
						'début ; fin ; step pas, puis major n et labels a, b si besoin (zoom: 12.4 ; 12.5 ; step 0.01)',
					defaultValue: 'aucun',
					description:
						'Une droite agrandie sous la précédente, reliée par deux pointillés au morceau qu’elle agrandit. Début et fin sur des graduations de la droite du dessus ; une ligne zoom: par zoom, 4 au plus, chacun dans le précédent. Sans labels, aucun nombre écrit : l’élève les retrouve. Les points se dessinent sur toutes les droites où ils tombent. Avec placer:, l’élève pose son point sur le dernier zoom. Ni representer:, ni graduer:, ni segments:, ni scale: log avec un zoom.'
				}
			]
		},
		{
			title: 'Dans une question : placer un point',
			settings: [
				{
					key: 'placer',
					values: 'un nombre de la droite, sur une graduation (7, 3/4, 0.3)',
					defaultValue: 'aucun',
					description:
						'L’élève touche la droite pour y poser son point (ou les boutons ◀ ▶) : la droite compte pour une case, juste si le point est sur ce nombre. Jamais écrit à l’écran. Sans points: (un seul point, celui de l’élève). Sur le PDF, la droite sans point : l’enfant fait sa croix.'
				}
			]
		},
		{
			title: 'Dans une question : représenter un intervalle',
			settings: [
				{
					key: 'representer',
					values: 'un intervalle, bornes sur des graduations ([2, +inf[, ]-inf, 3], [-1, 3[)',
					defaultValue: 'aucun',
					description:
						'L’élève touche la droite pour poser la borne, choisit le côté des solutions (← vers la gauche, vers la droite →) et bascule la borne comprise / exclue ; intervalle borné : il pose les deux bornes. La droite compte pour une case, juste si bornes, côté et crochets le sont. Jamais écrit à l’écran. Ni placer: ni segments: avec.'
				}
			]
		},
		{
			title: 'Dans une question : graduer la droite',
			settings: [
				{
					key: 'graduer',
					values: 'le nombre de parts dans un intervalle de step, de 2 à 12 (graduer: 3)',
					defaultValue: 'aucun',
					description:
						'La droite ne montre que les graduations de step ; sous elle, « Parts dans une unité : − 1 + ». L’élève partage chaque intervalle en parts égales, tracées par l’écran, puis pose les points de placer: (facultatif) sur SES graduations ; changer le nombre de parts retire les points. Une case pour les parts (juste s’il en choisit autant), puis une par point, jugé sur sa valeur (10/6 vaut 5/3). Les points de placer: doivent tomber sur la grille partagée. Ni points:, ni representer:, ni segments:, ni scale: log. Sur le PDF, aucune graduation intermédiaire : l’enfant partage au guide-âne (voir unite:).'
				}
			]
		},
		{
			title: 'Sur le PDF',
			settings: [
				{
					key: 'unite',
					values: 'une longueur en cm (unite: 6 cm)',
					defaultValue: 'droite de 12 cm, réduite à la colonne',
					description:
						'La longueur réelle d’un intervalle de step sur le PDF : elle n’est réduite que si la colonne est trop étroite (fiche en deux colonnes : longueur alors fausse). 17 cm au plus en tout. Sans effet à l’écran ; utile pour graduer au guide-âne ou mesurer à la règle.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Une droite simple',
			source: fence('line', 'start: 0', 'end: 10', 'step: 1'),
			explanation: 'Les trois lignes obligatoires : chaque graduation est écrite.'
		},
		{
			title: 'Placer des quarts',
			source: fence(
				'line',
				'start: 0',
				'end: 2',
				'step: 1/4',
				'major: 4',
				'points: A=3/4 rouge, B=5/4 bleu'
			),
			explanation: 'Un quart par graduation ; seuls 0, 1 et 2 sont écrits (major: 4).'
		},
		{
			title: 'Des décimaux à retrouver',
			source: fence(
				'line',
				'start: 0',
				'end: 1',
				'step: 0.1',
				'major: 5',
				'labels: 0, 0.5, 1',
				'hidden: 0.5',
				'points: M=0.7'
			),
			explanation: 'Le 0.5 devient « ? » : l’élève le retrouve, puis lit M.'
		},
		{
			title: 'Température avec des négatifs',
			source: fence(
				'line',
				'start: -6',
				'end: 6',
				'step: 1',
				'major: 2',
				'arrows: true',
				'points: A=-4 bleu, B=3 rouge'
			),
			explanation: 'Une flèche à chaque bout pour montrer que la droite continue.'
		},
		{
			title: 'Intervalles ouvert et fermé',
			source: fence(
				'line',
				'start: -3',
				'end: 5',
				'step: 1',
				'segments: [-2, 1] vert, ]2, 4[ orange'
			),
			explanation:
				'[-2, 1] est fermé aux deux bouts (crochets tournés vers l’intervalle) ; ]2, 4[ est ouvert aux deux bouts (crochets tournés vers l’extérieur).'
		},
		{
			title: 'Demi-droite (solutions d’une inéquation)',
			source: fence(
				'line',
				'start: -3',
				'end: 5',
				'step: 1',
				'arrows: true',
				'segments: [2, +inf[ vert'
			),
			explanation:
				'x ⩾ 2 : crochet tourné vers les solutions en 2, trait jusqu’au bout de la flèche. -inf s’écrit à gauche (]-inf, 3]) ; l’infini est toujours exclu.'
		},
		{
			title: 'Lire au millième par zooms successifs',
			source: fence(
				'line',
				'start: 12',
				'end: 13',
				'step: 0.1',
				'labels: 12, 13',
				'points: A=12.4, C=12.5, B=12.473',
				'zoom: 12.4 ; 12.5 ; step 0.01',
				'zoom: 12.47 ; 12.48 ; step 0.001'
			),
			explanation:
				'Chaque zoom agrandit le morceau entre deux graduations de la droite du dessus ; B se lit sur le dernier. Les zooms n’ont aucun nombre écrit : l’élève les retrouve.'
		},
		{
			title: 'Placer un nombre (question)',
			source: fence('line', 'start: 0', 'end: 20', 'step: 1', 'labels: 0, 10, 20', 'placer: 7'),
			explanation:
				'Dans une question, l’élève pose son point ; la réponse est juste s’il est sur 7. La consigne (« Place le nombre 7. ») va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Placer au millième grâce aux zooms (question)',
			source: fence(
				'line',
				'start: 12',
				'end: 13',
				'step: 0.1',
				'labels: 12, 13',
				'zoom: 12.4 ; 12.5 ; step 0.01',
				'zoom: 12.47 ; 12.48 ; step 0.001',
				'placer: 12.473'
			),
			explanation:
				'L’élève pose son point sur le dernier zoom, la seule droite assez fine ; la réponse est juste s’il est sur 12,473. Le point doit tomber sur une graduation du dernier zoom.'
		},
		{
			title: 'Représenter les solutions d’une inéquation (question)',
			source: fence(
				'line',
				'start: -3',
				'end: 5',
				'step: 1',
				'arrows: true',
				'representer: [2, +inf['
			),
			explanation:
				'x ⩾ 2 : l’élève pose la borne en 2, choisit « vers la droite → » et garde la borne comprise. Un intervalle borné ([-1, 3[) se représente en posant deux bornes. La consigne va dans l’énoncé, au-dessus.'
		},
		{
			title: 'Graduer en tiers, puis placer (question)',
			source: fence(
				'line',
				'start: 0',
				'end: 2',
				'step: 1',
				'graduer: 3',
				'placer: A=5/3',
				'unite: 6 cm'
			),
			explanation:
				'L’élève partage chaque unité en 3 parts avec − / +, puis pose A sur la 5e graduation. Deux cases : les parts, puis A. Sur le PDF, l’unité mesure 6 cm et n’est pas partagée : l’enfant la partage au guide-âne.'
		},
		{
			title: 'Placer plusieurs nombres (question)',
			source: fence(
				'line',
				'start: 0',
				'end: 20',
				'step: 1',
				'labels: 0, 10, 20',
				'placer: A=3 ; B=7 ; C=12'
			),
			explanation:
				'Un point par lettre majuscule, séparés par « ; » (6 au plus) ; chaque point compte pour une case. L’élève choisit l’étiquette A, B ou C sous la droite, puis touche la droite.'
		},
		{
			title: 'Un nombre irrationnel',
			source: fence(
				'line',
				'start: 0',
				'end: 4',
				'step: 0.5',
				'major: 2',
				'points: R=sqrt(2) rouge, P=\\pi violet'
			),
			explanation: 'sqrt(2) et \\pi se placent à leur valeur approchée.'
		}
	],
	mistakes: [
		{
			title: 'Virgule décimale dans un point',
			source: fence('line', 'start: 0', 'end: 2', 'step: 0.5', 'points: A=0,5'),
			explanation:
				'Le prof voit le texte du bloc en clair, sans droite et sans message. La virgule sépare les éléments d’une liste : « 0,5 » devient deux éléments. Écrire 0.5 avec un point.'
		},
		{
			title: 'Point hors de la droite',
			source: fence('line', 'start: 0', 'end: 5', 'step: 1', 'points: A=7'),
			explanation:
				'Le prof voit le texte du bloc en clair, sans droite et sans message. A=7 sort de [0, 5] : élargir end ou changer le point.'
		}
	],
	tryIt: fence(
		'line',
		'start: 0',
		'end: 3',
		'step: 1/2',
		'major: 2',
		'labels: 0, 1, 2, 3',
		'hidden: 2',
		'points: A=3/2 rouge, B=5/2 bleu'
	)
};
