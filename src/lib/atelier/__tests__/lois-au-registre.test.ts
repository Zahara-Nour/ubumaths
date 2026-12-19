/**
 * Les lois au registre (registre-reference, étape C, PR C8b).
 *
 * Phase 0 validée par David le 2026-12-03 (C8-N1, C8-N3, C8-L3, C8-E2, C8-E3) ;
 * Q-C8-1 (a) : `n` et `p` valués comptent ; Q-C8-2 (a) : la réponse en texte, ce
 * sont les lignes du dessin ; Q-C8-3 (a) : la loi retenue vaut aussi dans
 * `pnpm math`, gardée à côté des objets et rendue dans le contexte ; Q-C8-6 (a) :
 * les grandeurs rangées (`quantities`), à côté du texte.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

const SETUP = [
	'a = 2',
	'm = 10',
	'p = 0,3',
	'f(x) = x^2',
	'u(n) = 2n+1',
	'b = c + 1',
	'A = (0 ; 0)',
	'C = (3 ; 4)'
];
const RECURRENCE = ['v(n+1) = 2v(n)+1', 'v(0) = 3'];

function session(): CalcSession {
	const atelier = new Atelier();
	atelier.create({ kind: 'list', name: 'L', definition: '1 ; 2 ; 3' });
	const made: CalcSession = { atelier, engine: new WebReplEngine(), seed: () => 1 };
	for (const step of [...SETUP, ...RECURRENCE]) runInput(made, step);
	return made;
}

/** La dernière réponse de l'Atelier : le texte, ou « REFUS: … » ; et son dessin. */
function inAtelier(...lines: string[]) {
	const made = session();
	let result = runInput(made, lines[0]);
	for (const line of lines.slice(1)) result = runInput(made, line);
	if (result.kind === 'refus') return { text: `REFUS: ${result.message}`, chart: undefined };
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return { text: result.output, chart: 'chart' in result ? result.chart : undefined };
}

/** Le registre seul, par sa porte, avec le contexte de l'Atelier. */
function registry(line: string, made = session()) {
	return made.engine.executeTyped(resolveCommand(line), calculationContextOf(made.atelier.memory));
}

