/**
 * L'aperçu d'une ligne (`previewInput`) et la pleine précision (chantier
 * `conduite-commune`, phase 0, Q3) : ce que la calculatrice demande à la
 * conduite pour demander « Remplacer f ? » avant de ranger, et pour écrire ses
 * 7 chiffres.
 *
 * L'aperçu ne range rien et ne change rien à la mémoire : il dit ce qu'une
 * définition rangerait, ou rend la réponse d'une ligne qui ne range rien, mot
 * pour mot celle du vrai passage.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { bareHolderOf } from '#lib/conduite/bare-holder.ts';
import { previewInput, runInput, type LineSession } from '#lib/conduite/line.ts';

// =============================================================================
// Outils
// =============================================================================

/** Une session sans écran, comme celle de la calculatrice ; `lines` rangées d'avance. */
function sessionWith(lines: readonly string[] = [], fullPrecision = false): LineSession {
	const memory = new ObjectMemory();
	const session: LineSession = {
		atelier: bareHolderOf(memory),
		engine: new WebReplEngine(),
		...(fullPrecision && { fullPrecision: true as const })
	};
	for (const line of lines) {
		const done = runInput(session, line);
		if (done.kind !== 'definition') throw new Error(`${line} : ${JSON.stringify(done)}`);
	}
	return session;
}

/** Ce qui se voit de la mémoire : chaque objet, sa définition, son état. */
function memoryOf(session: LineSession): string[] {
	return session.atelier.objects.map((o) => `${o.name} = ${o.definition} (${o.status})`);
}

// =============================================================================
// L'aperçu
// =============================================================================

describe("l'aperçu d'une définition : ce qu'elle rangerait, sans rien ranger", () => {
	it('`f(x) = 2x` quand f existe : le plan dit quelle f il remplace, f est intacte', () => {
		const session = sessionWith(['f(x) = x^2']);
		const before = memoryOf(session);
		const preview = previewInput(session, 'f(x) = 2x');
		expect(preview.kind).toBe('definition');
		if (preview.kind !== 'definition') return;
		expect(preview.plan.name).toBe('f');
		expect(preview.plan.existing?.definition).toBe('x^2');
		expect(memoryOf(session)).toEqual(before);
	});

	it('`a = 5` sans a : le plan crée, rien n’est rangé', () => {
		const session = sessionWith();
		const preview = previewInput(session, 'a = 5');
		expect(preview.kind).toBe('definition');
		if (preview.kind !== 'definition') return;
		expect(preview.plan.existing).toBeUndefined();
		expect(session.atelier.get('a')).toBeUndefined();
	});

	it('une définition qui cite un nom inconnu : le plan, sans rien ranger', () => {
		const session = sessionWith();
		const preview = previewInput(session, 'g(x) = k x');
		expect(preview.kind).toBe('definition');
		expect(memoryOf(session)).toEqual([]);
	});

	it('après l’aperçu, le vrai passage range comme si l’aperçu n’avait pas eu lieu', () => {
		const witness = sessionWith(['f(x) = x^2']);
		const session = sessionWith(['f(x) = x^2']);
		previewInput(session, 'f(x) = 2x');
		expect(runInput(session, 'f(x) = 2x')).toEqual(runInput(witness, 'f(x) = 2x'));
		expect(memoryOf(session)).toEqual(memoryOf(witness));
	});
});

describe("l'aperçu d'une ligne qui ne range rien : sa réponse, mot pour mot", () => {
	it.each(['2+3', 'f(2)', '.dériver f', '.factoriser x^2-4', 'f(x) =', "f'(x) = 3x", 'x = 3'])(
		'%s',
		(line) => {
			const preview = previewInput(sessionWith(['f(x) = x^2']), line);
			expect(preview).toEqual({
				kind: 'reponse',
				result: runInput(sessionWith(['f(x) = x^2']), line)
			});
		}
	);

	it('la dernière réponse et le mode de la mémoire ne bougent pas', () => {
		const session = sessionWith();
		runInput(session, '7');
		const previous = session.atelier.memory.lastAnswer;
		previewInput(session, '2+3');
		expect(session.atelier.memory.lastAnswer).toEqual(previous);
	});
	// L149 : la conversion calcule la grandeur, puis `.convertir` la relit ; l'aperçu
	// ne la range pas, et répondait « Il n'y a pas de grandeur à convertir »
	it.each(['3 km en m', '2 h 30 min en min', '1,5 kg en g'])('une conversion : %s', (line) => {
		expect(previewInput(sessionWith(), line)).toEqual({
			kind: 'reponse',
			result: runInput(sessionWith(), line)
		});
	});

	it('une conversion ne laisse ni grandeur ni dernière réponse dans la mémoire', () => {
		const session = sessionWith();
		runInput(session, '5 km');
		const previous = session.atelier.memory.lastAnswer;
		expect(previewInput(session, '3 h en min')).toMatchObject({
			kind: 'reponse',
			result: { output: '3 h = 180 min' }
		});
		expect(session.atelier.memory.lastAnswer).toEqual(previous);
		expect(runInput(session, '.convertir m')).toMatchObject({ output: '5 km = 5000 m' });
	});
});

describe("l'aperçu d'une ligne qui range autre chose qu'une définition : « à lancer pour de vrai »", () => {
	it.each([
		['A = (0 ; 0)', []],
		['d : y = 3x - 2', []],
		['.binomiale X 10 0,3', []],
		['u(0) = 3', ['u(n+1) = 2u(n)']],
		['.décimal', []]
	])('%s', (line, setup) => {
		const session = sessionWith(setup);
		const before = memoryOf(session);
		expect(previewInput(session, line)).toEqual({ kind: 'ranger' });
		expect(memoryOf(session)).toEqual(before);
		expect(session.atelier.lawOf('X')).toBeUndefined();
		expect(session.atelier.memory.calcMode).toBe('exact');
	});
});

// =============================================================================
// La pleine précision
// =============================================================================

describe('la pleine précision, sur demande de l’outil', () => {
	it('demandée : la ligne de calcul porte la valeur à pleine précision du registre', () => {
		const result = runInput(sessionWith([], true), '1/3');
		expect(result.kind).toBe('calcul');
		if (result.kind !== 'calcul') return;
		// En LaTeX, la virgule écrite comme à la porte du registre (`executeTyped`)
		expect(result.fullDecimal).toMatch(/^0\{,\}3333333333/);
		expect(result.fullDecimalExact).toBe(false);
	});

	it('demandée, sur une valeur décimale exacte : `=`', () => {
		const result = runInput(sessionWith([], true), '1/4');
		if (result.kind !== 'calcul') throw new Error(JSON.stringify(result));
		expect(result.fullDecimalExact).toBe(true);
	});

	it('non demandée (l’Atelier, pnpm math) : rien de plus, la réponse est la même', () => {
		const plain = runInput(sessionWith(), '1/3');
		const full = runInput(sessionWith([], true), '1/3');
		expect(plain).not.toHaveProperty('fullDecimal');
		const {
			fullDecimal: _f,
			fullDecimalExact: _e,
			...rest
		} = full as typeof full & {
			fullDecimal?: string;
			fullDecimalExact?: boolean;
		};
		expect(rest).toEqual(plain);
	});
});
