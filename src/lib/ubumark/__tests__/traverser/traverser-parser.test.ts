/** Parseur du bloc ```traverser (chantier `peages`) */
import { describe, expect, it } from 'vitest';
import {
	avecGrainesTraverser,
	findGrillesATraverser,
	findTraverserBlocks,
	parseTraverserContent
} from '../../parser/traverser-parser';
import { expectedTraverserAnswer } from '../../utils/traverser-answer';
import { parseMarkdown } from '../../parser';
import { createRandomSource } from '#lib/utils/random.ts';

const lire = (...lignes: string[]) => parseTraverserContent(lignes.join('\n'));
const messages = (...lignes: string[]) =>
	lire(...lignes)
		.errors.map((e) => e.message)
		.join(' ; ');

describe('réglages lus', () => {
	it('défauts : +, −, ×, sans contrôle ni détour', () => {
		const { spec, errors } = lire('grille: 3 x 3', 'traverser: oui');
		expect(errors).toEqual([]);
		expect(spec?.reglages).toEqual({
			colonnes: 3,
			lignes: 3,
			operations: ['+', '-', '×'],
			controles: [],
			detour: false
		});
		expect(spec?.traverser).toBe(true);
	});

	it('tout écrit, accents et signes tolérés', () => {
		const attendu = {
			colonnes: 4,
			lignes: 3,
			operations: ['+', '-', '×', 'carré'],
			controles: ['comparaison', 'distance', 'multiple'],
			detour: true
		};
		expect(
			lire(
				'grille: 4 × 3',
				'opérations: +, −, ×, carré',
				'contrôles: comparaison, distance, multiple',
				'détour: oui'
			).spec?.reglages
		).toEqual(attendu);
		expect(
			lire(
				'grille: 4 x 3',
				'operations: + , - , * , CARRE',
				'controles: multiple, comparaison, distance',
				'detour: oui'
			).spec?.reglages
		).toEqual(attendu);
	});

	it('« aucun » contrôle', () => {
		expect(lire('grille: 3 x 3', 'contrôles: aucun').spec?.reglages.controles).toEqual([]);
	});

	it('même texte, même grille ; `case:` n’y change rien ; `graine:` la choisit', () => {
		const a = lire('grille: 3 x 3', 'traverser: oui').spec;
		expect(lire('grille: 3 x 3', 'traverser: oui').spec).toEqual(a);
		expect(lire('case: 0', 'grille: 3 x 3', 'traverser: oui').spec).toEqual(a);
		expect(lire('graine: 5', 'grille: 3 x 3', 'traverser: oui').spec).not.toEqual(a);
	});
});

describe('graine figée', () => {
	it('la graine 7 donne toujours cette grille (une série imprimée ne change pas)', () => {
		const spec = lire(
			'grille: 3 x 3',
			'opérations: +, −, ×, carré',
			'contrôles: comparaison, distance',
			'graine: 7'
		).spec!;
		expect(expectedTraverserAnswer(spec)).toMatchInlineSnapshot(
			`"{"colonnes":3,"depart":4,"cible":14,"cases":["*-3","+9","*-1","^2","|2|7","+6","|2|8","+6","-1"],"chemin":"1,1 1,2 2,2 2,1 3,1 3,2 3,3"}"`
		);
	});

	it('la graine 12 en 4 x 4, tous les réglages', () => {
		const spec = lire(
			'grille: 4 x 4',
			'opérations: +, −, ×, carré',
			'contrôles: comparaison, distance, multiple',
			'détour: oui',
			'graine: 12'
		).spec!;
		expect(expectedTraverserAnswer(spec)).toMatchInlineSnapshot(
			`"{"colonnes":4,"depart":2,"cible":24,"cases":["*-2","+7","+2","-4","<-4","+3","<=6","*-1","|0|7","+6","+2","+2","^2","-7","-3","+9"],"chemin":"1,1 1,2 1,3 2,3 2,4 3,4 3,3 3,2 3,1 4,1 4,2 4,3 4,4"}"`
		);
	});
});

