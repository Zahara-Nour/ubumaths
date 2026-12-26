/**
 * Les commandes de `pnpm math` par LA conduite de l'Atelier (registre-reference,
 * étape D, PR D2) : `runInput`, sans écran. La réponse de l'Atelier fait foi, mot
 * pour mot, sauf ce que l'écran seul sert (Q-D2) ; `.aide` est celle de l'Atelier
 * (Q-D5) ; les phrases communes ne disent plus « dans l'atelier » (Q-D3).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '#lib/atelier/calcul.ts';
import { createSession, runLine } from '../session';

// =============================================================================
// Functions
// =============================================================================

/** Ce que l'Atelier écrit d'une ligne ; `null` pour une définition. */
function atelierText(session: CalcSession, line: string): string | null {
	const result = runInput(session, line);
	if (result.kind === 'calcul' || result.kind === 'commande') return result.output;
	if (result.kind === 'refus') return result.message;
	return null;
}

/** Jouer les lignes dans `pnpm math` ; le texte de la dernière. */
function last(...lines: string[]): string {
	const session = createSession();
	return lines.map((line) => runLine(session, line).text).at(-1) ?? '';
}

/** Jouer les lignes des deux côtés ; le texte de `pnpm math` et celui de l'Atelier. */
function both(...lines: string[]): { terminal: string; atelier: string | null } {
	const atelier: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	const session = createSession();
	let terminal = '';
	let expected: string | null = null;
	for (const line of lines) {
		expected = atelierText(atelier, line);
		terminal = runLine(session, line).text;
	}
	return { terminal, atelier: expected };
}

// =============================================================================
// Tests
// =============================================================================

describe('les commandes passent par la conduite : la réponse de l’Atelier', () => {
	it.each([
		[['.valeurs']],
		[['.fonctions']],
		[['a = 2', '.valeurs']],
		[['f(x) = x^2', '.fonctions']],
		[['.frequences']],
		[['.quitte']],
		[['.mode décimal']],
		[['.dériver x^3']],
		[['f(x) = x^2', '.évaluer f en x=3']],
		[['f(x) = 1/x', '.limite f en +inf']],
		[['.signe x-1']],
		// Une construction que l'Atelier ne sait pas encore faire : la phrase sans lieu
		[['A = (0;0)', 'B = (4;0)', 'M = mediatrice(A, B)']]
	])('%j', (lines) => {
		const { terminal, atelier } = both(...lines);
		expect(terminal).toBe(atelier);
	});

	it('`.s x+x` : le raccourci du catalogue (simplifier), pas celui du registre', () => {
		expect(last('.s x+x')).toBe('Simplified: 2x');
	});

	it('les écritures pour d’autres outils sont retirées, sauf des commandes d’écriture', () => {
		expect(last('.simplifier x+x')).toBe('Simplified: 2x');
		expect(last('.empreinte x')).toBe('Hash: V(x)');
	});
});

describe('Q-D2 — l’écran seul : refusé d’une phrase', () => {
	it.each([
		['.simuler L M 100', ".simuler : seulement dans l'Atelier."],
		['.simuler', ".simuler : seulement dans l'Atelier."],
		['.frequence L', ".fréquence : seulement dans l'Atelier."],
		['.echantillons', ".échantillons : seulement dans l'Atelier."],
		['.croiser L M', ".croiser : seulement dans l'Atelier."],
		['.filtrer L = 1', ".filtrer : seulement dans l'Atelier."],
		['.comparer L M', ".comparer : seulement dans l'Atelier."],
		['.relever AM quand M va de 0 à 1', ".relever : seulement dans l'Atelier."],
		['.exporter', ".exporter : seulement dans l'Atelier."]
	])('%s', (line, refusal) => {
		expect(last(line)).toBe(refusal);
	});

	it('l’Atelier, lui, les sert', () => {
		const atelier: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
		expect(atelierText(atelier, '.simuler')).not.toContain('seulement');
		expect(atelierText(atelier, '.exporter a')).toContain('télécharge');
	});

	it('`.tabuler` n’en est pas : sans grille, le tableau en texte', () => {
		expect(last('f(x) = x^2', '.tabuler f de 0 à 2')).toBe(
			'Tableau de f, de 0 à 2 pas 1 (3 lignes)\nf(0) = 0\nf(1) = 1\nf(2) = 4'
		);
		expect(last('.tabuler f de 0 à 2')).toBe(
			'« f » n’existe pas : définis-la d’abord, par exemple f(x) = x^2.'
		);
	});

	it('une loi : la phrase, puis ses indicateurs (la scène ne se voit pas)', () => {
		expect(last('.binomiale X 10 0,3').split('\n')).toEqual([
			'X suit B(10 ; 0,3)',
			'E(X) = 3',
			'V(X) = 2,1',
			'σ(X) ≈ 1,45'
		]);
		expect(last('.binomiale X 10 0,3', 'P(X=2)')).toBe('P(X = 2) ≈ 0,233');
	});
});

