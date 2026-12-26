/**
 * Catalogue — bloc ```operation (opération posée)
 *
 * Réglages : `src/lib/ubumark/parser/operation-parser.ts`.
 *
 * @module block-catalog/operation
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const operationEntry: BlockCatalogEntry = {
	slug: 'operation',
	title: 'Opération posée',
	fences: ['operation'],
	nodeType: 'operation',
	summary: 'Addition, soustraction, multiplication ou division posée en colonnes ou en potence.',
	intro:
		'Le bloc pose l’opération comme au cahier. Par défaut, c’est une grille à remplir : l’élève écrit le résultat et les retenues. Avec « cases: aucune », l’opération est déjà résolue, pour un exemple ou une correction. Avec « cases: termes », seuls les nombres sont posés, bien ou mal alignés (« alignement: »), pour un QCM « Quelle opération est bien posée ? ». Avec « placer: oui », l’élève place lui-même les nombres avant de calculer. On n’écrit jamais le résultat : seul le calcul est donné.',
	settingGroups: [
		{
			title: 'Réglages communs',
			settings: [
				{
					key: 'calcul',
					values:
						'2 ou 3 nombres pour une addition, 2 nombres sinon, avec +, − (ou -), × (ou x, *) ou ÷ (ou :, /)',
					defaultValue: null,
					description:
						'Le calcul à poser. Virgule ou point, espaces de milliers acceptés, un seul signe par calcul. 10 chiffres avant la virgule et 3 après au plus.'
				},
				{
					key: 'cases',
					values: 'résultat | aucune | termes',
					defaultValue: 'résultat',
					description:
						'Résultat : grille à remplir. Aucune : opération résolue, tout est écrit. Termes : les nombres posés seuls, sans résultat ni retenues (addition, soustraction), pour un QCM « Quelle opération est bien posée ? ».'
				},
				{
					key: 'retenues',
					values: 'oui | non',
					defaultValue: 'oui',
					description:
						'À remplir : cases de retenue. Résolue : retenues écrites. Refusé pour une division.'
				}
			]
		},
		{
			title: 'Soustraction',
			settings: [
				{
					key: 'méthode',
					values: 'compensation | cassage',
					defaultValue: 'compensation',
					description:
						'Compensation : on ajoute 1 en haut et en bas. Cassage : on casse une dizaine du chiffre voisin. Refusé hors soustraction.'
				}
			]
		},
		{
			title: 'Nombres à placer',
			settings: [
				{
					key: 'placer',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'Addition ou soustraction à remplir seulement. Les nombres arrivent collés à gauche (à droite s’ils seraient déjà bien placés) ; l’élève décale chaque ligne avec ◀ ▶, puis calcule et pose la virgule du résultat. Juste si les nombres sont bien placés et le résultat juste. Des nombres de même forme (45 + 37) arrivent bien placés : le bloc ne le refuse pas. PDF : le calcul en ligne au-dessus d’un quadrillage vide.'
				}
			]
		},
		{
			title: 'Opération mal posée (QCM)',
			settings: [
				{
					key: 'alignement',
					values: 'gauche | droite',
					defaultValue: 'bien posée',
					description:
						'Avec « cases: termes » seulement. Gauche : chaque nombre commence à la première colonne. Droite : chaque nombre finit à la dernière, virgule ignorée (refusé avec des entiers : ils seraient bien posés).'
				}
			]
		},
		{
			title: 'Division',
			settings: [
				{
					key: 'étapes',
					values: 'soustractions | restes',
					defaultValue: 'soustractions',
					description:
						'Soustractions : on écrit chaque produit à soustraire. Restes : on n’écrit que les restes. Refusé hors division.'
				},
				{
					key: 'quotient',
					values: 'entier | décimal',
					defaultValue: 'entier (décimal si le dividende est décimal)',
					description:
						'Entier : division euclidienne, avec quotient et reste. Décimal : quotient décimal exact, au millième au plus. Diviseur entier de 1 ou 2 chiffres, dividende de 6 chiffres au plus.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Addition décimale à remplir',
			source: fence('operation', 'calcul: 45,6 + 7,85'),
			explanation: 'La forme par défaut : l’élève remplit les cases du résultat et des retenues.'
		},
		{
			title: 'Addition résolue avec retenues',
			source: fence('operation', 'calcul: 245 + 437 + 18', 'cases: aucune'),
			explanation: 'Trois termes au plus ; tout est écrit, retenues comprises.'
		},
		{
			title: 'Soustraction par compensation',
			source: fence('operation', 'calcul: 503 − 278', 'méthode: compensation', 'cases: aucune'),
			explanation: 'On ajoute 10 en haut et en bas pour ne plus avoir à emprunter.'
		},
		{
			title: 'Soustraction par cassage',
			source: fence('operation', 'calcul: 503 - 278', 'méthode: cassage', 'cases: aucune'),
			explanation: 'On casse une centaine en dizaines, puis une dizaine en unités.'
		},
		{
			title: 'Addition mal posée, pour un QCM',
			source: fence('operation', 'calcul: 125,4 + 3,75', 'cases: termes', 'alignement: gauche'),
			explanation:
				'Les nombres seuls, calés à gauche : une mauvaise réponse de « Quelle addition est bien posée ? ». Dans un bloc ````choix, une grille par choix : sans alignement (la bonne), gauche, droite. Pour trois grilles différentes : autant de chiffres au total, mais pas autant avant la virgule ni autant après (125,4 et 3,75). Sinon gauche ou droite redonne la bonne grille : le bloc ne le refuse pas.'
		},
		{
			title: 'Addition dont l’élève place les nombres',
			source: fence('operation', 'calcul: 1245 + 87', 'placer: oui'),
			explanation:
				'87 arrive collé sous le 12 de 1 245 : deux appuis sur ▶ pour le poser unités sous unités, puis l’élève calcule 1 332.'
		},
		{
			title: 'Multiplication',
			source: fence('operation', 'calcul: 346 × 27'),
			explanation: 'Le facteur qui a le plus de chiffres est posé en haut.'
		},
		{
			title: 'Division euclidienne',
			source: fence('operation', 'calcul: 875 ÷ 6', 'cases: aucune'),
			explanation: 'Division en potence, avec quotient et reste.'
		},
		{
			title: 'Division décimale',
			source: fence('operation', 'calcul: 785 ÷ 4', 'quotient: décimal', 'cases: aucune'),
			explanation: 'Le quotient 196,25 s’arrête de lui-même : on ajoute des zéros au dividende.'
		},
		{
			title: 'Division avec seulement les restes',
			source: fence('operation', 'calcul: 875 ÷ 6', 'étapes: restes', 'cases: aucune'),
			explanation: 'Les produits à soustraire ne sont pas écrits, seulement les restes.'
		}
	],
	mistakes: [
		{
			title: 'Quotient décimal qui ne s’arrête pas',
			source: fence('operation', 'calcul: 10 ÷ 3', 'quotient: décimal'),
			message: 'le quotient ne s’arrête pas au millième',
			explanation:
				'10 ÷ 3 n’a pas de quotient décimal exact. Choisir une division qui tombe juste (785 ÷ 4) ou garder le quotient entier.'
		},
		{
			title: 'Alignement sur une opération à calculer',
			source: fence('operation', 'calcul: 125,4 + 3,75', 'alignement: gauche'),
			message: 'alignement: seulement avec cases: termes',
			explanation:
				'Une opération mal posée ne se calcule pas : ajouter « cases: termes » (les nombres seuls).'
		},
		{
			title: 'Nombres à placer dans une opération résolue',
			source: fence('operation', 'calcul: 1245 + 87', 'cases: aucune', 'placer: oui'),
			message: 'placer: seulement avec des cases à remplir',
			explanation:
				'L’élève place les nombres d’une opération qu’il calcule : retirer « cases: aucune ».'
		},
		{
			title: 'Méthode sur une division',
			source: fence('operation', 'calcul: 875 ÷ 6', 'méthode: cassage'),
			message: 'méthode: seulement pour une soustraction',
			explanation: 'Cette ligne n’existe que pour la soustraction : retire-la.'
		}
	],
	tryIt: fence('operation', 'calcul: 52,4 + 8,75', 'cases: résultat', 'retenues: oui')
};
