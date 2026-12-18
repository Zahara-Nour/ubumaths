/**
 * Lot d'écarts `atelier-divers` (2026-12-18) : défauts visibles de l'Atelier,
 * comportements validés par David en phase 0
 * (`docs/wip/ecarts-atelier-divers-progress.md`).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

// =============================================================================
// Décor
// =============================================================================

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
}

function refusal(result: CalcResult): string {
	if (result.kind !== 'refus') throw new Error(`attendu un refus, reçu ${JSON.stringify(result)}`);
	return result.message;
}

// =============================================================================
// Tests
// =============================================================================

describe('V253, V268 : une commande dont le résultat dépend d’un paramètre', () => {
	it.each(['.asymptotes a/x', '.asymptotes 1/x+a', '.tangente a x^2 en 1'])(
		'%s dit que le résultat dépend de a',
		(line) => {
			const message = refusal(runInput(session(), line));

			expect(message).toContain('Le résultat dépend de a');
			expect(message).not.toContain('pas su lire');
		}
	);
});

describe('V257 : une liste ne devient pas une fonction', () => {
	it('w(x) = x après la liste w est refusé, et w reste la liste', () => {
		const s = session();
		runInput(s, 'w = 3 ; 4');

		const message = refusal(runInput(s, 'w(x) = x'));

		expect(message).toBe(
			'« w » est déjà une liste : supprime-la ou choisis un autre nom pour créer une fonction.'
		);
		expect(s.atelier.get('w')?.kind).toBe('list');
	});
});

describe('L179 : le texte d’une ligne sous hypothèse', () => {
	it('x/x avec x ≠ 0 écrit 1, la réponse affichée', () => {
		const result = runInput(session(), 'x/x avec x ≠ 0');

		expect(result).toMatchObject({ kind: 'calcul', latex: '1', output: '1' });
	});
});

describe('V258 : une température collée', () => {
	it('20°C s’affiche 20 °C, comme écrit avec l’espace', () => {
		const glued = runInput(session(), '20°C');
		const spaced = runInput(session(), '20 °C');

		expect(glued.kind).toBe('calcul');
		expect({ ...glued, input: '' }).toEqual({ ...spaced, input: '' });
	});
});
