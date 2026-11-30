/**
 * Catalogue — bloc ```tableur (formule de tableur jugée en la recalculant, outil n° 105)
 *
 * Réglages : `src/lib/ubumark/parser/tableur-parser.ts` ; calcul (calculateur du bloc, `tableur-calcul.ts`) et
 * grilles d'essai : `src/lib/ubumark/utils/tableur-moteur.ts` ; juge :
 * `src/lib/ubumark/utils/tableur-answer.ts`.
 *
 * @module block-catalog/tableur
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const tableurEntry: BlockCatalogEntry = {
	slug: 'tableur',
	title: 'Formule de tableur',
	fences: ['tableur'],
	nodeType: 'tableur',
	summary:
		'Une feuille de tableur (colonnes A, B…, lignes 1, 2…) ; dans chaque cellule marquée ?, l’élève tape la formule qui la calcule.',
	intro:
		'Vous dessinez la feuille : une ligne d’en-tête avec les lettres des colonnes, puis une ligne par ligne de la feuille, son numéro devant, les cellules séparées par |. Une cellule est un nombre, un mot, vide, ou ? : c’est là que l’élève tape sa formule (une case de réponse par cellule ?). Pour chaque cellule ?, une ligne attendu donne une formule juste. L’élève tape dans un champ texte, avec une rangée de touches = + − × ÷ ( ) : pour le téléphone. Sa formule est juste si elle donne les mêmes valeurs que la vôtre sur la feuille affichée et sur cinq autres feuilles où tous les nombres changent : =A2+A2 est juste pour =A2*2, mais =14 ne l’est pas, même si 14 est la bonne valeur ici. Minuscules, espaces, ×, ÷ et virgule décimale sont acceptés ; les fonctions lues sont SOMME, MOYENNE, MEDIANE, MIN, MAX, SI et ARRONDI, arguments séparés par ;. Avec plusieurs cellules ?, chacune est jugée seule. Le corrigé montre la formule de l’élève, une formule juste et le tableau des essais. Sur la fiche PDF : la feuille, les cellules ? vides et encadrées.',
	settingGroups: [
		{
			settings: [
				{
					key: '| A | B',
					values: 'lettres des colonnes',
					defaultValue: null,
					description:
						'La ligne d’en-tête, qui commence par | : les colonnes A, B, C… dans l’ordre (8 au plus).'
				},
				{
					key: '2 | 7 | ?',
					values: 'numéro | cellule | cellule…',
					defaultValue: null,
					description:
						'Une ligne de la feuille : son numéro, puis ses cellules. ? marque la cellule où l’élève tape sa formule. Variables {{n}} comprises.'
				},
				{
					key: 'attendu B2',
					values: 'formule (=A2*2)',
					defaultValue: null,
					description:
						'Une formule juste pour la cellule ? B2, qui commence par =. Elle doit utiliser des cellules qui contiennent des nombres.'
				},
				{
					key: 'solution',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'oui : votre formule écrite dans la cellule (cours, corrigé imprimé).'
				}
			]
		}
	],
	examples: [
		{
			title: 'Le double d’un nombre',
			source: fence(
				'tableur',
				'  | A      | B',
				'1 | Nombre | Double',
				'2 | 7      | ?',
				'attendu B2: =A2*2'
			),
			explanation:
				'=A2*2, =2*A2, =A2+A2 sont justes ; =14 ne l’est pas : la formule doit suivre la cellule A2.'
		},
		{
			title: 'Une moyenne',
			source: fence(
				'tableur',
				'  | A       | B',
				'1 | Élève   | Note',
				'2 | Ana     | 12',
				'3 | Bilal   | 9',
				'4 | Chloé   | 15',
				'5 | Dylan   | 8',
				'6 | Moyenne | ?',
				'attendu B6: =MOYENNE(B2:B5)'
			),
			explanation: '=MOYENNE(B2:B5), =SOMME(B2:B5)/4 et =(B2+B3+B4+B5)/4 sont justes.'
		},
		{
			title: 'Une chaîne d’opérations',
			source: fence(
				'tableur',
				'  | A | B | C',
				'1 | 5 | ? | ?',
				'attendu B1: =A1+4',
				'attendu C1: =B1*3'
			),
			explanation:
				'Deux cellules ?, deux cases. C1 est jugée avec la bonne valeur en B1, même si l’élève s’est trompé en B1.'
		},
		{
			title: 'La formule montrée',
			source: fence(
				'tableur',
				'  | A      | B',
				'1 | Nombre | Double',
				'2 | 7      | ?',
				'attendu B2: =A2*2',
				'solution: oui'
			),
			explanation: 'Votre formule est écrite dans la cellule, pour un cours ou un corrigé imprimé.'
		}
	],
	mistakes: [
		{
			title: 'Une formule constante',
			source: fence('tableur', '  | A | B', '1 | 7 | ?', 'attendu B1: =14'),
			message: 'la formule donne toujours 14',
			explanation:
				'La formule attendue doit utiliser des cellules qui contiennent des nombres : =A1*2.'
		},
		{
			title: 'Une cellule ? sans formule',
			source: fence('tableur', '  | A | B', '1 | 7 | ?'),
			message: 'il manque la ligne attendu B1:',
			explanation: 'Chaque cellule ? a sa ligne attendu : attendu B1: =A1*2.'
		},
		{
			title: 'Aucune cellule ?',
			source: fence('tableur', '  | A | B', '1 | 7 | 14'),
			message: 'aucune cellule ?',
			explanation: 'Mettez ? dans la cellule où l’élève tape sa formule.'
		}
	],
	tryIt: fence(
		'tableur',
		'  | A    | B',
		'1 | Prix | Prix × 3',
		'2 | 4,5  | ?',
		'attendu B2: =A2*3'
	)
};
