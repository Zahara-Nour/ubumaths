/**
 * La figure dans une ligne (registre-reference, étape C, PR C7b).
 *
 * Un module sans écran, à côté de la mémoire (`object-memory/figure-line.ts`),
 * conduit la part d'une ligne qui parle de la figure : construction nommée,
 * construction ou nom tapés seuls, mesure, refus d'un point cité dans un calcul.
 * `calcul.ts` garde l'habillage (« ≈ », « Garder », étapes retirées).
 *
 * Phase 0 validée par David le 2026-12-03 (C7-N1, C7-N3, C7-L1, C7-L3, C7-L4,
 * C7-E1, C7-E2) ; Q-C7-1 (a) : dans une commande, une mesure vaut sa valeur, un
 * angle seulement approché y est refusé.
 *
 * ⚠️ La table « identique » a été relevée sur le code d'avant C7b (`origin/main`,
 * 38d6d1ecaf), puis rejouée telle quelle.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import type { Provenance } from '../parse';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import {
	APPROXIMATE_IN_COMMAND,
	constructionAnswer,
	figureAnswer,
	measuredArgument,
	measuredLine,
	storeCurve,
	storePoint,
	type FigureDesk
} from '#lib/object-memory/figure-line.ts';

/** Le décor « figure » de la phase 0. */
const SETUP = [
	'A = (0;0)',
	'B = (4;0)',
	'C = (4;3)',
	'E = (1;2)',
	'a = 2',
	'f(x) = x^2',
	'd = (AB)',
	'I = milieu(A, C)',
	'c : y = 2x+1',
	'k = cercle(A, 2)'
];

function fresh(): CalcSession {
	const session: CalcSession = {
		atelier: new Atelier(),
		engine: new WebReplEngine(),
		seed: () => 1
	};
	for (const step of SETUP) runInput(session, step);
	return session;
}

/** Tout ce que la ligne rend à l'élève : texte, LaTeX, « Garder », étapes, objet rangé. */
function shown(r: CalcResult, s: CalcSession): string {
	if (r.kind === 'refus') return `REFUS: ${r.message}`;
	if (r.kind === 'definition') {
		const o = s.atelier.get(r.name);
		return `DEF ${r.name} ${o?.kind} «${o?.definition}» ${o?.status}${o?.message ? ' ' + o.message : ''}${r.note ? ' NOTE ' + r.note : ''}`;
	}
	if (r.kind === 'calcul') {
		return `CALC ${r.input} → ${r.output} | ${r.latex ?? '-'}${r.measure ? ' | M:' + r.measure.definition + '/' + r.measure.provenance : ''}${r.construction ? ' | K:' + r.construction.kind + ':' + r.construction.definition + '/' + r.construction.provenance : ''}${r.steps ? ' | steps' : ''}${r.note ? ' NOTE ' + r.note : ''}`;
	}
	if (r.kind === 'commande') {
		return `CMD ${r.input} → ${r.output} | ${r.latex ?? '-'}${r.steps ? ' | steps ' + r.steps.length : ''}`;
	}
	return r.kind;
}

function answer(line: string, provenance: Provenance = 'text'): string {
	const session = fresh();
	return shown(runInput(session, line, provenance), session);
}

