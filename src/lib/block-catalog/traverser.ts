/**
 * Catalogue — bloc ```traverser (grille à traverser, chantier `peages`)
 *
 * Réglages : `src/lib/ubumark/parser/traverser-parser.ts` ; tirage :
 * `src/lib/ubumark/utils/traverser-moteur.ts`.
 *
 * @module block-catalog/traverser
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const traverserEntry: BlockCatalogEntry = {
	slug: 'traverser',
	title: 'Grille à traverser',
	fences: ['traverser'],
	nodeType: 'traverser',
	summary:
		'Un nombre entre en haut à gauche et traverse des cases qui le changent (+ 4, × (−3), au carré) ou le contrôlent (passe si > 3). L’élève trouve le chemin qui donne la valeur demandée à la sortie.',
	intro:
		'Vous donnez la taille de la grille, les opérations et les contrôles ; le bloc tire lui-même les cases, le départ et la valeur demandée, tous entiers, et vérifie qu’un seul chemin convient. Avec traverser: oui, c’est une question : l’élève touche la première case, puis une case voisine, et ainsi de suite jusqu’à la sortie, chaque case une fois au plus. Pendant qu’il cherche, l’écran ne donne pas son nombre et les contrôles ne réagissent pas : c’est à lui de calculer. Faux, il apprend où son chemin casse : le contrôle qui bloque et ce que valait son nombre, ou la valeur obtenue à la sortie. Chaque élève a sa grille : elle est tirée avec la question. Le corrigé montre le bon chemin et le nombre après chaque case. Sur le bon chemin, aucun nombre ne dépasse 100 (ni −100) ; ailleurs, impasses comprises, 200 (ni −200). Avec des contrôles, le bon chemin en traverse au moins un, et l’un d’eux au moins ferme un autre chemin qui conviendrait. La consigne va dans l’énoncé, au-dessus ; le bloc affiche le départ et la valeur demandée. Sur la fiche PDF, l’élève trace au crayon.',
	settingGroups: [
		{
			settings: [
				{
					key: 'grille',
					values: 'colonnes x lignes, 2 à 4 colonnes, 2 à 4 lignes',
					defaultValue: null,
					description: 'La taille de la grille, en cases.'
				},
				{
					key: 'opérations',
					values: '+, −, ×, carré',
					defaultValue: '+, −, ×',
					description:
						'Les cases qui changent le nombre, au moins + ou −. + et − : de 1 à 9. × : par −3, −2, −1, 2 ou 3. carré : une ou deux cases « au carré ». Une opération choisie peut, rarement, manquer dans une petite grille ; le carré jamais. Carré sans contrôle : moins de 12 cases.'
				},
				{
					key: 'contrôles',
					values: 'comparaison, distance, multiple | aucun',
					defaultValue: 'aucun',
					description:
						'Les cases qui laissent passer le nombre ou le bloquent. comparaison : « passe si > −4 ». distance : « passe si |x − 2| < 5 ». multiple : « passe si pair », « passe si multiple de 3 ». Au moins 3 x 2.'
				},
				{
					key: 'détour',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : le bon chemin est toujours plus long que le plus court. Au moins 3 x 2, et 3 x 3 avec des contrôles.'
				},
				{
					key: 'traverser',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'oui : une question, l’élève trace le chemin.'
				},
				{
					key: 'solution',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : le bon chemin déjà tracé, sans question (cours, corrigé). Pas avec traverser: oui.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Des relatifs, sans contrôle',
			source: fence('traverser', 'grille: 3 x 3', 'traverser: oui'),
			explanation:
				'Additions, soustractions et multiplications de relatifs : il faut calculer pour savoir où l’on en est.'
		},
		{
			title: 'Comparer des relatifs',
			source: fence('traverser', 'grille: 3 x 3', 'contrôles: comparaison', 'traverser: oui'),
			explanation:
				'Une case comme « passe si > −4 » bloque −6 : l’élève prévoit son nombre avant d’y entrer.'
		},
		{
			title: 'La valeur absolue comme distance, avec un détour',
			source: fence(
				'traverser',
				'grille: 4 x 3',
				'opérations: +, −, ×, carré',
				'contrôles: distance',
				'détour: oui',
				'traverser: oui'
			),
			explanation:
				'« |x − 2| < 5 » se lit « à moins de 5 de 2 » : le nombre est strictement entre −3 et 7.'
		},
		{
			title: 'Le chemin tracé',
			source: fence('traverser', 'grille: 3 x 2', 'solution: oui'),
			explanation: 'Sans question : le bon chemin et le nombre après chaque case, pour un cours.'
		}
	],
	mistakes: [
		{
			title: 'Opération inconnue',
			source: fence('traverser', 'grille: 3 x 3', 'opérations: +, racine', 'traverser: oui'),
			message: 'opération « racine » inconnue',
			explanation: 'Quatre sortes pour l’instant : +, −, × et carré. Tout reste entier.'
		},
		{
			title: 'Contrôles dans une grille trop petite',
			source: fence('traverser', 'grille: 2 x 2', 'contrôles: multiple', 'traverser: oui'),
			message: 'grille trop petite pour des contrôles',
			explanation: 'En 2 x 2, il n’y a que deux chemins : un contrôle n’y servirait à rien.'
		},
		{
			title: 'Ni + ni −',
			source: fence('traverser', 'grille: 3 x 3', 'opérations: ×, carré', 'traverser: oui'),
			message: 'il faut + ou −',
			explanation:
				'Avec des multiplications seules, l’ordre ne compte plus et les chemins se valent.'
		}
	],
	tryIt: fence('traverser', 'grille: 3 x 3', 'contrôles: comparaison, multiple', 'traverser: oui')
};
