/**
 * Une lettre qui a une valeur dans la session (`a := 2`) est lue par le
 * registre comme par l'Atelier, dans `.dériver`, `.simplifier`, `.développer`,
 * `.factoriser`, `.taylor`, `.variations` et `.domaine` (chantier
 * `registre-reference`, phase 0 du 2026-11-30 ; `.intégrer`, `.limite`,
 * `.résoudre` et `.réciproque` la lisaient déjà).
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '../calcul';
import { resolveCommand } from '../commands';

interface Read {
	readonly refus?: string;
	readonly reponse?: string;
	readonly texte: string;
}

function registre(line: string, setup: readonly string[] = []): Read {
	const engine = new WebReplEngine();
	for (const s of setup) engine.execute(resolveCommand(s));
	const result = engine.execute(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output, texte: '' };
	return {
		...(result.answer !== undefined && { reponse: result.answer }),
		texte: result.output
	};
}

/** La réponse de l'Atelier, la valeur posée par `a = 2`. */
function atelier(line: string, setup: readonly string[] = []): string | undefined {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s.replace(':=', '='));
	const result = runInput(session, line);
	if (result.kind !== 'commande') throw new Error(`ligne ${result.kind}`);
	return result.latex;
}

const A = ['a := 2'];

describe('le registre lit la valeur posée, comme l’Atelier', () => {
	it.each([
		['.dériver a*x+1', '2'],
		['.dériver a*x^2', '4 x'],
		['.dériver a*x+1 ; x', '2'],
		['.dériver sin(a*x)', '2 \\cos\\left( 2 x \\right)'],
		['.dériver e^(a*x)', '2 \\exponentialE^{2 x}'],
		['.simplifier a*x+x', '3 x'],
		['.simplifier a+1', '3'],
		['.développer (a*x+1)^2', '4 x^2 + 4 x + 1'],
		['.factoriser a*x^2-a', '2 \\left( x - 1 \\right) \\left( x + 1 \\right)'],
		['.taylor e^(a*x) en 0 ordre 2', '1 + 2 x + 2 x^2'],
		['.domaine ln(a*x)', 'D = ]0 ; +\\infty['],
		// Elles la lisaient déjà
		['.intégrer a*x+1', 'x^2 + x + C'],
		['.résoudre a*x = 4', 'S = \\left\\{ 2 \\right\\}']
	])('%s', (line, attendu) => {
		expect(registre(line, A).reponse, 'registre').toBe(attendu);
		expect(atelier(line, A), 'atelier').toBe(attendu);
	});

	it('deux valeurs posées', () => {
		const setup = ['a := 2', 'b := 3'];
		expect(registre('.dériver a*x^2+b*x', setup).reponse).toBe('4 x + 3');
		expect(atelier('.dériver a*x^2+b*x', setup)).toBe('4 x + 3');
	});

	it('`.variations` étudie la fonction, la valeur posée', () => {
		const read = registre('.variations a*x^2', A);
		expect(read.refus).toBeUndefined();
		expect(read.texte).toContain('4x');
		expect(atelier('.variations a*x^2', A)).toBe("f'(x) = 4 x");
	});

	it('la ligne du registre garde l’expression tapée, comme `.intégrer`', () => {
		expect(registre('.dériver a*x+1', A).texte.split('\n')[0]).toBe('d/dx(a*x+1) = 2');
	});
});

describe('ce qui ne change pas', () => {
	it('sans valeur posée, la lettre reste', () => {
		expect(registre('.dériver a*x+1').reponse).toBe('a');
		expect(registre('.simplifier a*x+x').reponse).toBe('a x + x');
		expect(registre('.développer (a*x+1)^2').reponse).toBe('a^2 x^2 + 2 a x + 1');
	});

	it('la variable de la dérivée reste une lettre, même avec une valeur', () => {
		expect(registre('.dériver x^2', ['x := 2']).reponse).toBe('2 x');
		// « ; a » désigne a comme variable (cas laissé tel quel, David, 2026-11-30)
		expect(registre('.dériver a*x+1 ; a', A).reponse).toBe('x');
	});

	it('`.dériver` ne pose pas une valeur qui contient la variable (laissé tel quel)', () => {
		expect(registre('.dériver a*x+1', ['a := 2x']).reponse).toBe('a');
	});

	it('une valeur qui se cite elle-même n’est pas posée (revue)', () => {
		expect(registre('.dériver a*x', ['a := a+1']).reponse).toBe('a');
		expect(registre('.simplifier a+1', ['a := a+1']).reponse).toBe('a + 1');
		expect(registre('.dériver a*x', ['a := b', 'b := a']).reponse).toBe('a');
	});

	it('`.taylor` sans la variable rend la valeur posée (revue)', () => {
		expect(registre('.taylor a en 0 ordre 2', A).reponse).toBe('2');
	});

	it('`.variations` écrit l’expression tapée (revue)', () => {
		expect(registre('.variations a*x^2', A).texte.split('\n')[0]).toBe('Expression : a*x^2');
	});

	it('une fonction nommée garde son nom', () => {
		const setup = ['a := 2', '.def f(x) = a*x+1'];
		expect(registre('.dériver f', setup).reponse).toBe("f'\\left( x \\right) = 2");
		expect(registre('.dériver f(x)+a', setup).reponse).toBe('2');
	});
});
