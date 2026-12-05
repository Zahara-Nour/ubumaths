/**
 * La grille dans une ligne (registre-reference, étape C, PR C7a).
 *
 * Le registre fait lui-même, d'après le contexte de calcul, ce que l'Atelier
 * faisait à la main : lire les listes de `.stats L`, `.stats L ; M`, apparier
 * `L : M` ligne par ligne (avec la note des lignes écartées), et refuser une
 * liste citée comme un nombre — sur une ligne de calcul comme dans une commande.
 *
 * Phase 0 validée par David le 2026-12-03 (C7-N2, C7-L2, C7-E3) ; Q-C7-2 (a) :
 * hors de `.stats` et `.ajustement`, et pour une liste prise dans un calcul
 * (`.stats 2L`), le refus « L est une liste : utilise .stats L ».
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';

const LISTS = { L: '1 ; 2 ; 3 ; 4', M: '2 ; 4 ; 5 ; 8' };
/** Une case vide en ligne 3 de L : par rang, (4 ; 100) faisait une paire. */
const GAP = { L: '1 ; 2 ;  ; 4', M: '3 ; 5 ; 100 ; 9' };
const LIST_REFUSED = 'REFUS: L est une liste : utilise .stats L';

function sessionWith(lists: Record<string, string>, setup: readonly string[] = []): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	const session: CalcSession = { atelier, engine: new WebReplEngine(), seed: () => 1 };
	for (const step of setup) runInput(session, step);
	return session;
}

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function inAtelier(lists: Record<string, string>, line: string, setup: readonly string[] = []) {
	const result = runInput(sessionWith(lists, setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

function registry(lists: Record<string, string>, line: string, setup: readonly string[] = []) {
	const s = sessionWith(lists, setup);
	return s.engine.executeTyped(resolveCommand(line), calculationContextOf(s.atelier.memory));
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(lists: Record<string, string>, line: string, setup: readonly string[] = []) {
	const result = registry(lists, line, setup);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

describe('le registre lit les listes du contexte (C7-N2)', () => {
	it.each([
		['.stats L', '.stats 1 ; 2 ; 3 ; 4'],
		['.stats M', '.stats 2 ; 4 ; 5 ; 8'],
		['.stats L ; M', '.stats 1 ; 2 ; 3 ; 4 ; 2 ; 4 ; 5 ; 8'],
		['.stats L ; 5', '.stats 1 ; 2 ; 3 ; 4 ; 5'],
		['.stats 0 ; L', '.stats 0 ; 1 ; 2 ; 3 ; 4'],
		['.stats L : M', '.stats 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8'],
		['.stats L:M', '.stats 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8'],
		['.stats L : 1 ; 1 ; 2 ; 1', '.stats 1 ; 2 ; 3 ; 4 : 1 ; 1 ; 2 ; 1'],
		['.ajustement L : M', '.ajustement 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8'],
		['.linreg L : M', '.ajustement 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8'],
		['.ajustement L : M en x = 10', '.ajustement 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8 en x = 10'],
		[
			'.ajustement 1 ; 2 ; 3 ; 4 : M en x = 10',
			'.ajustement 1 ; 2 ; 3 ; 4 : 2 ; 4 ; 5 ; 8 en x = 10'
		]
	])('%s répond comme %s', (line, written) => {
		const expected = inRegistry({}, written);
		expect(expected).not.toMatch(/^REFUS/);

		expect(inRegistry(LISTS, line)).toBe(expected);
		expect(inAtelier(LISTS, line)).toBe(inAtelier({}, written));
	});

	it('une liste de décimaux et de négatifs', () => {
		const lists = { L: '-1,5 ; 2 ; 0,25' };

		expect(inRegistry(lists, '.stats L')).toBe(inRegistry({}, '.stats -1,5 ; 2 ; 0,25'));
	});

	it('sans contexte, L n’est pas une liste : une lettre sans valeur (C8-E1)', () => {
		const result = new WebReplEngine().executeTyped('.stats L');

		expect(result.success).toBe(false);
		expect(result.output).toBe('« L » n’a pas de valeur.');
	});
});

describe('L : M, appariées ligne par ligne (C7-L2)', () => {
	it('la ligne incomplète est écartée, et la note le dit', () => {
		const result = registry(GAP, '.ajustement L : M');

		expect(result.success).toBe(true);
		expect(result.output).toContain('n = 3');
		expect(result.note).toBe('1 ligne incomplète écartée');
		// Le registre seul écrit sa note sous la réponse : un outil sans carte la voit
		expect(result.output.endsWith('\n1 ligne incomplète écartée')).toBe(true);
	});

	it('.stats L : M de même : la valeur sans effectif est écartée', () => {
		const result = registry(GAP, '.stats L : M');

		expect(result.output).toContain(inRegistry({}, '.stats 1 ; 2 ; 4 : 3 ; 5 ; 9'));
		expect(result.note).toBe('1 ligne incomplète écartée');
	});

	it('dans l’Atelier : la note à part, la réponse sans elle, l’écho tel que tapé', () => {
		const result = runInput(sessionWith(GAP), '.ajustement L : M');

		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.input).toBe('.ajustement L : M');
		expect(result.note).toBe('1 ligne incomplète écartée');
		expect(result.output).not.toContain('écartée');
	});

	it('aucune ligne commune : le refus, dans les deux lectures', () => {
		const lists = { L: '1 ; 2', M: ' ;  ; 3 ; 4' };
		const refusal = 'REFUS: L et M n’ont aucune ligne remplie en commun.';

		expect(inRegistry(lists, '.ajustement L : M')).toBe(refusal);
		expect(inAtelier(lists, '.ajustement L : M')).toBe(refusal);
	});

	it('.stats L ; M réunit sans apparier : rien n’est écarté', () => {
		const result = registry(GAP, '.stats L ; M');

		expect(result.output).toBe(inRegistry({}, '.stats 1 ; 2 ; 4 ; 3 ; 5 ; 100 ; 9'));
		expect(result.note).toBeUndefined();
	});

	it('une liste de mots n’est pas appariée, ni remplacée', () => {
		const lists = { L: '1 ; 2', Q: 'rouge ; vert' };

		expect(inRegistry(lists, '.stats L : Q')).toContain('ne sont pas des nombres valides');
		expect(inRegistry(lists, '.stats Q')).toContain('ne sont pas des nombres valides');
	});
});

describe('une liste citée comme un nombre (C7-E3, Q-C7-2)', () => {
	it.each(['L', 'L + 1', '2L', 'f(L)', 'max(L)', 'L(2)'])(
		'la ligne de calcul %s est refusée par le registre',
		(line) => {
			expect(inRegistry(LISTS, line, ['f(x) = x^2'])).toBe(LIST_REFUSED);
		}
	);

	it.each(['L', 'L + 1', '2L', 'f(L)', 'max(L)', 'L(2)'])(
		'la ligne de calcul %s est refusée dans l’Atelier, comme avant',
		(line) => {
			expect(inAtelier(LISTS, line, ['f(x) = x^2'])).toBe(LIST_REFUSED);
		}
	);

	it.each([
		'.simplifier L',
		'.simplifier 2L + 1',
		'.résoudre x = L',
		'.dériver L x',
		'.variations L',
		'.développer (x + L)^2',
		'.évaluer f en x=L',
		'.intégrer L x de 0 à 1'
	])('%s est refusée d’une phrase, dans les deux lectures', (line) => {
		expect(inRegistry(LISTS, line, ['f(x) = x^2'])).toBe(LIST_REFUSED);
		expect(inAtelier(LISTS, line, ['f(x) = x^2'])).toBe(LIST_REFUSED);
	});

	// V182 : l'élève tape déjà .stats, la phrase dit d'écrire la liste seule (David, 2026-12-03)
	it.each([
		['.stats 2L', 'REFUS: Dans .stats, écris L seule : .stats L'],
		['.stats L + 1', 'REFUS: Dans .stats, écris L seule : .stats L'],
		['.stats L(2)', 'REFUS: Dans .stats, écris L seule : .stats L'],
		['.stats L ; 2M', 'REFUS: Dans .stats, écris M seule : .stats M'],
		['.ajustement L : 2M', 'REFUS: Dans .ajustement, écris M seule.']
	])(
		'%s : une liste prise dans un calcul est refusée (plus de moyenne fausse)',
		(line, refusal) => {
			expect(inRegistry(LISTS, line)).toBe(refusal);
			expect(inAtelier(LISTS, line)).toBe(refusal);
		}
	);

	it('`.limite x en L` : une liste n’est pas un point non plus', () => {
		expect(inAtelier({ L: '5' }, '.limite x en L')).toBe(LIST_REFUSED);
		expect(inRegistry({ L: '5' }, '.limite x en L')).toBe(LIST_REFUSED);
	});

	it('une mise en forme LaTeX autour d’une liste n’est pas un calcul', () => {
		expect(inRegistry(LISTS, '.stats L\\colon M')).toContain('ne sont pas des nombres valides');
		expect(inRegistry(LISTS, '.stats \\mathrm{L}')).toContain('ne sont pas des nombres valides');
	});

	it('un autre nom qui commence par L, une unité entre crochets : pas la liste', () => {
		expect(inRegistry(LISTS, 'L_2')).not.toMatch(/^REFUS/);
		expect(inRegistry(LISTS, '3[L] + 2[L]')).not.toMatch(/^REFUS/);
		expect(inRegistry(LISTS, 'ln(2)')).not.toMatch(/^REFUS/);
	});

	it('une liste VIDE n’est pas refusée : ceux qui la citent l’attendent', () => {
		expect(inRegistry({ L: '' }, 'L + 1')).not.toMatch(/est une liste/);
	});

	it('la liste change : le contexte suit', () => {
		const s = sessionWith(LISTS);
		const ask = () =>
			s.engine.executeTyped('.stats L', calculationContextOf(s.atelier.memory)).output;
		const before = ask();
		s.atelier.update('L', '10 ; 20');

		expect(ask()).not.toBe(before);
		expect(ask()).toBe(inRegistry({}, '.stats 10 ; 20'));
	});
});

describe('garde : ce qui est sorti de calcul.ts (PR C7a)', () => {
	const source = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');

	it.each(['withListsByRow', 'listValuesIn', 'listCitedAsNumber', 'function prepared'])(
		'%s n’y est plus',
		(name) => {
			expect(source).not.toContain(name);
		}
	);

	it('le registre ne prend plus de remplacement fait par l’appelant', () => {
		const core = readFileSync(
			new URL('../../mathAST/cli/core/context-arguments.ts', import.meta.url),
			'utf8'
		);

		expect(core).not.toMatch(/\bprepare\b/);
	});
});