/** La réponse d'une commande : son texte, ou « REFUS: … ». */
function command(line: string): string {
	const result = runInput(fresh(), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande') throw new Error(`reçu ${result.kind}`);
	return result.output;
}

const IDENTICAL: readonly (readonly [Provenance, string, string])[] = [
	['text', 'AC', 'CALC AC → 5 | 5 | M:AC/text'],
	['text', '2AE + 1', 'CALC 2AE + 1 → 1+2sqrt(5) | 1 + 2 \\sqrt{5} | M:2AE + 1/text'],
	['text', 'AE^2', 'CALC AE^2 → 5 | 5 | M:AE^2/text'],
	['text', 'AC + a', 'CALC AC + a → 7 | 7 | M:AC + a/text'],
	['text', 'f(AC)', 'CALC f(AC) → 25 | 25 | M:f(AC)/text'],
	['text', 'AC = 5', 'CALC AC = 5 → vrai | \\text{vrai} | M:AC = 5/text'],
	['text', 'AC > 3', 'CALC AC > 3 → vrai | \\text{vrai} | M:AC > 3/text'],
	['text', 'sqrt(AC)', 'CALC sqrt(AC) → sqrt(5) | \\sqrt{5} | M:sqrt(AC)/text'],
	['text', 'AC/AE', 'CALC AC/AE → sqrt(5) | \\sqrt{5} | M:AC/AE/text'],
	['text', 'AC m', 'CALC AC m → 5 m | 5~\\mathrm{m} | M:AC m/text'],
	['text', 'distance(A, C)', 'CALC distance(A, C) → 5 | 5 | M:distance(A, C)/text'],
	['text', 'distance(E ; (AB))', 'CALC distance(E ; (AB)) → 2 | 2 | M:distance(E ; (AB))/text'],
	['text', 'distance(E, d)', 'CALC distance(E, d) → 2 | 2 | M:distance(E, d)/text'],
	['text', 'aire(A, B, C)', 'CALC aire(A, B, C) → 6 | 6 | M:aire(A, B, C)/text'],
	['text', 'périmètre(A, B, C)', 'CALC périmètre(A, B, C) → 12 | 12 | M:périmètre(A, B, C)/text'],
	['text', 'angle(A, B, C)', 'CALC angle(A, B, C) → 90° | 90{}^{\\circ} | M:angle(A, B, C)/text'],
	[
		'text',
		'angle(B, A, E)',
		'CALC angle(B, A, E) → ≈ 63,4349° | \\approx 63{,}4349{}^{\\circ} | M:angle(B, A, E)/text'
	],
	[
		'text',
		'2angle(B, A, E)',
		'CALC 2angle(B, A, E) → ≈ 126,8699° | \\approx 126{,}8699{}^{\\circ} | M:2angle(B, A, E)/text'
	],
	['text', 'A', 'CALC A → A(0 ; 0) | A\\left(0;0\\right)'],
	['text', 'I', 'CALC I → I(2 ; 3/2) | I\\left(2;\\dfrac{3}{2}\\right)'],
	['text', 'd', 'CALC d → d : y=0 | d : y = 0'],
	['text', 'c', 'CALC c → c : y = 2x+1 | c : y = 2 x + 1'],
	['text', 'k', 'CALC k → k : x^2+y^2=4 | k : x^2 + y^2 = 4'],
	['text', '(AB)', 'CALC (AB) → (AB) : y=0 | (AB) : y = 0 | K:curve:(AB)/text'],
	[
		'text',
		'[AB]',
		'CALC [AB] → [AB] : segment de longueur 4 | [AB] : \\text{segment de longueur } 4 | K:curve:[AB]/text'
	],
	[
		'text',
		'[AB)',
		'CALC [AB) → [AB) : demi-droite portée par y=0 | [AB) : \\text{demi-droite portée par } y = 0 | K:curve:[AB)/text'
	],
	[
		'text',
		'milieu(A, B)',
		'CALC milieu(A, B) → (2 ; 0) | \\left(2;0\\right) | K:point:milieu(A, B)/text'
	],
	[
		'text',
		'cercle(A, 2)',
		'CALC cercle(A, 2) → cercle(A, 2) : x^2+y^2=4 | \\operatorname{cercle}\\left(A,\\,2\\right) : x^2 + y^2 = 4 | K:curve:cercle(A, 2)/text'
	],
	[
		'text',
		'intersection(d, c)',
		'CALC intersection(d, c) → (-1/2 ; 0) | \\left(-\\dfrac{1}{2};0\\right) | K:point:intersection(d, c)/text'
	],
	[
		'text',
		'droite(A, C)',
		'CALC droite(A, C) → droite(A, C) : y=(3/4)x | \\operatorname{droite}\\left(A,\\,C\\right) : y = \\dfrac{3}{4} x | K:curve:droite(A, C)/text'
	],
	[
		'text',
		'intersection(k, c)',
		'REFUS: k et c se coupent en deux points : écris intersection(k, c, 1) ou intersection(k, c, 2).'
	],
	['text', 'A + 1', 'REFUS: On ne calcule pas encore avec des points.'],
	['text', '2A', 'REFUS: On ne calcule pas encore avec des points.'],
	['text', 'f(A)', 'REFUS: On ne calcule pas encore avec des points.'],
	['text', 'AZ', 'REFUS: On ne calcule pas encore avec des points.'],
	['text', 'd + 1', 'REFUS: On ne calcule pas avec une courbe.'],
	['text', 'distance(A, Z)', 'REFUS: « Z » n’est pas encore défini.'],
	['text', 'aire(A, B)', 'REFUS: aire demande au moins trois points.'],
	['text', 'aire(A, C, B, E)', 'REFUS: Le polygone ACBE est croisé : ses côtés se coupent.'],
	['text', 'mediatrice(A, B)', 'REFUS: « mediatrice » ne se construit pas encore.'],
	['text', 'A(1 ; 2)', 'REFUS: Pour définir un point, écris A = (1 ; 2).'],
	['text', '(1 ; 2)', 'REFUS: Pour définir un point, nomme-le : D = (1 ; 2).'],
	['text', '(ab)', 'REFUS: « a » n’est pas un point.'],
	[
		'text',
		'(aA)',
		'REFUS: (aA) : « A » est un point et « a » une valeur — ce n’est ni une droite, ni un produit.'
	],
	['text', '(AZ)', 'REFUS: « Z » n’est pas encore défini.'],
	[
		'text',
		'2milieu(A, B)',
		'REFUS: « milieu » construit un objet de la figure : écris-le seul, ou nomme-le (I = milieu(A, B)).'
	],
	[
		'text',
		'distance(A, milieu(B, C))',
		'CALC distance(A, milieu(B, C)) → sqrt(73)/2 | \\dfrac{\\sqrt{73}}{2} | M:distance(A, milieu(B, C))/text'
	],
	[
		'text',
		'médiane(A)',
		'REFUS: MEDIANE est une fonction de la grille (onglet Données). Pour une liste, tape .stats L.'
	],
	['text', 's = AC', 'DEF s value «AC» ok'],
	['text', 'g(x) = AC x', 'DEF g function «AC x» ok'],
	['text', 'u(n) = AC n', 'DEF u sequence «AC n» ok'],
	['text', 'P = (AC ; 0)', 'DEF P point «(AC ; 0)» ok'],
	['text', 'J = milieu(A, B)', 'DEF J point «milieu(A, B)» ok'],
	['text', 'm = (AC)', 'DEF m curve «(AC)» ok'],
	['text', 'A = milieu(B, C)', 'DEF A point «milieu(B, C)» ok'],
	['text', 'I = 5', 'REFUS: « I » est déjà un point.'],
	['text', 'd = 3', 'REFUS: « d » est déjà une courbe.'],
	[
		'text',
		'm2 = milieu(A, B)',
		"REFUS: « m2 » n'est pas un nom valide : une lettre, éventuellement suivie d'un indice (a, f, L, u_1)."
	],
	['text', 'A = milieu(A, B)', 'REFUS: « A » ne peut pas se construire à partir de lui-même.'],
	['text', 'B = milieu(A, I)', 'DEF B point «milieu(A, I)» ok'],
	['text', 'd : y = 3x - 2', 'DEF d curve «y = 3x - 2» ok'],
	['text', 'c : y = x^2', 'DEF c curve «y = x^2» ok'],
	['text', 'a : y = 2x', 'REFUS: « a » est déjà une valeur.'],
	[
		'text',
		'y = 2x',
		'REFUS: Pour une fonction, écris g(x) = 2x ; pour une droite, nomme-la : D : y = 2x.'
	],
	['text', 'x : 2 = 4', 'CALC x : 2 = 4 → false | \\text{faux}'],
	[
		'text',
		'A = (1 ; 2 ; 3)',
		'REFUS: Un point du plan a deux coordonnées. Pour créer une liste, écris les valeurs sans parenthèses : A = 1 ; 2 ; 3'
	],
	[
		'text',
		'A = (AB ; 0)',
		'REFUS: « A » ne peut pas se mesurer à partir de lui-même : une coordonnée de A cite A.'
	],
	['text', 'Q = (1 ; 2) sur [0;1]', 'REFUS: Seule une fonction se définit sur un intervalle.'],
	['text', 'd : y = 2x sur [0;1]', 'REFUS: Seule une fonction se définit sur un intervalle.'],
	[
		'text',
		'n = intersection(k, c)',
		"REFUS: « n » est réservé : c'est le nom d'une variable ou d'une constante. Choisis une autre lettre."
	],
	[
		'text',
		'W = (1 m ; 2)',
		"DEF W point «(1 m ; 2)» pending En attente de « m », qui n'est pas encore défini."
	],
	['text', 'A = (2 ; 2)', 'DEF A point «(2 ; 2)» ok'],
	['text', 'k = 3', 'REFUS: « k » est déjà une courbe.'],
	[
		'mathfield',
		'\\frac{AC}{AE}+a',
		'CALC \\frac{AC}{AE}+a → 2+sqrt(5) | 2 + \\sqrt{5} | M:\\frac{AC}{AE}+a/mathfield'
	],
	[
		'mathfield',
		'\\operatorname{aire}\\left(A,B,C\\right)',
		'CALC \\operatorname{aire}\\left(A,B,C\\right) → 6 | 6 | M:\\operatorname{aire}\\left(A,B,C\\right)/mathfield'
	],
	['mathfield', 'I', 'CALC I → I(2 ; 3/2) | I\\left(2;\\dfrac{3}{2}\\right)'],
	['mathfield', 'k', 'CALC k → k : x^2+y^2=4 | k : x^2 + y^2 = 4'],
	[
		'mathfield',
		'J=\\operatorname{milieu}\\left(A,B\\right)',
		'DEF J point «\\operatorname{milieu}\\left(A,B\\right)» ok'
	],
	['mathfield', 'AC', 'CALC AC → 5 | 5 | M:AC/mathfield'],
	['mathfield', '2AE+1', 'CALC 2AE+1 → 1+2sqrt(5) | 1 + 2 \\sqrt{5} | M:2AE+1/mathfield'],
	[
		'mathfield',
		'\\frac{AC}{AE}',
		'CALC \\frac{AC}{AE} → sqrt(5) | \\sqrt{5} | M:\\frac{AC}{AE}/mathfield'
	],
	['mathfield', '\\sqrt{AC}', 'CALC \\sqrt{AC} → sqrt(5) | \\sqrt{5} | M:\\sqrt{AC}/mathfield'],
	['mathfield', 'A', 'CALC A → A(0 ; 0) | A\\left(0;0\\right)'],
	['mathfield', 'd', 'CALC d → d : y=0 | d : y = 0'],
	[
		'mathfield',
		'\\left(AB\\right)',
		'CALC (AB) → (AB) : y=0 | (AB) : y = 0 | K:curve:\\left(AB\\right)/mathfield'
	],
	['mathfield', 'A+1', 'REFUS: On ne calcule pas encore avec des points.'],
	['mathfield', 'I=\\left(1;2\\right)', 'DEF I point «\\left(1;2\\right)» ok'],
	// V183 : la phrase du point, comme en texte (David, 2026-12-04)
	['mathfield', 'A\\left(1;2\\right)', 'REFUS: Pour définir un point, écris A = (1 ; 2).'],
	['mathfield', 'P=\\left(AC;0\\right)', 'DEF P point «\\left(AC;0\\right)» ok'],
	['mathfield', 'd\\colon y=3x-2', 'DEF d curve «y=3x-2» ok'],
	['text', '.dériver A x', 'REFUS: On ne calcule pas encore avec des points.'],
	['text', '.simplifier A', 'REFUS: On ne calcule pas encore avec des points.'],
	[
		'text',
		'.résoudre AZ x = 1',
		"REFUS: Le résultat dépend de A et Z : donne-leur une valeur (A = 2) pour l'étudier."
	],
	[
		'text',
		'.tabuler f de 0 à AC',
		// C8c : sans pas, le pas vaut 1 (Q-C8c-2) ; une mesure a une valeur (Q-C8c-4)
		'CMD .tabuler f de 0 à AC → Tableau de f écrit dans la grille, colonnes A et B (6 lignes). | -'
	],
	['text', '.simplifier d + 1', 'REFUS: On ne calcule pas avec une courbe.'],
	[
		'text',
		'.simplifier ab',
		'CMD .simplifier ab → Simplified: 2b\n\nCustom: 2b\nHash:   2*V(b) | 2 b'
	],
	[
		'text',
		'.résoudre a x = 4',
		'CMD .résoudre a x = 4 → Equation lineaire:                 2x = 4\n→ On divise les deux membres par 2: x = 2\n\nS = {2} | S = \\left\\{ 2 \\right\\} | steps 4'
	],
	['text', '.simplifier milieu(A, B)', 'REFUS: On ne calcule pas encore avec des points.']
];

describe('l’Atelier répond comme avant C7b (C7-N1, C7-N3, C7-L1, C7-L3, C7-E1, C7-E2)', () => {
	it.each(IDENTICAL)('%s : %s', (provenance, line, expected) => {
		expect(answer(line, provenance)).toBe(expected);
	});

	it('A bouge, une valeur qui le mesure suit (C7-N3)', () => {
		const session = fresh();
		runInput(session, 's = AC');
		runInput(session, 'A = (4 ; 0)');
		const line = runInput(session, 's');

		expect(line.kind === 'calcul' && line.output).toBe('3');
	});
});

describe('dans une commande, une mesure vaut sa valeur (Q-C7-1 (a), C7-L4)', () => {
	it.each([
		['.résoudre AC x = 10', 'S = {2}'],
		['.résoudre aire(A, B, C) x = 12', 'S = {2}'],
		['.dériver AC x^2', '10x'],
		['.factoriser AC x^2 - AC', '5(x-1)(x+1)'],
		['.limite AC x en 1', '= 5'],
		['.intégrer AC x de 0 à 1', '5/2']
	])('%s contient %s', (line, expected) => {
		expect(command(line)).toContain(expected);
	});

	it.each([
		['.simplifier AC + AE', '5+sqrt{5}'],
		['.simplifier distance(A, C) + 1', '6'],
		['.simplifier aire(A, B, C) + 1', '7'],
		['.simplifier AB + BC', '7'],
		['.évaluer f en x=AC', 'f(5)=25']
	])('%s répond %s', (line, expected) => {
		const result = runInput(fresh(), line);

		expect(result.kind === 'commande' && result.latex?.replace(/\s|\\/g, '')).toBe(
			expected.replace(/\s/g, '')
		);
	});

	it('l’écho reste la commande tapée', () => {
		const result = runInput(fresh(), '.résoudre AC x = 10');

		expect(result.kind === 'commande' && result.input).toBe('.résoudre AC x = 10');
	});

	it('`.domaine 1/(x - AC)` exclut la valeur de la mesure', () => {
		expect(command('.domaine 1/(x - AC)')).toMatch(/5/);
	});

	it.each(['.simplifier angle(B, A, E)', '.résoudre angle(B, A, E) x = 1'])(
		'un angle seulement approché est refusé : %s',
		(line) => {
			expect(command(line)).toBe(`REFUS: ${APPROXIMATE_IN_COMMAND}`);
		}
	);

	it('une mesure qui ne se calcule pas garde son refus', () => {
		expect(command('.simplifier distance(A, Z) + 1')).toBe('REFUS: « Z » n’est pas encore défini.');
		expect(command('.simplifier aire(A, B) + 1')).toBe(
			'REFUS: aire demande au moins trois points.'
		);
	});

	it('une commande de séries lit une mesure (Q-C8-1, PR C8a)', () => {
		// AC = 5 : la série 5 ; 3, de moyenne 4
		expect(command('.stats AC ; 3')).toContain('Moyenne = 4');
	});

	it.each([
		['.latex AC + 1', 'A C + 1'],
		['.texte AC + 1', 'AC+1']
	])('une commande d’écriture montre l’expression telle quelle : %s', (line, expected) => {
		expect(command(line)).toBe(expected);
	});

	it('un angle exact vaut sa valeur', () => {
		expect(command('.simplifier angle(A, B, C)')).toContain('90[°]');
	});

	it('un point en attente garde son refus', () => {
		const session = fresh();
		runInput(session, 'W = (1 m ; 2)');
		const result = runInput(session, '.simplifier AW');

		expect(result.kind === 'refus' && result.message).toContain('En attente de « W »');
	});
});

describe('retouches de C7b : la valeur d’une mesure s’écrit sans parenthèses inutiles', () => {
	it.each([
		['.résoudre AC x = 10', '5x = 10'],
		['.résoudre x - AC = 0', 'x-5 = 0'],
		['.limite AC x en 1', 'lim x→1 5x = 5'],
		['.dériver AC x^2', 'd/dx(5x^2) = 10x']
	])('%s écrit %s', (line, expected) => {
		const output = command(line);

		expect(output).toContain(expected);
		expect(output).not.toContain('(5)');
	});

	it.each([
		['.simplifier 2AC', '10'],
		['.simplifier 2 AC', '10'],
		['.simplifier AC^2', '25'],
		['.simplifier -AC', '-5'],
		['.simplifier AB/AC', 'dfrac{4}{5}'],
		['.simplifier x AC', '5x'],
		['.résoudre AE x = 10', 'S=left{2sqrt{5}right}']
	])('la valeur reste la bonne : %s', (line, expected) => {
		const result = runInput(fresh(), line);

		expect(result.kind === 'commande' && result.latex?.replace(/\s|\\/g, '')).toBe(expected);
	});

	it('en exposant, la valeur nue se résout et se dérive (revue)', () => {
		expect(command('.résoudre x^AC = 32')).toContain('S = {2}');
		expect(command('.dériver x^AC')).toContain('5x^4');
	});

	it('une valeur qui n’est pas un nombre simple garde ses parenthèses', () => {
		expect(command('.résoudre AE x = 10')).toContain('(sqrt(5))x = 10');
	});

	it('`(AB)` seule dans une commande est une droite, pas une longueur', () => {
		expect(command('.simplifier (AB)')).toBe('REFUS: On ne calcule pas avec une courbe.');
		expect(command('.simplifier ( AB )')).toBe('REFUS: On ne calcule pas avec une courbe.');
	});

	it('`(AB)` prise dans un calcul reste la longueur, comme sur une ligne', () => {
		const result = runInput(fresh(), '.simplifier (AB) + 1');

		expect(result.kind === 'commande' && result.latex).toBe('5');
		expect(command('.simplifier (ab)')).not.toMatch(/^REFUS/);
	});
});

describe('le module conduit la figure sans Atelier', () => {
	/** Une mémoire seule ; l'outil écrit un nombre tel quel. */
	function desk(): FigureDesk {
		const memory = new ObjectMemory();
		memory.create({ kind: 'point', name: 'A', definition: '(0 ; 0)' }, 'text');
		memory.create({ kind: 'point', name: 'C', definition: '(4 ; 3)' }, 'text');
		memory.create({ kind: 'value', name: 'a', definition: '2' }, 'text');
		return {
			holder: memory,
			memory,
			calculate: (text) => ({ ok: true, text, latex: text })
		};
	}

	it('une construction nommée range l’objet dans la mémoire', () => {
		const tool = desk();
		const done = constructionAnswer(tool, 'I = milieu(A, C)', 'text');

		expect(done?.reads).toBe('defined');
		expect(tool.memory.get('I')).toMatchObject({ kind: 'point', definition: 'milieu(A, C)' });
	});

	it('une construction tapée seule répond, et dit ce que « Garder » créerait', () => {
		expect(constructionAnswer(desk(), '(AC)', 'text')).toMatchObject({
			reads: 'answer',
			input: '(AC)',
			output: '(AC) : y=(3/4)x',
			keep: { kind: 'curve', definition: '(AC)', provenance: 'text' }
		});
	});

	it('un point et une courbe se rangent', () => {
		const tool = desk();

		expect(storePoint(tool, 'P', '(1 ; 2)', 'text').reads).toBe('defined');
		expect(storeCurve(tool, 'd : y = 3x - 2', 'text')?.reads).toBe('defined');
		expect(tool.memory.get('P')?.kind).toBe('point');
		expect(tool.memory.get('d')?.kind).toBe('curve');
	});

	it('`a : b = 2` n’est pas une courbe, `2 + 3` n’est pas une construction', () => {
		expect(storeCurve(desk(), 'a : 2 = 1', 'text')).toBeNull();
		expect(constructionAnswer(desk(), '2 + 3', 'text')).toBeNull();
		expect(figureAnswer(desk(), '2 + a')).toBeNull();
	});

	it('un nom de la figure répond, un point dans un calcul est refusé', () => {
		expect(figureAnswer(desk(), 'C')).toMatchObject({ reads: 'answer', output: 'C(4 ; 3)' });
		expect(figureAnswer(desk(), 'A + 1')).toEqual({
			reads: 'refusal',
			message: 'On ne calcule pas encore avec des points.'
		});
	});

	it('une mesure est remplacée par sa valeur, la ligne revient à l’outil', () => {
		const { memory } = desk();

		expect(measuredLine(memory, '2AC + 1', 'text')).toEqual({
			ok: true,
			text: '2(5) + 1',
			changed: true,
			approximate: false
		});
		expect(measuredLine(memory, '2a + 1', 'text')).toMatchObject({ ok: true, changed: false });
		expect(measuredArgument(memory, 'AC x = 10')).toMatchObject({ ok: true, text: '5 x = 10' });
	});
});

describe('`calcul.ts` ne conduit plus la figure', () => {
	const source = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');

	it.each([
		'constructionLine',
		'countsAsConstruction',
		'defineConstruction',
		'definePoint',
		'defineCurve',
		'builtLine',
		'figureLine',
		'pointLine',
		'curveLine',
		'pointCallRefusal',
		'measuredText'
	])('%s n’y est plus', (name) => {
		expect(source).not.toContain(name);
	});

	it('le module ne connaît ni l’Atelier ni ses cartes', () => {
		const core = readFileSync(
			new URL('../../object-memory/figure-line.ts', import.meta.url),
			'utf8'
		);

		expect(core).not.toMatch(/atelier\.svelte|atelier\/calcul|\.svelte'/);
	});
});
