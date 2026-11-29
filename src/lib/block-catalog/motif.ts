/**
 * Catalogue — bloc ```motif (motif évolutif à continuer, outil n° 72)
 *
 * Réglages : `src/lib/ubumark/parser/motif-parser.ts` ; juge :
 * `src/lib/ubumark/utils/motif-answer.ts`.
 *
 * @module block-catalog/motif
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const motifEntry: BlockCatalogEntry = {
	slug: 'motif',
	title: 'Motif à continuer',
	fences: ['motif'],
	nodeType: 'motif',
	summary:
		'Les premières étapes d’un motif qui grandit (jetons, allumettes, cubes), puis une grille vide où l’élève construit l’étape suivante.',
	intro:
		'Vous dessinez TOUTES les étapes, y compris la dernière : c’est celle que l’élève construit, elle est cachée dans l’énoncé. L’élève voit « Étape 1 », « Étape 2 »… dessinées, puis une grille vide un peu plus grande que l’étape attendue : il touche un carreau pour poser ou retirer un jeton, ou le trait entre deux points pour poser ou retirer une allumette. Avec des cubes, les étapes sont dessinées en perspective : l’élève écrit le nombre de cubes de chaque pile sur une vue de dessus vide, et son empilement se dessine en perspective à côté, au fur et à mesure. Sa construction est juste où qu’elle soit dans la grille ; tournée ou retournée, elle est fausse (le motif dit dans quel sens il grandit). S’il se trompe, un message dit s’il manque des pièces, s’il y en a trop, si la forme est tournée, ou si le nombre est bon mais pas la forme ; le corrigé dessine l’étape attendue. Tout bloc motif est une question (une case de réponse). Sur la fiche PDF : les étapes données et une grille vide (quadrillage, grille de points pour les allumettes, vue de dessus où écrire les hauteurs pour les cubes) ; le corrigé imprimé dessine l’étape attendue.',
	settingGroups: [
		{
			settings: [
				{
					key: 'pieces',
					values: 'jetons | allumettes | cubes',
					defaultValue: null,
					description:
						'Ce que l’élève pose : des jetons dans un quadrillage, des allumettes entre des points, ou des piles de cubes (il écrit leurs hauteurs sur une vue de dessus).'
				},
				{
					key: 'etape',
					values: 'le dessin, en retrait, sur les lignes suivantes',
					defaultValue: null,
					description:
						'Une étape du motif, 2 à 5 fois ; la dernière est celle à construire. Jetons : o pour un jeton, . pour rien, séparés par des espaces, rangées de même longueur (8 jetons de large au plus). Allumettes : + pour un coin, - pour une allumette horizontale entre deux +, | pour une allumette verticale sous un + (7 carrés de large au plus). Cubes : la hauteur de chaque pile, vue de dessus, comme dans le bloc cubes (première rangée au fond, 0 pour une case sans pile, 6 piles de large et 6 cubes de haut au plus).'
				},
				{
					key: 'solution',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : l’étape attendue dessinée à la place de la grille vide (cours, corrigé imprimé).'
				}
			]
		}
	],
	examples: [
		{
			title: 'Croix de jetons',
			source: fence(
				'motif',
				'pieces: jetons',
				'etape:',
				'  . o .',
				'  o o o',
				'  . o .',
				'etape:',
				'  . . o . .',
				'  . . o . .',
				'  o o o o o',
				'  . . o . .',
				'  . . o . .',
				'etape:',
				'  . . . o . . .',
				'  . . . o . . .',
				'  . . . o . . .',
				'  o o o o o o o',
				'  . . . o . . .',
				'  . . . o . . .',
				'  . . . o . . .'
			),
			explanation:
				'Deux étapes données (5 puis 9 jetons) ; l’élève pose la troisième, une croix de 13 jetons.'
		},
		{
			title: 'Rangée de carrés d’allumettes',
			source: fence(
				'motif',
				'pieces: allumettes',
				'etape:',
				'  +-+',
				'  | |',
				'  +-+',
				'etape:',
				'  +-+-+',
				'  | | |',
				'  +-+-+',
				'etape:',
				'  +-+-+-+',
				'  | | | |',
				'  +-+-+-+'
			),
			explanation:
				'1, 2 carrés donnés ; l’élève pose les 10 allumettes de 3 carrés côte à côte, entre les points de la grille.'
		},
		{
			title: 'Escalier de jetons',
			source: fence(
				'motif',
				'pieces: jetons',
				'etape:',
				'  o',
				'etape:',
				'  o .',
				'  o o',
				'etape:',
				'  o . .',
				'  o o .',
				'  o o o',
				'etape:',
				'  o . . .',
				'  o o . .',
				'  o o o .',
				'  o o o o'
			),
			explanation: 'Trois étapes données ; un escalier tourné dans l’autre sens est faux.'
		},
		{
			title: 'Escalier de cubes',
			source: fence(
				'motif',
				'pieces: cubes',
				'etape:',
				'  1',
				'etape:',
				'  1 2',
				'etape:',
				'  1 2 3'
			),
			explanation:
				'Deux étapes données en perspective ; l’élève écrit 1, 2 et 3 sur trois cases voisines de la vue de dessus (6 cubes).'
		},
		{
			title: 'Coin de cubes qui grandit',
			source: fence(
				'motif',
				'pieces: cubes',
				'etape:',
				'  1 1',
				'  1 0',
				'etape:',
				'  2 1 1',
				'  1 0 0',
				'  1 0 0'
			),
			explanation:
				'Plusieurs rangées : la première est au fond, la dernière devant, comme dans le bloc cubes.'
		}
	],
	mistakes: [
		{
			title: 'Une seule étape',
			source: fence('motif', 'pieces: jetons', 'etape:', '  o o'),
			message: 'il faut au moins 2 étapes',
			explanation: 'Dessinez au moins une étape donnée, puis celle à construire (la dernière).'
		},
		{
			title: 'Pièces inconnues',
			source: fence('motif', 'pieces: billes', 'etape:', '  o', 'etape:', '  o o'),
			message: 'jetons, allumettes ou cubes',
			explanation: 'Trois sortes de pièces : jetons, allumettes et cubes.'
		},
		{
			title: 'Étape vide',
			source: fence('motif', 'pieces: jetons', 'etape:', '  . .', 'etape:', '  o o'),
			message: 'étape 1 vide',
			explanation: 'Chaque étape a au moins un jeton (o) ou une allumette (- ou |).'
		},
		{
			title: 'Caractère inconnu',
			source: fence('motif', 'pieces: jetons', 'etape:', '  o x o', 'etape:', '  o o o o'),
			message: 'caractère « x » inconnu',
			explanation:
				'Jetons : o pour un jeton, . pour une case vide. Allumettes : +, - et |. Cubes : un chiffre de 0 à 6 par pile.'
		},
		{
			title: 'Rangées inégales',
			source: fence('motif', 'pieces: jetons', 'etape:', '  o o', '  o', 'etape:', '  o o o'),
			message: 'rangées inégales',
			explanation:
				'Toutes les rangées d’une étape ont la même longueur : complétez avec des points.'
		},
		{
			title: 'Allumette mal placée',
			source: fence('motif', 'pieces: allumettes', 'etape:', '  +--+', 'etape:', '  +-+-+'),
			message: 'allumette mal placée',
			explanation:
				'Une seule allumette - entre deux coins + (+-+-+), une allumette | sous un coin, une rangée de | entre deux rangées de coins.'
		},
		{
			title: 'Dessin d’allumettes inachevé',
			source: fence('motif', 'pieces: allumettes', 'etape:', '  +-+', '  | |', 'etape:', '  +-+'),
			message: 'finit par une rangée de coins',
			explanation: 'Le dessin commence et finit par une rangée de coins : +-+, puis | |, puis +-+.'
		},
		{
			title: 'Étape trop large',
			source: fence('motif', 'pieces: jetons', 'etape:', '  o', 'etape:', '  o o o o o o o o o'),
			message: 'trop large',
			explanation:
				'8 jetons de large au plus (7 carrés d’allumettes) : la grille de l’élève doit tenir sur un téléphone.'
		}
	],
	tryIt: fence(
		'motif',
		'pieces: jetons',
		'etape:',
		'  o o',
		'etape:',
		'  o o o',
		'etape:',
		'  o o o o'
	)
};
