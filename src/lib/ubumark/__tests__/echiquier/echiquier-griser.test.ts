/**
 * Échiquier — griser les lignes et colonnes inutiles (outil n° 67, PR 2 « griser », chantier
 * `outil-echiquier` ; 6N5-15)
 *
 * `griser: poires` (ou `griser: masse ; sac`) : l'élève construit le tableau complet, puis
 * grise les lignes et colonnes qui ne servent pas. Juste si le tableau est le bon ET le
 * grisage celui de l'auteur ; tableau faux : le message de la PR 1, le grisage n'est pas jugé.
 */

import { describe, it, expect } from 'vitest';
import {
	echiquierAnswerVerdict,
	ecrireTableau,
	expectedEchiquierAnswer,
	lireReponseEchiquier,
	type TableauEchiquier
} from '../../utils/echiquier-answer';
import { parseEchiquierContent } from '../../parser/echiquier-parser';
import { parseMarkdown } from '../../parser/markdown-parser';
import { generateTypst } from '../../generators/typst-generator';

const POIRES = [
	'lignes: prix unitaire ; masse ; prix total',
	'colonnes: pommes ; poires',
	'cases: 3 €/kg | 4 €/kg ; 5 kg | 2 kg ; ? | ',
	'autres lignes: durée',
	'construire: oui',
	'griser: poires'
];

const SAC = [
	'lignes: argent ; masse',
	'colonnes: avant ; après ; livre ; sac',
	'cases: 30 € | 12 € | ? | ; | | | 2 kg',
	'construire: oui',
	'griser: masse ; sac'
];

const erreurs = (...body: string[]) =>
	parseEchiquierContent(body.join('\n')).errors.map((e) => e.message);

const specDe = (body: string[]) => parseEchiquierContent(body.join('\n')).spec!;

describe('parseur — griser:', () => {
	it('sépare les lignes et les colonnes à griser', () => {
		const spec = specDe(SAC);
		expect(spec.griser).toBe(true);
		expect(spec.lignesGrises).toEqual(['masse']);
		expect(spec.colonnesGrises).toEqual(['sac']);
	});

	it('sans griser: rien à griser', () => {
		const spec = specDe(POIRES.slice(0, -1));
		expect(spec.griser).toBe(false);
		expect(spec.lignesGrises).toEqual([]);
		expect(spec.colonnesGrises).toEqual([]);
	});

	it('majuscules et espaces ignorés, nom de l’auteur gardé', () => {
		const spec = specDe([...POIRES.slice(0, -1), 'griser:  Poires ']);
		expect(spec.colonnesGrises).toEqual(['poires']);
	});

	it('refus : en-tête absent du tableau', () => {
		expect(erreurs(...POIRES.slice(0, -1), 'griser: oranges').join(' ')).toMatch(
			/« oranges » n'est ni une ligne ni une colonne du tableau/
		);
	});

	it('refus : en-tête à la fois ligne et colonne', () => {
		expect(
			erreurs(
				'lignes: masse ; total',
				'colonnes: pommes ; total',
				'cases: 1 | 2 ; 3 | 4',
				'griser: total'
			).join(' ')
		).toMatch(/« total » est à la fois une ligne et une colonne/);
	});

	it('refus : toutes les colonnes, ou toutes les lignes', () => {
		expect(erreurs(...POIRES.slice(0, -1), 'griser: pommes ; poires').join(' ')).toMatch(
			/toutes les colonnes/
		);
		expect(
			erreurs(...POIRES.slice(0, -1), 'griser: prix unitaire ; masse ; prix total').join(' ')
		).toMatch(/toutes les lignes/);
	});

	it('énoncé masqué : `griser: ?` dit le geste sans dire quoi griser', () => {
		const node = parseEchiquierContent(
			[
				'choix lignes: masse ; prix',
				'choix colonnes: pommes ; poires',
				'données: 2 kg ; ?',
				'construire: oui',
				'griser: ?'
			].join('\n')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.griser).toBe(true);
		expect(node.spec?.lignesGrises).toEqual([]);
		expect(node.spec?.colonnesGrises).toEqual([]);
	});

	it('refus : des noms à griser dans un énoncé masqué', () => {
		expect(
			erreurs(
				'choix lignes: masse ; prix',
				'choix colonnes: pommes ; poires',
				'données: 2 kg ; ?',
				'construire: oui',
				'griser: poires'
			).join(' ')
		).toMatch(/griser: \? seulement/);
	});

	it('refus : `griser: ?` hors d’un énoncé masqué', () => {
		expect(erreurs(...POIRES.slice(0, -1), 'griser: ?').join(' ')).toMatch(
			/« \? » n'est ni une ligne ni une colonne/
		);
	});
});

