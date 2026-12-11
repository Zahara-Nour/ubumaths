/**
 * `.fisher`, `.gamma`, `.bêta` dans l'Atelier et dans `pnpm math` (chantier
 * lois-post-bac, PR L4b ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md`
 * § 1) : la commande écrit le bloc ```loi, la loi est retenue, `P(…)`, `E(…)`
 * et les quantiles tapés seuls la relisent ; tirages refusés (Q-L4-4) ; la
 * somme refusée, E et V dites ; `.approcher G par N`.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** La dernière réponse : le texte, ou « REFUS: … », et le dessin */
function atelier(...lines: string[]) {
	const made = session();
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind === 'refus') return { text: `REFUS: ${result.message}`, chart: undefined };
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return {
		text: result.output,
		chart: 'chart' in result ? (result.chart as LawScene | undefined) : undefined
	};
}

function terminal(...lines: string[]): string {
	const made = createSession();
	let text = '';
	for (const line of lines) text = runLine(made, line).text;
	return text;
}

describe('les trois commandes dans l’Atelier', () => {
	it('.fisher F 3 20 : la phrase, la courbe, E, V, σ, la probabilité', () => {
		const { text, chart } = atelier('.fisher F 3 20 P(F > 3,1)');
		expect(text).toBe('F suit F(3 ; 20)');
		expect(chart?.indicators).toEqual([
			'E(F) = 10/9 ≈ 1,11',
			'V(F) = 175/162 ≈ 1,08',
			'σ(F) ≈ 1,04',
			'P(F > 3,1) ≈ 0,050'
		]);
		expect(chart?.densityChart).toBeDefined();
	});

	it('.gamma G 2 3 ; .gamma G 1 3 dit qu’elle est E(3)', () => {
		const { text, chart } = atelier('.gamma G 2 3');
		expect(text).toBe('G suit Γ(2 ; 3)');
		expect(chart?.indicators).toEqual(['E(G) = 2/3 ≈ 0,67', 'V(G) = 2/9 ≈ 0,22', 'σ(G) ≈ 0,47']);
		expect(atelier('.gamma G 1 3').text).toBe('G suit Γ(1 ; 3), c’est-à-dire E(3)');
	});

	it('.bêta Y 2 5, .beta sans accent', () => {
		expect(atelier('.bêta Y 2 5').text).toBe('Y suit Bêta(2 ; 5)');
		expect(atelier('.beta Y 2 5').chart?.indicators[0]).toBe('E(Y) = 2/7 ≈ 0,29');
	});

	it('la loi retenue : P(…), E(…) et les quantiles tapés seuls la relisent', () => {
		expect(atelier('.fisher F 3 20', 'P(F ⩽ ?) = 0,95').text).toBe(
			'P(F ⩽ a) = 0,95 pour a ≈ 3,098'
		);
		expect(atelier('.fisher F 5 2', 'E(F)').text).toBe('E(F) n’existe pas pour d₂ ⩽ 2');
		expect(atelier('.gamma G 2 3', 'P(G ⩽ 1) ; V(G)').text).toBe(
			'P(G ⩽ 1) ≈ 0,801\nV(G) = 2/9 ≈ 0,22'
		);
		expect(atelier('.bêta Y 2 5', 'P(0,1 ⩽ Y ⩽ 0,5)').text).toMatch(/^P\(0,1 ⩽ Y ⩽ 0,5\) ≈ 0,7/);
	});

	it('un paramètre valué compte', () => {
		expect(atelier('k = 2', '.gamma G k 3').text).toBe('G suit Γ(2 ; 3)');
	});

	it('refus : paramètre, option inconnue, paramètre manquant', () => {
		expect(atelier('.gamma G 0 3').text).toBe(
			'REFUS: Γ(k ; λ) : k et λ sont des nombres strictement positifs'
		);
		expect(atelier('.fisher F 3 2000000').text).toBe(
			'REFUS: F(d₁ ; d₂) : d₁ et d₂ au plus 1 000 000'
		);
		expect(atelier('.bêta Y 2 5 jusqu’à 5').text).toMatch(/^REFUS: « jusqu’à 5 » : écrire/);
		expect(atelier('.bêta Y 2').text).toMatch(/^REFUS: .*\.bêta Y 2 5/);
	});

	it('tirages refusés, comme Student et le khi-deux (Q-L4-4)', () => {
		expect(atelier('.gamma G 2 3', '.confiance G ; n 50').text).toMatch(
			/^REFUS: .*ne se tire pas encore ici/
		);
	});

	it('la somme : refusée, E et V dites', () => {
		expect(atelier('.gamma X 2 3', '.bêta Y 2 5', 'S = X + Y').text).toMatch(
			/^REFUS: Je ne sais pas encore donner la loi de cette somme ; E\(S\) = E\(X\) \+ E\(Y\) = 20\/21/
		);
	});

	it('.approcher G par N : la loi normale de même E et V', () => {
		const { text } = atelier('.gamma G 100 1', '.approcher G par N');
		expect(text).toMatch(/^G suit Γ\(100 ; 1\), approchée par N\(100 ; 100\)/);
	});

	it('le catalogue : rubrique probabilités, noms français', () => {
		const names = commandCatalog(new WebReplEngine())
			.filter((command) => command.section === 'probabilites')
			.map((command) => command.french);
		expect(names).toEqual(expect.arrayContaining(['fisher', 'gamma', 'bêta']));
	});
});

describe('dans pnpm math', () => {
	it('la phrase et les lignes du dessin', () => {
		expect(terminal('.gamma G 2 3 P(G ⩽ 1)')).toBe(
			'G suit Γ(2 ; 3)\nE(G) = 2/3 ≈ 0,67\nV(G) = 2/9 ≈ 0,22\nσ(G) ≈ 0,47\nP(G ⩽ 1) ≈ 0,801'
		);
		expect(terminal('G ~ Γ(2 ; 3)', 'P(G > 1)')).toBe('P(G > 1) ≈ 0,199');
	});
});
