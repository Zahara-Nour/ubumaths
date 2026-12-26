/**
 * Catalogue — bloc ```echiquier (l'échiquier d'un problème, outil n° 67)
 *
 * Réglages : `src/lib/ubumark/parser/echiquier-parser.ts` ; juge :
 * `src/lib/ubumark/utils/echiquier-answer.ts`.
 *
 * @module block-catalog/echiquier
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const echiquierEntry: BlockCatalogEntry = {
	slug: 'echiquier',
	title: 'Échiquier d’un problème',
	fences: ['echiquier'],
	nodeType: 'echiquier',
	summary:
		'Le tableau d’un problème : les grandeurs en lignes (prix unitaire, masse…), les objets en colonnes (pommes, total…), les données de l’énoncé dans les cases. Avec construire: oui, l’élève construit le tableau lui-même.',
	intro:
		'Méthode de l’IREM de Lorraine (« La lecture d’énoncés et le sens des opérations ») : une relation sur une même ligne mène plutôt à une addition ou une soustraction, sur une même colonne plutôt à une multiplication ou une division. Vous écrivez le tableau attendu et, si vous voulez, des en-têtes en plus qui ne servent pas. Avec construire: oui, l’élève part d’une ligne et d’une colonne : il choisit chaque en-tête et chaque donnée dans une liste, ajoute ou retire des lignes et des colonnes. Son tableau est juste s’il a les mêmes en-têtes (dans n’importe quel ordre) et chaque donnée à la bonne case. Avec griser:, l’élève grise en plus, d’un bouton sous l’en-tête, les lignes et les colonnes qui ne servent pas : c’est juste si le tableau est le bon et le grisage le vôtre. Les questions « en ligne ou en colonne ? » et « quelle opération ? » se posent dans des cases à choix sous le bloc. Sur la fiche PDF : un tableau vide un peu plus grand que l’attendu et les listes dessous (avec griser:, la consigne de hachurer ce qui ne sert pas).',
	settingGroups: [
		{
			settings: [
				{
					key: 'lignes',
					values: 'en-tête ; en-tête ; …',
					defaultValue: null,
					description: 'Les grandeurs, une par ligne du tableau (5 au plus).'
				},
				{
					key: 'colonnes',
					values: 'en-tête ; en-tête ; …',
					defaultValue: null,
					description: 'Les objets, un par colonne du tableau (5 au plus).'
				},
				{
					key: 'cases',
					values: 'case | case ; case | case',
					defaultValue: null,
					description:
						'Les données, ligne par ligne séparées par ;, les cases d’une ligne par |. Une case peut rester vide ; ? marque ce qu’on cherche.'
				},
				{
					key: 'autres lignes',
					values: 'en-tête ; …',
					defaultValue: null,
					description: 'Des grandeurs proposées en plus, qui ne servent pas (8 en tout au plus).'
				},
				{
					key: 'autres colonnes',
					values: 'en-tête ; …',
					defaultValue: null,
					description: 'Des objets proposés en plus, qui ne servent pas (8 en tout au plus).'
				},
				{
					key: 'construire',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'oui : l’élève construit le tableau (une case de réponse).'
				},
				{
					key: 'griser',
					values: 'en-tête ; en-tête ; …',
					defaultValue: null,
					description:
						'Les lignes ou colonnes qui ne servent pas (des en-têtes de lignes: ou de colonnes:). Avec construire: oui, l’élève les grise ; sinon le tableau les montre hachurées.'
				},
				{
					key: 'solution',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'oui : le tableau attendu montré malgré construire: oui (corrigé imprimé).'
				}
			]
		}
	],
	examples: [
		{
			title: 'Un tableau à construire',
			source: fence(
				'echiquier',
				'lignes: prix unitaire ; masse totale ; prix total',
				'colonnes: pommes',
				'cases: 3 €/kg ; 5 kg ; ?',
				'autres lignes: nombre de fruits ; durée',
				'autres colonnes: oranges ; total',
				'construire: oui'
			),
			explanation:
				'L’élève choisit trois grandeurs parmi cinq et un objet parmi trois, puis place 3 €/kg, 5 kg et ? dans les cases.'
		},
		{
			title: 'Griser ce qui ne sert pas',
			source: fence(
				'echiquier',
				'lignes: prix unitaire ; masse ; prix total',
				'colonnes: pommes ; poires',
				'cases: 3 €/kg | 4 €/kg ; 5 kg | 2 kg ; ? | ',
				'autres lignes: durée',
				'construire: oui',
				'griser: poires'
			),
			explanation:
				'« Léa achète 5 kg de pommes à 3 € le kg et 2 kg de poires à 4 € le kg. Quel est le prix des pommes ? » L’élève construit le tableau complet, puis grise la colonne des poires.'
		},
		{
			title: 'Un tableau en ligne, plusieurs colonnes',
			source: fence(
				'echiquier',
				'lignes: masse',
				'colonnes: livre ; trousse ; total',
				'cases: 450 g | 120 g | ?'
			),
			explanation: 'Sans construire: oui, le tableau est montré tout fait.'
		}
	],
	mistakes: [
		{
			title: 'Griser un en-tête qui n’est pas dans le tableau',
			source: fence(
				'echiquier',
				'lignes: masse',
				'colonnes: pommes ; poires',
				'cases: 5 kg | 2 kg',
				'griser: oranges'
			),
			message: 'ni une ligne ni une colonne du tableau',
			explanation: 'griser: nomme des en-têtes de lignes: ou de colonnes:.'
		},
		{
			title: 'Des cases qui ne tombent pas juste',
			source: fence('echiquier', 'lignes: masse ; prix', 'colonnes: pommes', 'cases: 5 kg'),
			message: '2 lignes attendues',
			explanation: 'Une ligne de cases par ligne du tableau, séparées par ;.'
		},
		{
			title: 'Un piège qui est déjà un en-tête',
			source: fence(
				'echiquier',
				'lignes: masse',
				'colonnes: pommes',
				'cases: 5 kg',
				'autres lignes: masse'
			),
			message: 'déjà une ligne du tableau',
			explanation: 'Les autres lignes sont celles qui ne servent pas.'
		}
	],
	tryIt: fence(
		'echiquier',
		'lignes: argent',
		'colonnes: avant achat ; après achat ; livre',
		'cases: 30 € | 12 € | ?',
		'autres colonnes: économies du frère',
		'construire: oui'
	)
};
