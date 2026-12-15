/**
 * La loi donnée par un tableau au registre (K12b du chantier calculatrice,
 * Q-K12-2 (a), David, 2026-12-06) : `.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3`, le même
 * calcul que le bloc ```loi d'une fiche (`statistics/random-variable.ts`), donc la
 * même réponse dans l'Atelier, au registre et dans `pnpm math`.
 */

import { describe, expect, it } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

// Constantes

const TABLE = '.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3';
const SENTENCE = 'X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3';

// Fonctions

function session(): CalcSession {
	const made: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
	runInput(made, 'a = 2');
	return made;
}

/** La dernière réponse de l'Atelier : le texte, ou « REFUS: … » */
function inAtelier(...lines: string[]): string {
	const made = session();
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

/** `pnpm math` : sans écran, la phrase puis E, V, σ */
function inTerminal(...lines: string[]): string {
	const terminal = createSession();
	runLine(terminal, 'a = 2');
	let text = '';
	for (const line of lines) text = runLine(terminal, line).text;
	return text;
}

/** Le registre seul, par sa porte, avec le contexte de l'Atelier */
function registry(line: string) {
	const made = session();
	return made.engine.executeTyped(resolveCommand(line), calculationContextOf(made.atelier.memory));
}

describe('.loi : nominal', () => {
	it('E, V, σ exactes quand elles le sont, partout la même réponse', () => {
		expect(inTerminal(TABLE)).toBe(
			`${SENTENCE}\nE(X) = 21/10 = 2,1\nV(X) = 49/100 = 0,49\nσ(X) = 7/10 = 0,7`
		);
		expect(inAtelier(TABLE)).toBe(SENTENCE);
		const result = registry(TABLE);
		expect(result.output).toBe(inTerminal(TABLE));
		expect(result.chart?.kind).toBe('loi');
	});

	it('le nom moteur, `.distribution`, répond de même', () => {
		expect(inAtelier(TABLE.replace('.loi', '.distribution'))).toBe(SENTENCE);
	});

	it('E(X) et V(X) tapés ensuite relisent la loi retenue', () => {
		expect(inAtelier(TABLE, 'E(X) ; V(X)')).toBe('E(X) = 21/10 = 2,1\nV(X) = 49/100 = 0,49');
		expect(inTerminal(TABLE, 'σ(X)')).toBe('σ(X) = 7/10 = 0,7');
	});

	it('des fractions, et des valeurs calculées (`a`, `1-0,4`)', () => {
		expect(inTerminal('.loi X 0 ; 1 : 1/3 ; 2/3')).toBe(
			'X prend les valeurs 0 ; 1 avec les probabilités 1/3 ; 2/3\nE(X) = 2/3 ≈ 0,67\nV(X) = 2/9 ≈ 0,22\nσ(X) ≈ 0,47'
		);
		expect(inAtelier('.loi X 0 ; a : 1-0,4 ; 0,4')).toBe(
			'X prend les valeurs 0 ; 2 avec les probabilités 0,6 ; 0,4'
		);
	});

	it('les grandeurs rangées portent les valeurs sans arrondi (fraction, flottant)', () => {
		const quantities = registry('.loi X 0 ; 1 : 1/3 ; 2/3').quantities ?? [];
		const byId = Object.fromEntries(quantities.map((quantity) => [quantity.id, quantity]));
		expect(byId.expectation).toMatchObject({ fraction: '2/3', value: 2 / 3 });
		expect(byId.variance).toMatchObject({ fraction: '2/9', value: 2 / 9 });
		expect(byId.deviation.value).toBeCloseTo(Math.sqrt(2) / 3, 12);
		expect(byId.deviation.fraction).toBeUndefined();
	});
});

describe('.loi : limites et refus, la phrase du bloc mot pour mot', () => {
	it.each([
		['.loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,4', 'La somme des probabilités fait 11/10, pas 1.'],
		['.loi X 1 ; 2 : 0,5', '2 valeur(s) pour 1 probabilité(s) : il en faut autant'],
		[
			'.loi X 1 ; 1 : 0,5 ; 0,5',
			'La valeur « 1 » apparaît deux fois : chaque valeur une seule fois.'
		],
		['.loi X 1 ; 2 : 1,5 ; -0,5', "La probabilité 3/2 n'est pas entre 0 et 1."],
		[
			'.loi X 1 ; ; 2 : 0,5 ; 0,5',
			'Une case est vide : écris la loi ainsi : .loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3'
		],
		[
			'.loi X 1 ; 2 : 0,5 ; ?',
			'Écris chaque valeur et chaque probabilité : « ? » ne se calcule pas'
		],
		['.loi X 1 2 3', 'Écris la commande ainsi : .loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3'],
		[
			'.loi x 1 ; 2 : 0,5 ; 0,5',
			'La variable s’écrit en majuscule : .loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3'
		]
	])('%s', (line, message) => {
		expect(inAtelier(line)).toBe(`REFUS: ${message}`);
		expect(inTerminal(line)).toBe(message);
	});

	it('P est la ligne des probabilités : refusée comme variable (revue)', () => {
		expect(inTerminal('.loi P 1 ; 2 : 0,5 ; 0,5')).toBe(
			'P est la ligne des probabilités : choisis une autre lettre'
		);
	});

	it('13 valeurs : la limite du bloc', () => {
		const values = Array.from({ length: 13 }, (_, i) => i + 1).join(' ; ');
		const probabilities = Array.from({ length: 13 }, () => '1/13').join(' ; ');
		expect(inAtelier(`.loi X ${values} : ${probabilities}`)).toMatch(/^REFUS: .*12/);
	});

	it('un saut de ligne ne glisse pas une ligne de plus dans le bloc', () => {
		expect(inTerminal('.loi X 1 ; 2 : 0,5 ; 0,5\ntitre: x')).toBe(
			'Écris la commande sur une seule ligne'
		);
	});

	it('X = 5 après la loi : la loi dite en français (V202)', () => {
		expect(inAtelier(TABLE, 'X = 5')).toBe(
			`REFUS: X est déjà une variable aléatoire (${SENTENCE}) : choisis une autre lettre`
		);
	});

	it('sans loi, le refus cite aussi .loi', () => {
		expect(inAtelier('E(Y)')).toContain(
			'.khideux, .fisher, .gamma, .bêta, .hypergéométrique, .loi)'
		);
	});
});

describe('.loi : probabilités (K12c, calculées par le bloc ```loi)', () => {
	const forms =
		'pour une loi donnée par un tableau, écrire P(X = a), P(X ⩽ a), P(X ⩾ a) ou P(a ⩽ X ⩽ b)';

	it('P(X ⩽ 2) tapé ensuite relit la loi retenue, partout la même réponse', () => {
		expect(inAtelier(TABLE, 'P(X ⩽ 2)')).toBe('P(X ⩽ 2) = 7/10 = 0,7');
		expect(inTerminal(TABLE, 'P(X ⩽ 2)')).toBe('P(X ⩽ 2) = 7/10 = 0,7');
		expect(inTerminal(TABLE, 'P(X = 5)')).toBe('P(X = 5) = 0');
		expect(inAtelier(TABLE, 'P(X ⩾ 2) ; E(X)')).toBe('P(X ⩾ 2) = 4/5 = 0,8\nE(X) = 21/10 = 2,1');
	});

	it('la question après les probabilités, comme pour .binomiale', () => {
		const line = `${TABLE} ; P(X ⩾ 2) ; P(X = 1)`;
		expect(inTerminal(line)).toBe(
			`${SENTENCE}\nE(X) = 21/10 = 2,1\nV(X) = 49/100 = 0,49\nσ(X) = 7/10 = 0,7\nP(X ⩾ 2) = 4/5 = 0,8\nP(X = 1) = 1/5 = 0,2`
		);
		const quantities = registry(line).quantities ?? [];
		const byId = Object.fromEntries(quantities.map((quantity) => [quantity.id, quantity]));
		expect(byId.probability1).toMatchObject({ fraction: '4/5', value: 0.8, exact: true });
		expect(byId.probability2).toMatchObject({ fraction: '1/5', value: 0.2 });
	});

	it('la tête retenue ne garde pas la question', () => {
		expect(inAtelier(`${TABLE} ; P(X ⩾ 2)`, 'E(X)')).toBe('E(X) = 21/10 = 2,1');
	});

	it.each(['P(X > 1 | X > 0)', 'P(|X - 1| ⩽ 1)', 'P(2X ⩽ 3)'])(
		'%s : refus qui dit les formes prises en charge',
		(query) => {
			expect(inAtelier(TABLE, query)).toBe(`REFUS: ${forms}`);
			// Dans la commande, le préfixe du bloc reste, comme pour .binomiale
			expect(inTerminal(`${TABLE} ; ${query}`)).toBe(`probabilités : ${forms}`);
		}
	);

	it('une option qui n’est pas une probabilité, après la question : l’usage', () => {
		expect(inTerminal(`${TABLE} ; P(X ⩾ 2) ; 0,5`)).toBe(
			'Écris les probabilités demandées après la loi, comme .loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3 ; P(X ⩾ 2)'
		);
	});
});
