/**
 * Catalogue — bloc ```figure (figure de géométrie)
 *
 * Seul l'en-tête est décrit ici (`src/lib/ubumark/parser/figure-parser.ts`) ;
 * le langage du script a sa propre aide (`/aide-ecriture/geometrie`), sauf `deplacer(…)`,
 * propre au bloc (`src/lib/ubumark/utils/figure-moves.ts`) : il a son exemple ici.
 *
 * @module block-catalog/figure
 */
import { fence } from './fence';
import type { BlockCatalogEntry } from './types';

export const figureEntry: BlockCatalogEntry = {
	slug: 'figure',
	title: 'Figure de géométrie',
	fences: ['figure'],
	nodeType: 'figure',
	summary: 'Une figure construite par un petit script, dans une fenêtre que tu choisis.',
	intro:
		'Le bloc a deux parties. L’en-tête règle la fenêtre, la taille et le repère. Une ligne --- le sépare du script, qui construit la figure (points, segments, cercles…). La fenêtre est obligatoire.',
	settingGroups: [
		{
			settings: [
				{
					key: 'fenetre',
					values: 'xmin ; xmax ; ymin ; ymax (quatre nombres)',
					defaultValue: null,
					description:
						'La partie du plan qui est dessinée. Rapport hauteur/largeur entre 1/4 et 4, bornes de 10^6 au plus.'
				},
				{
					key: 'taille',
					values: 'petite | moyenne | grande',
					defaultValue: 'moyenne',
					description: 'Largeur de la figure, à l’écran comme sur la fiche PDF.'
				},
				{
					key: 'description',
					values: 'une phrase',
					defaultValue: 'aucune',
					description: 'Texte pour les élèves qui ne voient pas la figure.'
				},
				{
					key: 'axes',
					values: 'oui | non',
					defaultValue: 'non',
					description: 'Dessine les deux axes du repère.'
				},
				{
					key: 'grille',
					values: 'oui | non | un pas | deux pas (x ; y)',
					defaultValue: 'non',
					description: 'Quadrillage. oui = un pas de 1. Au plus 200 lignes par axe.'
				},
				{
					key: 'papier',
					values: 'quadrillé | pointé | triangulaire | hexagonal',
					defaultValue: 'quadrillé',
					description:
						'pointé : un point à chaque nœud de la grille, sans lignes ; il faut grille:. Les touchers et la correction sont ceux du quadrillage. triangulaire : des points à égale distance de leurs six voisins, une rangée sur deux décalée d’un demi-pas (hauteur d’une rangée : √3/2 du pas, à écrire sqrt(3)/2) ; hexagonal : les mêmes sans le centre de chaque hexagone. Un seul pas (grille: 1).'
				},
				{
					key: 'graduations',
					values: 'oui | non | un pas | deux pas (x ; y)',
					defaultValue: 'le pas de la grille, sinon 1',
					description: 'Graduations sur les axes. Il faut aussi axes: oui.'
				},
				{
					key: 'deplacable',
					values: 'oui | non',
					defaultValue: 'non',
					description:
						'oui : l’élève fait glisser points, textes et noms, et ce qui en dépend suit. Rien n’est noté ni gardé ; « Remettre la figure » la ramène au départ. Sur la fiche PDF, la figure reste fixe.'
				},
				{
					key: 'rendu',
					values: 'normal | croquis | mixte',
					defaultValue: 'normal',
					description:
						'croquis : traits tremblés, comme à main levée ; mixte : objets à main levée, repère net. Sur la fiche PDF, rendu normal.'
				}
			]
		}
	],
	examples: [
		{
			title: 'Un triangle dans sa fenêtre',
			source: fence(
				'figure',
				'fenetre: -1 ; 8 ; -1 ; 6',
				'taille: petite',
				'---',
				'A = point(0, 0)',
				'B = point(5, 0)',
				'C = point(0, 4)',
				'p = polygone(A, B, C)'
			),
			explanation: 'La fenêtre et le script suffisent ; la taille est facultative.'
		},
		{
			title: 'Un repère avec axes et grille',
			source: fence(
				'figure',
				'fenetre: -5 ; 5 ; -4 ; 4',
				'axes: oui',
				'grille: 1',
				'graduations: 1',
				'---',
				'A = point(2, 3)',
				'B = point(-3, 1)',
				's = segment(A, B)'
			),
			explanation: 'Le repère est tracé, avec un quadrillage de pas 1.'
		},
		{
			title: 'Une figure décrite pour tous',
			source: fence(
				'figure',
				'fenetre: -3 ; 3 ; -3 ; 3',
				'description: Un cercle de centre O et de rayon 2.',
				'---',
				'O = point(0, 0)',
				'c = cercle(O, 2)'
			),
			explanation: 'La description est lue à la place de la figure par un lecteur d’écran.'
		},
		{
			title: 'Une figure à manipuler',
			source: fence(
				'figure',
				'fenetre: -1 ; 7 ; -1 ; 5',
				'deplacable: oui',
				'---',
				'A = point(0, 0)',
				'B = point(5, 0)',
				'C = point(2, 4)',
				'p = polygone(A, B, C)',
				'm = mediatrice(A, B)'
			),
			explanation:
				'Fais glisser A, B ou C : la médiatrice de [AB] suit. La figure s’affiche dans une toile, à l’écran seulement.'
		},
		{
			title: 'Une pièce découpée qui va à sa place',
			source: fence(
				'figure',
				'fenetre: -1 ; 7 ; -2 ; 5',
				'taille: petite',
				'description: Le triangle qui dépasse en bas remonte combler l’encoche du haut : la figure devient un rectangle.',
				'---',
				'A = point(0, 0, visible=faux)',
				'D1 = point(2, 0, visible=faux)',
				'D2 = point(3, -1, visible=faux)',
				'D3 = point(4, 0, visible=faux)',
				'B = point(6, 0, visible=faux)',
				'C = point(6, 4, visible=faux)',
				'H3 = point(4, 4, visible=faux)',
				'H2 = point(3, 3, visible=faux)',
				'H1 = point(2, 4, visible=faux)',
				'E = point(0, 4, visible=faux)',
				'f = polygone(A, D1, D2, D3, B, C, H3, H2, H1, E)',
				'deplacer(D1, D2, D3, vers=(H1, H2, H3), couleur="orange", remplissage="orange")'
			),
			explanation:
				'deplacer(…, vers=(…)) : la pièce glisse, puis tourne si besoin, jusqu’à sa place ; le 1er sommet va sur le 1er, etc. Sa place de départ reste en tirets, et « Rejouer » relance le déplacement. Sur la fiche PDF, la pièce est dessinée à l’arrivée. Les deux pièces doivent être superposables sans retournement.'
		},
		{
			title: 'Deux pas différents',
			source: fence(
				'figure',
				'fenetre: 0 ; 10 ; 0 ; 6',
				'taille: grande',
				'axes: oui',
				'grille: 2 ; 1',
				'---',
				'M = point(4, 3)'
			),
			explanation: 'Un pas de 2 sur x et de 1 sur y ; les graduations suivent la grille.'
		}
	],
	mistakes: [
		{
			title: 'Fenêtre oubliée',
			source: fence('figure', 'taille: petite', '---', 'A = point(0, 0)'),
			message: 'Fenêtre manquante',
			explanation: 'Ajoute fenetre: xmin ; xmax ; ymin ; ymax dans l’en-tête.'
		},
		{
			title: 'deplacable: sans oui ni non',
			source: fence(
				'figure',
				'fenetre: -1 ; 5 ; -1 ; 5',
				'deplacable: vrai',
				'---',
				'A = point(1, 1)'
			),
			message: 'écrire oui ou non',
			explanation: 'deplacable: ne connaît que oui et non.'
		}
	],
	tryIt: fence(
		'figure',
		'fenetre: -1 ; 7 ; -1 ; 5',
		'taille: petite',
		'description: Triangle ABC.',
		'---',
		'A = point(0, 0)',
		'B = point(5, 0)',
		'C = point(2, 4)',
		'p = polygone(A, B, C)'
	),
	seeAlso: {
		href: '/aide-ecriture/geometrie',
		label: 'Le langage des figures, thème par thème'
	}
};