describe('Q-D5 — `.aide` : celle de l’Atelier, précédée des mots de la session', () => {
	it.each(['.aide', '.h', '.help'])('%s', (line) => {
		const help = last(line);
		expect(help).toMatch(/^Dans pnpm math :\n/);
		expect(help).toContain('\n\nCommandes disponibles\n');
		expect(help).not.toContain('MathAST CAS');
		expect(help).toContain('.tabuler');
	});

	it('sans les commandes de l’écran seul', () => {
		const help = last('.aide');
		for (const word of ['.simuler', '.croiser', '.filtrer', '.comparer', '.relever', '.exporter']) {
			expect(help).not.toContain(word);
		}
	});

	it('`.aide dev` : la liste du développeur, sans les mots de la session', () => {
		expect(last('.aide dev')).toMatch(/^MathAST CAS/);
	});
});

describe('Q-D3 — les phrases communes sans « dans l’atelier »', () => {
	it.each([
		[['.réciproque z'], "« z » n'existe pas."],
		[['a = 2', '.dériver a^2 pour a'], 'a vaut déjà 2 : efface a avant.'],
		[['a = 2', '.évaluer a*x en a=1'], 'a vaut déjà 2 : retire « a=1 », ou efface a avant.']
	])('%j', (lines, sentence) => {
		const { terminal, atelier } = both(...lines);
		expect(terminal).toBe(sentence);
		expect(atelier).toBe(sentence);
	});
});

describe('les commandes de l’ancien sac : ce qu’on tape à la place (Q-B5)', () => {
	it.each([
		['.def f(x) = x', 'un objet se définit en l’écrivant'],
		['.clear', 'un objet se supprime par son nom']
	])('%s', (line, part) => {
		expect(last(line)).toContain(part);
	});
});

describe('après D1 — l’écriture d’un objet défini', () => {
	it('une grandeur : comme sa réponse', () => {
		expect(last('d = 5 km')).toBe('d = 5 km');
		expect(last('t = 2 h 30 min')).toBe('t = 2 h 30 min');
		expect(last('w = 90°')).toBe('w = 90°');
	});

	it('`.valeurs` aussi, dans l’Atelier comme dans `pnpm math`', () => {
		const { terminal, atelier } = both('d = 5 km', 't = 2 h 30 min', '.valeurs');
		expect(terminal).toBe('Tes valeurs :\n  d = 5 km\n  t = 2 h 30 min');
		expect(atelier).toBe(terminal);
	});

	it('un point donné par ses coordonnées : comme sa réponse', () => {
		expect(last('A = (0;0)')).toBe('A(0 ; 0)');
		expect(last('A = (0;0)', 'A')).toBe('A(0 ; 0)');
		expect(last('B = (1,5 ; -2)', '.objets')).toBe('B(1,5 ; -2)');
		// Le « ; » hors parenthèses coupe (revue de D2)
		expect(last('C = (sqrt(2) ; 1)')).toBe('C(sqrt(2) ; 1)');
		expect(last('D = (2/3 ; (1+2))')).toBe('D(2/3 ; (1+2))');
	});

	it('un point construit garde sa construction', () => {
		expect(last('A = (0;0)', 'B = (4;0)', 'I = milieu(A, B)')).toBe('I = milieu(A, B)');
	});

	it('une récurrence sans premier terme : celui de la carte, qui calcule (0)', () => {
		expect(last('u(n+1) = 2u(n)')).toBe('u(n+1) = 2u(n) avec u(0) = 0');
		expect(last('u(n+1) = 2u(n)', 'u(5)')).toBe('0');
	});
});
