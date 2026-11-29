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
		'Les premières étapes d’un motif qui grandit (jetons, allumettes), puis une grille vide où l’élève construit l’étape suivante.',
	intro:
		'Vous dessinez TOUTES les étapes, y compris la dernière : c’est celle que l’élève construit, elle est cachée dans l’énoncé. L’élève voit « Étape 1 », « Étape 2 »… dessinées, puis une grille vide un peu plus grande que l’étape attendue : il touche un carreau pour poser ou retirer un jeton, ou le trait entre deux points pour poser ou retirer une allumette. Sa construction est juste où qu’elle soit dans la grille ; tournée ou retournée, elle est fausse (le motif dit dans quel sens il grandit). S’il se trompe, un message dit s’il manque des pièces, s’il y en a trop, si la forme est tournée, ou si le nombre est bon mais pas la forme ; le corrigé dessine l’étape attendue. Tout bloc motif est une question (une case de réponse). Sur la fiche PDF : les étapes données et une grille vide (quadrillage, ou grille de points pour les allumettes) ; le corrigé imprimé dessine l’étape attendue.',
	settingGroups: [
		{
			settings: [
				{
					key: 'pieces',
					values: 'jetons | allumettes',
					defaultValue: null,
					description:
						'Ce que l’élève pose : des jetons dans un quadrillage, ou des allumettes entre des points.'
				},
				{
					key: 'etape',
					values: 'le dessin, en retrait, sur les lignes suivantes',
					defaultValue: null,
					description:
						'Une étape du motif, 2 à 5 fois ; la dernière est celle à construire. Jetons : o pour un jeton, . pour rien, séparés par des espaces, rangées de même longueur (8 jetons de large au plus). Allumettes : + pour un coin, - pour une allumette horizontale entre deux +, | pour une allumette verticale sous un + (7 carrés de large au plus).'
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
			message: 'jetons ou allumettes',
			explanation: 'Deux sortes de pièces : jetons et allumettes.'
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
			explanation: 'Jetons : o pour un jeton, . pour une case vide. Allumettes : +, - et |.'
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