describe('refus, en français', () => {
	it.each([
		[['traverser: oui'], /il manque la ligne grille/],
		[['grille: 3'], /écris colonnes x lignes/],
		[['grille: 5 x 3'], /de 2 à 4 colonnes et de 2 à 4 lignes/],
		[['grille: 1 x 3'], /de 2 à 4 colonnes/],
		[['grille: 3 x 3', 'opérations: +, racine'], /opération « racine » inconnue/],
		[['grille: 3 x 3', 'opérations:'], /il manque un mot dans la liste/],
		[['grille: 3 x 3', 'opérations: +, +'], /« \+ » écrite deux fois/],
		[['grille: 3 x 3', 'opérations: ×, carré'], /il faut \+ ou −/],
		[['grille: 3 x 3', 'contrôles: premier'], /contrôle « premier » inconnu/],
		[['grille: 3 x 3', 'contrôles: aucun, multiple'], /« aucun » ne va avec rien d’autre/],
		[['grille: 2 x 2', 'contrôles: multiple'], /grille trop petite pour des contrôles/],
		[['grille: 2 x 2', 'détour: oui'], /grille trop petite pour un détour/],
		[
			['grille: 4 x 2', 'détour: oui', 'contrôles: multiple'],
			/détour et contrôles ensemble : au moins 3 colonnes et 3 lignes/
		],
		[
			['grille: 4 x 3', 'opérations: +, carré'],
			/Ligne 2 : carré dans une grande grille : ajoute des contrôles/
		],
		[['grille: 3 x 3', 'détour: peut-être'], /choisis oui ou non/],
		[['grille: 3 x 3', 'traverser: oui', 'solution: oui'], /ne va pas avec traverser: oui/],
		[['grille: 3 x 3', 'case: 0'], /case: seulement avec traverser: oui/],
		[['grille: 3 x 3', 'grille: 3 x 3'], /déjà donnée ligne 1/],
		[['grille: 3 x 3', 'constructor: oui'], /clé « constructor » inconnue/],
		[['grille: 3 x 3', 'graine: -1'], /un nombre entier/],
		[['trois par trois'], /non comprise/]
	])('%j', (lignes, message) => {
		expect(lire(...lignes).spec).toBeNull();
		expect(messages(...lignes)).toMatch(message);
	});
});

describe('repérage et graines', () => {
	const BLOC = '```traverser\ngrille: 3 x 3\ntraverser: oui\n```';

	it('bloc du document lu comme nœud, avec sa suite', () => {
		const ast = parseMarkdown(`Avant.\n\n${BLOC}\n\nAprès.`);
		expect(ast.children.map((n) => n.type)).toEqual(['paragraph', 'traverser', 'paragraph']);
	});

	it('bloc non fermé : en erreur, la suite est gardée', () => {
		const ast = parseMarkdown('```traverser\ngrille: 3 x 3\n\nAprès.');
		const bloc = ast.children[0];
		expect(bloc.type === 'traverser' && bloc.errors[0].message).toMatch(/bloc non fermé/);
		expect(ast.children).toHaveLength(2);
	});

	it('seuls les blocs `traverser: oui` sont des questions ; en retrait : signalés', () => {
		expect(findTraverserBlocks('```traverser\ngrille: 3 x 3\n```'.split('\n'))).toHaveLength(1);
		expect(findGrillesATraverser('```traverser\ngrille: 3 x 3\n```')).toHaveLength(0);
		expect(findGrillesATraverser(BLOC)[0]).toMatchObject({ closed: true, nested: false });
		expect(findGrillesATraverser(BLOC.replace(/^/gm, '  '))[0].nested).toBe(true);
	});

	it('une graine par question, jamais remplacée', () => {
		const pose = avecGrainesTraverser(`${BLOC}\n\n${BLOC}`, createRandomSource(3));
		const graines = [...pose.matchAll(/^graine: (\d+)$/gm)].map((m) => m[1]);
		expect(new Set(graines).size).toBe(2);
		expect(avecGrainesTraverser(pose, createRandomSource(9))).toBe(pose);
		const affichage = '```traverser\ngrille: 3 x 3\n```';
		expect(avecGrainesTraverser(affichage, createRandomSource(3))).toBe(affichage);
	});
});
