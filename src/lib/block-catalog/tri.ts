/**
 * Catalogue — bloc ```tri (tri animé, outil n° 127)
 *
 * Réglages : `src/lib/ubumark/parser/tri-parser.ts` ; déroulé du tri :
 * `src/lib/ubumark/utils/tri-moteur.ts`.
 *
 * @module block-catalog/tri
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const triEntry: BlockCatalogEntry = {
	slug: 'tri',
	title: 'Tri animé',
	fences: ['tri'],
	nodeType: 'tri',
	summary:
		'Des barres portant leur nombre, rangées pas à pas par le tri à bulles : la paire comparée change de couleur, les échanges glissent, les comparaisons et les échanges sont comptés.',
	intro:
		'Vous donnez les nombres dans l’ordre de départ (une variable du modèle convient : valeurs: {{a}} ; {{b}} ; {{c}}). L’élève lance le tri avec « Lecture », l’arrête avec « Pause », ou avance d’une comparaison avec « Pas suivant ». Chaque passage s’arrête avant les barres déjà rangées, et un passage sans échange termine le tri. Le bloc s’anime partout, énoncé compris : si la question porte sur le nombre d’échanges ou de comparaisons, écrivez les nombres en texte dans l’énoncé et gardez le bloc pour la correction. Sur la fiche PDF, les barres restent dans l’ordre de départ. Le bloc ne pose pas de question : les réponses se donnent dans les cases du modèle.',
	settingGroups: [
		{
			settings: [
				{
					key: 'valeurs',
					values: '2 à 12 nombres entiers de 1 à 100, séparés par ;',
					defaultValue: null,
					description:
						'Les nombres à ranger, dans l’ordre de départ. La hauteur des barres leur est proportionnelle.'
				},
				{
					key: 'méthode',
					values: 'bulles',
					defaultValue: 'bulles',
					description: 'La méthode de tri. Seul le tri à bulles existe pour l’instant.'
				},
				{
					key: 'légende',
					values: 'un texte simple (120 caractères au plus)',
					defaultValue: 'aucune',
					description: 'Écrite sous les barres.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Cinq barres',
			source: fence('tri', 'valeurs: 5 ; 2 ; 4 ; 1 ; 3'),
			explanation: 'Le tri finit après 10 comparaisons et 7 échanges.'
		},
		{
			title: 'Déjà rangées',
			source: fence('tri', 'valeurs: 1 ; 2 ; 3 ; 4 ; 5', 'légende: Un seul passage suffit.'),
			explanation: 'Aucun échange au premier passage : le tri s’arrête après 4 comparaisons.'
		},
		{
			title: 'Ordre inverse',
			source: fence('tri', 'valeurs: 6 ; 5 ; 4 ; 3 ; 2 ; 1'),
			explanation:
				'Le cas le plus long : 6 × 5 ÷ 2 = 15 comparaisons, et chacune entraîne un échange.'
		}
	],
	mistakes: [
		{
			title: 'Une seule valeur',
			source: fence('tri', 'valeurs: 5'),
			message: 'écris de 2 à 12 valeurs',
			explanation: 'Il faut au moins deux barres à comparer.'
		},
		{
			title: 'Nombre décimal',
			source: fence('tri', 'valeurs: 5 ; 2,5 ; 4'),
			message: 'écris un nombre entier',
			explanation: 'Les barres portent des nombres entiers de 1 à 100.'
		},
		{
			title: 'Méthode inconnue',
			source: fence('tri', 'valeurs: 5 ; 2 ; 4', 'méthode: fusion'),
			message: 'méthode « fusion » inconnue',
			explanation: 'Seul le tri à bulles est animé.'
		}
	],
	tryIt: fence('tri', 'valeurs: 5 ; 2 ; 4 ; 1 ; 3', 'légende: Chaque barre est un Palotin.')
};
