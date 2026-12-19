/**
 * Catalogue — bloc ```rayer (grille de nombres à rayer, chantier `comptes-mere-ubu`)
 *
 * Réglages : `src/lib/ubumark/parser/rayer-parser.ts` ; nombres et tirage :
 * `src/lib/ubumark/utils/rayer-moteur.ts`.
 *
 * @module block-catalog/rayer
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const rayerEntry: BlockCatalogEntry = {
	slug: 'rayer',
	title: 'Grille à rayer',
	fences: ['rayer'],
	nodeType: 'rayer',
	summary:
		'Une grille de nombres, un total au bout de chaque ligne et sous chaque colonne. L’élève raye des nombres jusqu’à ce que chaque ligne et chaque colonne, sans ses nombres rayés, donne son total : du calcul mental en cherchant.',
	intro:
		'Vous donnez la taille de la grille et la sorte de nombres ; le bloc tire lui-même les nombres et les cases à rayer (entre un quart et la moitié), calcule les totaux et vérifie qu’il n’y a qu’une seule façon de rayer. Chaque ligne et chaque colonne garde au moins un nombre ; une ligne peut n’avoir rien à rayer. Avec rayer: oui, c’est une question : l’élève touche un nombre pour le rayer, le retouche pour le remettre. Les totaux ne s’allument pas pendant qu’il cherche : c’est à lui de calculer. Il est juste si chaque ligne et chaque colonne donne son total ; sinon, les lignes et colonnes fausses sont marquées en rouge. Chaque élève a sa grille : elle est tirée avec la question. Le corrigé montre la grille rayée et le calcul de chaque ligne. La consigne va dans l’énoncé, au-dessus. Sur la fiche PDF : la grille et ses totaux, l’élève barre au crayon ; le corrigé imprimé barre les bonnes cases.',
	settingGroups: [
		{
			settings: [
				{
					key: 'grille',
					values: 'colonnes x lignes, 3 à 6 colonnes, 3 à 6 lignes',
					defaultValue: null,
					description:
						'La taille de la grille, en cases. Pour qu’elle tienne sur un téléphone sans défiler, avec sa colonne de totaux : 6 colonnes au plus quand nombres et totaux ont 3 caractères au plus (−54), 4 de 4 à 6 caractères (39,6 ; 495), 3 au-delà.'
				},
				{
					key: 'nombres',
					values: 'entiers | relatifs | décimaux, bornes au choix (de a à b)',
					defaultValue: 'entiers (de 1 à 9)',
					description:
						'entiers : de 1 à 9, ou de a à b (1 à 99). relatifs : de −9 à 9, ou de a à b (un négatif et un positif, −99 à 99). décimaux : un chiffre après la virgule, de 0,1 à 9,9, ou de a à b (0,1 à 99,9), jamais entiers. Jamais de 0 dans la grille ; au moins 5 nombres possibles.'
				},
				{
					key: 'rayer',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'oui : une question, l’élève raye.'
				},
				{
					key: 'solution',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : la grille déjà rayée, sans question (cours, corrigé). Pas avec rayer: oui.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Des entiers, pour commencer',
			source: fence('rayer', 'grille: 4 x 4', 'rayer: oui'),
			explanation:
				'Des nombres de 1 à 9 : additions et soustractions de tête, en essayant une ligne puis en contrôlant les colonnes.'
		},
		{
			title: 'Des relatifs',
			source: fence('rayer', 'grille: 4 x 4', 'nombres: relatifs de -9 à 9', 'rayer: oui'),
			explanation:
				'Rayer un nombre négatif fait monter le total : de quoi travailler le sens des relatifs.'
		},
		{
			title: 'La grille rayée',
			source: fence('rayer', 'grille: 4 x 3', 'nombres: décimaux', 'solution: oui'),
			explanation: 'Sans question : les bonnes cases sont rayées, pour un exemple de cours.'
		}
	],
	mistakes: [
		{
			title: 'Nombres inconnus',
			source: fence('rayer', 'grille: 4 x 4', 'nombres: fractions', 'rayer: oui'),
			message: 'nombres « fractions » inconnus',
			explanation: 'Trois sortes pour l’instant : entiers, relatifs, décimaux.'
		},
		{
			title: 'Bornes à l’envers',
			source: fence('rayer', 'grille: 4 x 4', 'nombres: entiers de 20 à 10', 'rayer: oui'),
			message: 'bornes à l’envers',
			explanation: 'La plus petite borne d’abord : entiers de 10 à 20.'
		},
		{
			title: 'Grille trop large pour ses nombres',
			source: fence('rayer', 'grille: 6 x 4', 'nombres: décimaux', 'rayer: oui'),
			message: 'au plus 4 colonnes avec des nombres comme 59,4',
			explanation:
				'Des totaux longs élargissent les cases : la grille déborderait de l’écran d’un téléphone et cacherait les totaux.'
		}
	],
	tryIt: fence('rayer', 'grille: 5 x 4', 'nombres: relatifs', 'rayer: oui')
};