function inRegistry(line: string): string {
	const result = registry(line);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

function inTerminal(...lines: string[]): string {
	const terminal = createSession();
	for (const step of ['a = 2', 'm = 10', 'p = 0,3']) runLine(terminal, step);
	let text = '';
	for (const line of lines) text = runLine(terminal, line).text;
	return text;
}

const NO_LAW = (variable: string) =>
	`${variable} n’a pas de loi : définis-la avec une commande de loi (.binomiale, .geometrique, .uniforme, .exponentielle, .normale, .poisson, .student, .khideux, .fisher, .gamma, .bêta, .hypergéométrique, .loi), par exemple .normale ${variable} 0 1`;

describe('une loi répond en texte les lignes de son dessin (C8-N3, Q-C8-2)', () => {
	it.each([
		['.binomiale X 10 0,3', ['X suit B(10 ; 0,3)', 'E(X) = 3', 'V(X) = 2,1', 'σ(X) ≈ 1,45']],
		[
			'.binomiale X 10 0,3 P(X ⩽ 4)',
			['X suit B(10 ; 0,3)', 'E(X) = 3', 'V(X) = 2,1', 'σ(X) ≈ 1,45', 'P(X ⩽ 4) ≈ 0,850']
		],
		[
			'.binomiale X 10 0,3 P(X <= 4) ; intervalle 0,95 ; seuil P(X ⩽ k) ⩾ 0,95',
			[
				'X suit B(10 ; 0,3)',
				'E(X) = 3',
				'V(X) = 2,1',
				'σ(X) ≈ 1,45',
				'I = [0 ; 6] : P(X ∈ I) ≈ 0,989 ⩾ 0,95',
				'a et b choisis pour que P(X < a) ⩽ 0,025 et P(X > b) ⩽ 0,025',
				'plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 5 (P(X ⩽ 5) ≈ 0,953)',
				'P(X ⩽ 4) ≈ 0,850'
			]
		],
		[
			'.binomiale X 10 1/3 P(X = 2)',
			[
				'X suit B(10 ; 1/3)',
				'E(X) = 10/3 ≈ 3,33',
				'V(X) = 20/9 ≈ 2,22',
				'σ(X) ≈ 1,49',
				'P(X = 2) ≈ 0,195'
			]
		],
		[
			'.géométrique X 0,2 P(X ⩽ 3)',
			['X suit G(0,2)', 'E(X) = 5', 'V(X) = 20', 'σ(X) ≈ 4,47', 'P(X ⩽ 3) = 0,488']
		],
		[
			'.uniforme X 1 6 P(X ⩽ 3)',
			[
				'X suit la loi uniforme sur {1, …, 6}',
				'E(X) = 7/2 = 3,5',
				'V(X) = 35/12 ≈ 2,92',
				'σ(X) ≈ 1,71',
				'P(X ⩽ 3) = 0,5'
			]
		],
		[
			'.uniforme X [0 ; 10] P(X ⩽ 3)',
			[
				'X suit la loi uniforme sur [0 ; 10]',
				'E(X) = 5',
				'V(X) = 25/3 ≈ 8,33',
				'σ(X) ≈ 2,89',
				'F(x) = x/10 pour x ∈ [0 ; 10] ; 0 avant, 1 après',
				'P(X ⩽ 3) = 3/10 = 0,3'
			]
		],
		[
			'.exponentielle T 0,5 P(T ⩽ 2)',
			[
				'T suit E(0,5)',
				'E(T) = 2',
				'V(T) = 4',
				'σ(T) = 2',
				'F(x) = 1 − e^(−0,5x) pour x ⩾ 0',
				'P(T ⩽ 2) = 1 − e^(−0,5 × 2) = 1 − e^(−1) ≈ 0,632'
			]
		],
		[
			'.normale Y 100 15 P(Y > 130) ; P(|Y - 100| ⩽ 30)',
			[
				'Y suit N(100 ; 225)',
				'E(Y) = 100',
				'V(Y) = 225',
				'σ(Y) = 15',
				'P(Y > 130) ≈ 0,023',
				'P(|Y − 100| ⩽ 30) ≈ 0,954'
			]
		]
	])('%s', (line, lines) => {
		const atelier = inAtelier(line);
		// L'Atelier : la phrase, et le dessin qui porte les autres lignes (C8-N1)
		expect(atelier.text).toBe(lines[0]);
		expect(atelier.chart?.indicators).toEqual(lines.slice(1));
		// Le registre : les mêmes lignes en texte, la même scène, la ligne à retenir
		const answered = registry(line);
		expect(answered.output).toBe(lines.join('\n'));
		expect(answered.chart).toEqual(atelier.chart);
		expect(answered.law?.sentence).toBe(lines[0]);
		expect(inTerminal(line)).toBe(lines.join('\n'));
		// Sans contexte (corpus, `/dev/saisie-naturelle`) : la loi répond aussi (C8-E3)
		expect(new WebReplEngine().executeTyped(resolveCommand(line)).output).toBe(lines.join('\n'));
	});

	it('la porte lit le point comme la virgule, et répond à la française', () => {
		expect(inRegistry('.binomiale X 10 0.3 P(X ⩽ 4)')).toBe(
			inRegistry('.binomiale X 10 0,3 P(X ⩽ 4)')
		);
		expect(inAtelier('.binomiale X 10 0.3').text).toBe('X suit B(10 ; 0,3)');
	});

	// Au-delà de n = 1 000, approchée jusqu'à 1 000 000 (lois-post-bac, L1b)
	it('B(1000 ; 0,3) répond ; au-delà de 1 000 000, le refus (C8-L3)', () => {
		expect(inRegistry('.binomiale X 1000 0,3 P(X ⩽ 300)')).toBe(
			'X suit B(1000 ; 0,3)\nE(X) = 300\nV(X) = 210\nσ(X) ≈ 14,49\nP(X ⩽ 300) ≈ 0,516'
		);
		expect(inRegistry('.binomiale X 1000001 0,3')).toBe('REFUS: B(n ; p) : n au plus 1 000 000');
	});
});

describe('les refus des lois : mêmes phrases dans l’Atelier et au registre (C8-E2)', () => {
	it.each([
		['.binomiale X 10000000 0,3', 'B(n ; p) : n au plus 1 000 000'],
		['.binomiale X 10 1,5', 'B(n ; p) : p est un nombre entre 0 et 1'],
		['.binomiale X 10 a', 'B(n ; p) : p est un nombre entre 0 et 1'],
		['.binomiale X 2,5 0,3', 'B(n ; p) : n est un entier de 1 à 1 000 000'],
		['.binomiale x 10 0,3', 'La variable s’écrit en majuscule : .binomiale X 10 0,3'],
		['.binomiale X 10', 'Écris la commande ainsi : .binomiale X 10 0,3'],
		['.binomiale', 'Écris la commande ainsi : .binomiale X 10 0,3'],
		['.binomiale X 10 0,3 P(Y ⩽ 4)', 'probabilités : « P(Y ⩽ 4) » parle de Y, la variable est X'],
		[
			'.binomiale X 10 0,3 intervalle',
			'« intervalle » sans valeur : écrire par exemple intervalle 0,95'
		],
		[
			'.binomiale X 10 0,3 seuil',
			'« seuil » sans valeur : écrire par exemple seuil P(X > k) ⩽ 0,05'
		],
		[
			'.binomiale X 10 0,3 truc',
			'« truc » : écrire P(X ⩽ 4), intervalle 0,95 ou seuil P(X > k) ⩽ 0,05'
		],
		['.geometrique X 2', 'G(p) : p est un nombre strictement positif, au plus 1'],
		[".geometrique X 0,2 jusqu'à", "« jusqu'à » sans valeur : écrire par exemple jusqu'à 15"],
		// `n` est une lettre réservée : elle n'a jamais de valeur
		['.binomiale X n p', 'B(n ; p) : n est un entier de 1 à 1 000 000'],
		['.uniforme X [0 ; 10[', 'écrire [0 ; 10] avec deux crochets fermés'],
		['.uniforme X 0 ; 10', 'écrire [0 ; 10] avec deux crochets fermés'],
		['.uniforme X 6 1', 'U(a ; b) : les bornes dans l’ordre (a < b)'],
		['.uniforme X 1 2,5', 'U(a ; b) : a et b sont des entiers'],
		['.exponentielle T -1', 'E(λ) : λ est un nombre strictement positif'],
		['.normale Y 0 0', 'σ est un nombre strictement positif'],
		// Une lettre sans valeur, un objet en attente : le paramètre reste tel quel
		['.binomiale X 10 z', 'B(n ; p) : p est un nombre entre 0 et 1'],
		['.binomiale X 10 b', 'B(n ; p) : p est un nombre entre 0 et 1'],
		['.binomiale X f 0,3', 'B(n ; p) : n est un entier de 1 à 1 000 000'],
		// `X suit B(10 ; 0,5)` pose la loi (outil 117) ; l'écriture du cours a ses refus
		['X ~ B(10)', 'Écris la loi ainsi : B(n ; p), par exemple X ~ B(10 ; 0,5)']
	])('%s', (line, message) => {
		expect(inAtelier(line).text).toBe(`REFUS: ${message}`);
		expect(inRegistry(line)).toBe(`REFUS: ${message}`);
		expect(inTerminal(line)).toBe(message);
	});

	it('une commande sur deux lignes ne glisse rien dans le bloc', () => {
		const line = '.binomial X 10 0,3\ndiagramme: non';
		const refused = new WebReplEngine().executeTyped(line);
		expect(refused.success).toBe(false);
		expect(refused.error?.message).toBe('Écris la commande sur une seule ligne');
	});
});

describe('un paramètre qui a une valeur compte (Q-C8-1)', () => {
	it.each([
		['.binomiale X m p', '.binomiale X 10 0,3'],
		['.binomiale X m p P(X ⩽ 4)', '.binomiale X 10 0,3 P(X ⩽ 4)'],
		['.binomiale X 5a 0,3', '.binomiale X 10 0,3'],
		['.binomiale X 2a 1/a', '.binomiale X 4 1/2'],
		['.geometrique X p', '.geometrique X 0,3'],
		['.uniforme X 1 3a', '.uniforme X 1 6'],
		['.uniforme X [0 ; m]', '.uniforme X [0 ; 10]'],
		['.exponentielle T 1/a', '.exponentielle T 1/2'],
		['.normale Y 5m a', '.normale Y 50 2'],
		['.binomiale X f(3)+1 0,3', '.binomiale X 10 0,3'],
		['.binomiale X u(2) 0,3', '.binomiale X 5 0,3'],
		['.binomiale X v(1) 0,3', '.binomiale X 7 0,3'],
		// Revue de C8b : la virgule décimale d'un paramètre calculé, une mesure
		['.binomiale X 10 1-0,7', '.binomiale X 10 0,3'],
		['.binomiale X 10 0,1*3', '.binomiale X 10 0,3'],
		['.normale Y 2,5a 1', '.normale Y 5 1']
	])('%s répond comme %s', (line, written) => {
		const expected = inAtelier(written);
		expect(expected.text).not.toMatch(/^REFUS/);
		const atelier = inAtelier(line);
		expect(atelier.text).toBe(expected.text);
		expect(atelier.chart).toEqual(expected.chart);
		expect(inRegistry(line)).toBe(inRegistry(written));
	});

	// Revue de C8b : une mesure, lue par l'Atelier avant le registre (Q-C7-1), comme `.stats AC ; 3`
	it.each([
		['.binomiale X AC 0,5', '.binomiale X 5 0,5'],
		['.normale Y AC 1', '.normale Y 5 1'],
		['.uniforme X [0 ; AC]', '.uniforme X [0 ; 5]']
	])('%s répond comme %s dans l’Atelier', (line, written) => {
		const expected = inAtelier(written);
		expect(expected.text).not.toMatch(/^REFUS/);
		expect(inAtelier(line)).toEqual(expected);
	});

	it('dans pnpm math aussi', () => {
		expect(inTerminal('.binomiale X m p')).toBe(inTerminal('.binomiale X 10 0,3'));
		expect(inTerminal('.binomiale X 10 1-0,7')).toBe(inTerminal('.binomiale X 10 0,3'));
	});

	// Revue de C8b : la loi écrivait `B(10 ; 0,707106781187)`, `E(X) = 7,07…` comme exacts
	it.each([
		['.binomiale X 10 1/sqrt(2)', '« 1/sqrt(2) »', '0,7071'],
		['.exponentielle T ln(2)/5', '« ln(2)/5 »', '0,1386'],
		['.uniforme X [0 ; π]', '« π »', '3,142'],
		['.normale Y 0 sqrt(2)', '« sqrt(2) »', '1,414']
	])(
		'%s : un paramètre seulement approché est refusé, sa valeur approchée proposée',
		(line, cited, rounded) => {
			const refusal = `REFUS: ${cited} n’est ni un décimal ni une fraction : écris une valeur approchée, par exemple ${rounded}`;
			expect(inAtelier(line).text).toBe(refusal);
			expect(inRegistry(line)).toBe(refusal);
		}
	);

	it('un paramètre calculé écrit avec des espaces : le dire', () => {
		const refusal = 'REFUS: Écris chaque paramètre sans espace, par exemple 1-p';
		expect(inAtelier('.binomiale X 10 1 - p').text).toBe(refusal);
		expect(inRegistry('.binomiale X 10 1 - p')).toBe(refusal);
	});

	it('la loi retenue porte les valeurs du moment', () => {
		expect(inAtelier('.binomiale X m p', 'p = 0,9', 'P(X ⩽ 3)').text).toBe('P(X ⩽ 3) ≈ 0,650');
	});

	it('la valeur d’un paramètre ne laisse rien au registre', () => {
		const made = session();
		registry('.binomiale X 5a 0,3', made);
		expect(registry('.stats 1 ; 2', made).output).toBe(registry('.stats 1 ; 2').output);
		expect(made.engine.executeTyped('1/3', calculationContextOf(made.atelier.memory)).output).toBe(
			'1/3'
		);
	});
});

describe('la loi retenue (Q-C8-3)', () => {
	it.each([
		[['.binomiale X 10 0,3', 'P(X ⩽ 3)'], 'P(X ⩽ 3) ≈ 0,650'],
		[['.binomiale X 10 0,3', 'P(X <= 3)'], 'P(X ⩽ 3) ≈ 0,650'],
		[['.binomiale X 10 0,3', 'P(X\\leqslant 3)'], 'P(X ⩽ 3) ≈ 0,650'],
		[['.binomiale X 10 0,3', 'P(2 ⩽ X ⩽ 5)'], 'P(2 ⩽ X ⩽ 5) ≈ 0,803'],
		[['.binomiale X 10 0,3', 'P(X > 5 | X > 2)'], 'P(X > 5 | X > 2) ≈ 0,077'],
		// Une nouvelle loi de X remplace l'ancienne ; une ligne refusée ne touche à rien
		[['.binomiale X 10 0,3', '.geometrique X 0,2', 'P(X ⩽ 3)'], 'P(X ⩽ 3) = 0,488'],
		[['.binomiale X 10 0,3', '.binomiale X 10 5', 'P(X ⩽ 3)'], 'P(X ⩽ 3) ≈ 0,650'],
		[['.normale Y 0 1', 'P(Y ⩽ 1,96)'], 'P(Y ⩽ 1,96) ≈ 0,975'],
		[['.normale Y 0 1', 'P(|Y| ⩽ 1,96)'], 'P(|Y| ⩽ 1,96) ≈ 0,950'],
		[['.normale Y 0 1', 'P(Y ⩽ 1{,}96)'], 'P(Y ⩽ 1,96) ≈ 0,975'],
		[['.exponentielle T 0,5', 'P(T ⩽ 2)'], 'P(T ⩽ 2) = 1 − e^(−0,5 × 2) = 1 − e^(−1) ≈ 0,632'],
		[['.uniforme X [0 ; 10]', 'P(X ⩽ 2,5)'], 'P(X ⩽ 2,5) = 1/4 = 0,25']
	])('%j → %s', (lines, answer) => {
		expect(inAtelier(...lines).text).toBe(answer);
		expect(inTerminal(...lines)).toBe(answer);
	});

	it.each([
		[['P(X ⩽ 3)'], NO_LAW('X')],
		[['.binomiale X 10 0,3', 'P(Y ⩽ 3)'], NO_LAW('Y')],
		[
			['.binomiale X 10 0,3', 'P(x ⩽ 3)'],
			'x n’a pas de loi : une variable aléatoire s’écrit en majuscule, par exemple P(X ⩽ 3)'
		],
		[
			['.binomiale X 10 0,3', 'P(2X ⩽ 3)'],
			'Seuls les événements de la forme P(X ⩽ a), P(a ⩽ X ⩽ b), P(|X − m| ⩽ a) et P(A | B) (par exemple P(X > a | X > b)) sont pris en charge.'
		]
	])('%j : refus', (lines, message) => {
		expect(inAtelier(...lines).text).toBe(`REFUS: ${message}`);
		expect(inTerminal(...lines)).toBe(message);
	});

	it('le registre ne retient rien : il rend la ligne de tête, l’outil la garde', () => {
		const made = session();
		const answered = registry('.binomiale X 10 0,3', made);
		expect(answered.law).toEqual({
			variable: 'X',
			head: 'X ~ B(10 ; 0,3)',
			sentence: 'X suit B(10 ; 0,3)'
		});
		// Rien n'est retenu : ni au registre, ni dans la mémoire que l'outil n'a pas servie
		expect(registry('P(X ⩽ 3)', made).error?.message).toBe(NO_LAW('X'));
		// L'outil la garde à côté de ses objets : le contexte la rend
		made.atelier.memory.rememberLaw('X', answered.law!.head);
		expect(registry('P(X ⩽ 3)', made).output).toBe('P(X ⩽ 3) ≈ 0,650');
		// Sans contexte : pas de loi
		expect(made.engine.executeTyped('P(X ⩽ 3)').error?.message).toBe(NO_LAW('X'));
	});

	it('la loi vit à côté des objets : ni nom pris, ni ligne dans .objets', () => {
		const terminal = createSession();
		runLine(terminal, '.binomiale X 10 0,3');
		expect(runLine(terminal, '.objets').text).toBe('Aucun objet.');
		expect(terminal.memory.names).toEqual([]);
		expect(terminal.memory.lawOf('X')).toBe('X ~ B(10 ; 0,3)');
	});

	it('`P(x)<3` n’est pas un événement', () => {
		expect(inAtelier('P(x)<3').text).toBe('Px<3');
	});
});

describe('les grandeurs rangées d’une loi (Q-C8-6)', () => {
	it('E, V, σ et chaque probabilité, à côté du texte', () => {
		const answered = registry('.binomiale X 10 1/3 P(X = 2) ; P(X ⩽ 10)');
		// `value` et `fraction` sans arrondi, le texte arrondi comme le dessin (K12a de la calculatrice)
		expect(answered.quantities).toEqual([
			{
				id: 'expectation',
				label: 'E(X)',
				value: 10 / 3,
				text: '3,33',
				exact: false,
				fraction: '10/3'
			},
			{
				id: 'variance',
				label: 'V(X)',
				value: 20 / 9,
				text: '2,22',
				exact: false,
				fraction: '20/9'
			},
			{ id: 'deviation', label: 'σ(X)', value: Math.sqrt(20 / 9), text: '1,49', exact: false },
			{
				id: 'probability1',
				label: 'P(X = 2)',
				value: 1280 / 6561,
				text: '0,195',
				exact: false,
				fraction: '1280/6561'
			},
			{ id: 'probability2', label: 'P(X ⩽ 10)', value: 1, text: '1', exact: true, fraction: '1' }
		]);
	});

	it('l’intervalle et le seuil', () => {
		const answered = registry('.binomiale X 10 0,3 intervalle 0,95 ; seuil P(X ⩽ k) ⩾ 0,95');
		const byId = new Map(answered.quantities?.map((quantity) => [quantity.id, quantity]));
		expect(byId.get('variance')).toEqual({
			id: 'variance',
			label: 'V(X)',
			value: 2.1,
			text: '2,1',
			exact: true,
			fraction: '21/10'
		});
		expect(byId.get('intervalLow')?.value).toBe(0);
		expect(byId.get('intervalHigh')?.value).toBe(6);
		expect(byId.get('intervalProbability')?.text).toBe('0,989');
		expect(byId.get('threshold')?.value).toBe(5);
		expect(byId.get('thresholdProbability')).toMatchObject({ label: 'P(X ⩽ 5)', text: '0,953' });
	});

	it('une écriture exacte avant la valeur approchée, un nombre négatif, une loi à densité', () => {
		const uniform = registry('.uniforme X [0 ; 10] P(X ⩽ 3)').quantities;
		expect(uniform?.find((quantity) => quantity.id === 'probability1')).toEqual({
			id: 'probability1',
			label: 'P(X ⩽ 3)',
			value: 0.3,
			text: '0,3',
			exact: true,
			fraction: '3/10'
		});
		const exponential = registry('.exponentielle T 0,5 P(T ⩽ 2) ; P(T = 2)').quantities;
		expect(exponential?.map((quantity) => [quantity.id, quantity.text, quantity.exact])).toEqual([
			['expectation', '2', true],
			['variance', '4', true],
			['deviation', '2', true],
			['probability1', '0,632', false],
			['probability2', '0', true]
		]);
		const normal = registry('.normale Y -5 1').quantities;
		expect(normal?.[0]).toMatchObject({ id: 'expectation', value: -5, text: '−5', fraction: '-5' });
	});

	it('`P(X ⩽ 3)` tapé seul : sa grandeur', () => {
		const made = session();
		made.atelier.memory.rememberLaw('X', 'X ~ B(10 ; 0,3)');
		expect(registry('P(X ⩽ 3)', made).quantities).toEqual([
			{
				id: 'probability1',
				label: 'P(X ⩽ 3)',
				value: 0.6496107184,
				text: '0,650',
				exact: false,
				fraction: '406006699/625000000'
			}
		]);
	});
});

describe('les valeurs sans arrondi des lois binomiale et géométrique (K12a de la calculatrice)', () => {
	it('une probabilité que le dessin écrit 0,000 garde sa valeur', () => {
		const tiny = registry('.binomiale X 10 0,3 P(X = 10)').quantities?.find(
			(quantity) => quantity.id === 'probability1'
		);
		expect(tiny).toEqual({
			id: 'probability1',
			label: 'P(X = 10)',
			value: 0.0000059049,
			// Jamais « 0,000 » (lois-post-bac, L1b, phase 0 § 3)
			text: '5,9 × 10⁻⁶',
			exact: false,
			fraction: '59049/10000000000'
		});
	});

	it('le seuil et l’intervalle : la probabilité au k trouvé', () => {
		const byId = new Map(
			registry('.binomiale X 10 0,3 intervalle 0,95 ; seuil P(X ⩽ k) ⩾ 0,95').quantities?.map(
				(quantity) => [quantity.id, quantity]
			)
		);
		expect(byId.get('thresholdProbability')).toMatchObject({
			text: '0,953',
			fraction: '4763255063/5000000000'
		});
		expect(byId.get('intervalProbability')?.fraction).toMatch(/^\d+\/\d+$/);
		expect(byId.get('intervalProbability')?.value).toBeCloseTo(0.9894, 4);
	});

	it('la loi géométrique, et une probabilité tapée seule', () => {
		const quantities = registry('.geometrique X 0,2 seuil P(X ⩽ k) ⩾ 0,95').quantities;
		expect(quantities?.find((quantity) => quantity.id === 'thresholdProbability')).toMatchObject({
			fraction: '5835080169/6103515625'
		});
		const made = session();
		made.atelier.memory.rememberLaw('Y', 'Y ~ G(0,2)');
		expect(registry('P(Y = 2) ; E(Y)', made).quantities).toEqual([
			{
				id: 'probability1',
				label: 'P(Y = 2)',
				value: 0.16,
				text: '0,16',
				exact: true,
				fraction: '4/25'
			},
			{ id: 'expectation', label: 'E(Y)', value: 5, text: '5', exact: true, fraction: '5' }
		]);
	});

	it('n = 1 000 : le flottant seul, sans fraction géante', () => {
		const quantity = registry('.binomiale X 1000 0,3 P(X ⩽ 300)').quantities?.find(
			(entry) => entry.id === 'probability1'
		);
		expect(quantity?.fraction).toBeUndefined();
		expect(quantity?.value).toBeCloseTo(0.5155, 3);
	});
});

describe('une série dit quoi écrire à la place d’une fonction ou d’une suite', () => {
	it.each([
		['.stats f ; 3', 'f est une fonction : écris une image, comme f(2)'],
		['.stats u ; 3', 'u est une suite : écris un terme, comme u(5)'],
		['.stats v', 'v est une suite : écris un terme, comme v(5)'],
		['.ajustement 1 ; 2 : 3 ; 4 en x = f', 'f est une fonction : écris une image, comme f(2)'],
		// Une lettre libre : la phrase d'avant
		['.stats z ; 3', '« z » n’a pas de valeur.']
	])('%s', (line, message) => {
		expect(inAtelier(line).text).toBe(`REFUS: ${message}`);
		expect(inRegistry(line)).toBe(`REFUS: ${message}`);
	});

	it('un terme, une image : des valeurs comme les autres', () => {
		expect(inRegistry('.stats f(2) ; v(1)')).toBe(inRegistry('.stats 4 ; 7'));
	});
});