describe('réponse — lignes et colonnes grisées', () => {
	it('attendue : les rangs grisés du tableau de l’auteur', () => {
		const attendu = lireReponseEchiquier(expectedEchiquierAnswer(specDe(SAC)))!;
		expect(attendu.lignesGrises).toEqual([1]);
		expect(attendu.colonnesGrises).toEqual([3]);
	});

	it('sans griser: la réponse attendue reste celle de la PR 1', () => {
		expect(expectedEchiquierAnswer(specDe(POIRES.slice(0, -1)))).not.toMatch(/Grises/);
	});

	it('rangs hors du tableau ou en double : écartés à la lecture', () => {
		const lu = lireReponseEchiquier(
			JSON.stringify({
				lignes: ['a'],
				colonnes: ['b', 'c'],
				cases: [['', '']],
				lignesGrises: [0, 0, 4],
				colonnesGrises: [1, -1, 'x']
			})
		)!;
		expect(lu.lignesGrises).toEqual([0]);
		expect(lu.colonnesGrises).toEqual([1]);
	});
});

describe('juge — griser', () => {
	const ATTENDU = expectedEchiquierAnswer(specDe(POIRES));
	/** Le tableau juste, colonnes dans l'ordre poires, pommes (ordre indifférent) */
	const juste = (grises: Partial<TableauEchiquier>): string =>
		ecrireTableau({
			lignes: ['masse', 'prix total', 'prix unitaire'],
			colonnes: ['poires', 'pommes'],
			cases: [
				['2 kg', '5 kg'],
				['', '?'],
				['4 €/kg', '3 €/kg']
			],
			...grises
		});

	it('tableau juste, la bonne colonne grisée : juste', () => {
		expect(echiquierAnswerVerdict(juste({ colonnesGrises: [0] }), ATTENDU).juste).toBe(true);
	});

	it('rien de grisé : faux, la colonne nommée', () => {
		const v = echiquierAnswerVerdict(juste({}), ATTENDU);
		expect(v.juste).toBe(false);
		expect(v.message).toBe(
			'Ton tableau est juste, mais la colonne « poires » ne sert pas : grise-la.'
		);
		expect(v.colonnesGrisFausses).toEqual([0]);
	});

	it('une colonne utile grisée en plus : faux, « sert »', () => {
		const v = echiquierAnswerVerdict(juste({ colonnesGrises: [0, 1] }), ATTENDU);
		expect(v.juste).toBe(false);
		expect(v.message).toBe(
			'Ton tableau est juste, mais la colonne « pommes » sert : ne la grise pas.'
		);
		expect(v.colonnesGrisFausses).toEqual([1]);
	});

	it('une ligne grisée à tort et la colonne oubliée : les deux phrases', () => {
		const v = echiquierAnswerVerdict(juste({ lignesGrises: [0] }), ATTENDU);
		expect(v.message).toBe(
			'Ton tableau est juste, mais la colonne « poires » ne sert pas : grise-la. La ligne « masse » sert : ne la grise pas.'
		);
		expect(v.lignesGrisFausses).toEqual([0]);
		expect(v.colonnesGrisFausses).toEqual([0]);
	});

	it('plusieurs à griser : pluriel', () => {
		const attendu = expectedEchiquierAnswer(specDe(SAC));
		const v = echiquierAnswerVerdict(
			ecrireTableau({
				lignes: ['argent', 'masse'],
				colonnes: ['avant', 'après', 'livre', 'sac'],
				cases: [
					['30 €', '12 €', '?', ''],
					['', '', '', '2 kg']
				]
			}),
			attendu
		);
		expect(v.message).toBe(
			'Ton tableau est juste, mais la ligne « masse » ne sert pas : grise-la. La colonne « sac » ne sert pas : grise-la.'
		);
	});

	it('tableau faux : le message de la PR 1, le grisage n’est pas jugé', () => {
		const v = echiquierAnswerVerdict(
			ecrireTableau({
				lignes: ['masse', 'prix total', 'durée'],
				colonnes: ['poires', 'pommes'],
				cases: [
					['2 kg', '5 kg'],
					['', '?'],
					['', '']
				],
				colonnesGrises: [0]
			}),
			ATTENDU
		);
		expect(v.juste).toBe(false);
		expect(v.message).toMatch(/« durée » ne sert pas/);
		expect(v.colonnesGrisFausses).toEqual([]);
	});

	it('sans griser: chez l’auteur, un grisage de l’élève est ignoré', () => {
		const attendu = expectedEchiquierAnswer(specDe(POIRES.slice(0, -1)));
		expect(echiquierAnswerVerdict(juste({ colonnesGrises: [1] }), attendu).juste).toBe(true);
	});
});

describe('Typst — griser', () => {
	const typst = (...body: string[]) =>
		generateTypst(parseMarkdown(['```echiquier', ...body, '```'].join('\n')));

	it('à construire : la consigne de hachurer sous les listes', () => {
		expect(typst(...POIRES)).toContain(
			'Puis hachure les lignes et les colonnes qui ne servent pas.'
		);
		expect(typst(...POIRES.slice(0, -1))).not.toContain('hachure');
	});

	it('tableau montré : lignes et colonnes à griser hachurées', () => {
		const sortie = typst(...SAC.filter((l) => !l.startsWith('construire')));
		expect(sortie).toContain('tiling(');
		// 2 lignes × 4 colonnes : la ligne masse (en-tête + 4 cases) et la colonne sac
		// (en-tête + 1 case hors de la ligne masse) hachurées
		expect(sortie.match(/fill: hachure/g)?.length).toBe(7);
	});
});
