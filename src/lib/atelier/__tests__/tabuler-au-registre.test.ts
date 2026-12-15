/**
 * `.tabuler` au registre (registre-reference, étape C, PR C8c).
 *
 * Phase 0 validée par David (C8 le 2026-12-03, C8c le 2026-12-05, « je valide ») :
 * le registre tabule une fonction ou une suite et répond le tableau en texte et
 * rangé (C8c-N1 à N3, Q-C8-4, Q-C8-6) ; une image qui n'est pas un décimal reçoit
 * son arrondi (Q-C8c-1) ; sans pas, 1 (Q-C8c-2) ; une suite sans bornes, dix rangs
 * (Q-C8c-3) ; bornes et pas valués (Q-C8c-4) ; `f'` se tabule, `f⁻¹` dit quoi faire.
 * L'Atelier garde son geste : formules dans la grille.
 *
 * Rouge avant le code, par la sonde (journal, « PR C8c — phase 0 ») : le registre et
 * `pnpm math` répondaient « Commande inconnue : .tabulate » à toutes ces lignes ;
 * l'Atelier refusait `de -2 à 3`, `à a`, `à π`, `f'`.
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
	'f(x) = x^2',
	'g(x) = 1/x',
	'r(x) = sqrt(x)',
	'h(x) = k x',
	'q(x) = x^2 sur [0 ; 30]',
	't(x) = sin(x)',
	'w(x) = a x + 1',
	'p(x) = x + 1 pour x < 0 ; x^2 sinon',
	'u(n) = 2n+1',
	'v(n+1) = 2v(n)+1',
	'v(0) = 3',
	's(n+1) = s(n)+2',
	's(1) = 5'
];

const A = 0;
const B = 1;

function session(): CalcSession {
	const made: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine(), seed: () => 1 };
	for (const step of SETUP) {
		const result = runInput(made, step);
		if (result.kind === 'refus') throw new Error(`${step} : ${result.message}`);
	}
	return made;
}

/** Le registre seul, par sa porte, avec le contexte de l'Atelier. */
function registry(line: string, made = session()) {
	return made.engine.executeTyped(resolveCommand(line), calculationContextOf(made.atelier.memory));
}

function inRegistry(line: string): string {
	const result = registry(line);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

/** L'Atelier : la phrase, ou « REFUS: … » ; et la session, pour lire la grille. */
function inAtelier(line: string) {
	const made = session();
	const result = runInput(made, line);
	const text =
		result.kind === 'refus'
			? `REFUS: ${result.message}`
			: result.kind === 'commande'
				? result.output
				: result.kind;
	return { text, atelier: made.atelier };
}

function shown(atelier: Atelier, column: number, row: number): string {
	const value = atelier.cellValue(column, row);
	if (value.kind === 'number') return value.shown;
	if (value.kind === 'error') return `erreur : ${value.message}`;
	return value.kind;
}

/** Les deux colonnes du tableau, ligne par ligne : `0 → 0`. */
function grid(atelier: Atelier): string[] {
	const rows: string[] = [];
	for (let row = 1; shown(atelier, A, row) !== 'empty'; row++) {
		rows.push(`${shown(atelier, A, row)} → ${shown(atelier, B, row)}`);
	}
	return rows;
}

describe('le registre répond le tableau en texte (C8c-N1, Q-C8c-1)', () => {
	it('une ligne de tête, puis une ligne par abscisse, écrite comme tapée seule', () => {
		expect(inRegistry('.tabuler f de 0 à 2 pas 0,5').split('\n')).toEqual([
			'Tableau de f, de 0 à 2 pas 0,5 (5 lignes)',
			'f(0) = 0',
			'f(0,5) = 0,25',
			'f(1) = 1',
			'f(1,5) = 2,25',
			'f(2) = 4'
		]);
	});

	it('une image qui n’est pas un décimal reçoit son arrondi ; une fraction reste exacte', () => {
		expect(inRegistry('.tabuler t de 0 à 2')).toContain('t(1) = sin(1) ≈ 0,8415');
		expect(inRegistry('.tabuler r de 0 à 2')).toContain('r(2) = sqrt(2) ≈ 1,4142');
		const thirds = inRegistry('.tabuler f de 0 à 1 pas 1/3').split('\n');
		expect(thirds).toContain('f(1/3) = 1/9');
		expect(thirds).toContain('f(2/3) = 4/9');
		expect(inRegistry('.tabuler g de -2 à -1')).toContain('g(-2) = -1/2');
	});

	it('une image sans valeur : la ligne le dit, le tableau continue (C8c-L2)', () => {
		expect(inRegistry('.tabuler g de -1 à 1').split('\n')).toEqual([
			'Tableau de g, de -1 à 1 pas 1 (3 lignes)',
			'g(-1) = -1',
			'g(0) : pas de valeur (division par zéro)',
			'g(1) = 1'
		]);
		expect(inRegistry('.tabuler r de -1 à 0')).toContain(
			'r(-1) : pas de valeur (le résultat n’est pas un nombre réel)'
		);
	});

	it('le pas qui ne tombe pas juste : la note de l’Atelier', () => {
		const result = registry('.tabuler f de 0 à 1 pas 0,3');
		expect(result.output.split('\n').at(-1)).toBe(
			'Le pas ne tombe pas juste sur 1 : le tableau s’arrête à 0,9.'
		);
		expect(result.tabulation?.shortOf).toBe('1');
		expect(registry('.tabuler f de 0 à 2 pas 0,5').tabulation?.shortOf).toBeNull();
	});

	it('par morceaux, paramètre valué', () => {
		expect(inRegistry('.tabuler p de -2 à 2')).toContain('p(-2) = -1');
		expect(inRegistry('.tabuler p de -2 à 2')).toContain('p(2) = 4');
		expect(inRegistry('.tabuler w de 0 à 2')).toContain('w(2) = 5');
	});
});

describe('les lignes rangées (C8c-N3, Q-C8-6)', () => {
	it('abscisse, image, arrondi ; une ligne sans valeur dit pourquoi', () => {
		const table = registry('.tabuler t de 0 à 1').tabulation;
		expect(table).toMatchObject({
			name: 't',
			kind: 'function',
			letter: 'x',
			from: '0',
			to: '1',
			step: '1',
			shortOf: null
		});
		expect(table?.rows[0]).toEqual({ x: { text: '0', value: 0 }, image: { text: '0', value: 0 } });
		expect(table?.rows[1].x).toEqual({ text: '1', value: 1 });
		expect(table?.rows[1].image?.text).toBe('sin(1)');
		expect(table?.rows[1].image?.approximate).toBe('0,8415');
		expect(table?.rows[1].image?.value).toBeCloseTo(Math.sin(1), 9);

		const holes = registry('.tabuler g de 0 à 0').tabulation;
		expect(holes?.rows[0]).toEqual({
			x: { text: '0', value: 0 },
			image: null,
			missing: 'pas de valeur (division par zéro)'
		});
	});

	it('la valeur exacte en LaTeX, sauf pour un décimal (demande de la calculatrice)', () => {
		const thirds = registry('.tabuler f de 0 à 1 pas 1/3').tabulation;
		expect(thirds?.rows[1].x.latex).toMatch(/frac\{1\}\{3\}/);
		expect(thirds?.rows[1].image?.latex).toMatch(/frac\{1\}\{9\}/);
		expect(thirds?.rows[0].x.latex).toBeUndefined();
		const sine = registry('.tabuler t de 1 à 1').tabulation;
		expect(sine?.rows[0].image?.latex).toMatch(/\\sin/);
		expect(
			registry('.tabuler f de 0 à 1 pas 0,5').tabulation?.rows[1].image?.latex
		).toBeUndefined();
	});

	it('à la française : `0,5`, pas `0.5`', () => {
		const table = registry('.tabuler f de 0 à 1 pas 0,5').tabulation;
		expect(table?.step).toBe('0,5');
		expect(table?.rows[1]).toEqual({
			x: { text: '0,5', value: 0.5 },
			image: { text: '0,25', value: 0.25 }
		});
	});
});

describe('les bornes (C8c-L1, Q-C8c-2, Q-C8c-4)', () => {
	it('sans bornes : de −5 à 5, ou l’intervalle fermé de la fonction', () => {
		expect(inRegistry('.tabuler f').split('\n')[0]).toBe(
			'Tableau de f, de -5 à 5 pas 1 (11 lignes)'
		);
		expect(inRegistry('.tabuler q').split('\n')[0]).toBe(
			'Tableau de q, de 0 à 30 pas 3 (11 lignes)'
		);
	});

	it('sans pas, le pas vaut 1, au registre comme dans l’Atelier', () => {
		expect(inRegistry('.tabuler f de -2 à 3').split('\n')[0]).toBe(
			'Tableau de f, de -2 à 3 pas 1 (6 lignes)'
		);
		const { text, atelier } = inAtelier('.tabuler f de -2 à 3');
		expect(text).toBe('Tableau de f écrit dans la grille, colonnes A et B (6 lignes).');
		expect(atelier.cell(A, 2)).toBe('=A1+1');
		expect(grid(atelier).at(-1)).toBe('3 → 9');
	});

	it('une borne ou un pas qui a une valeur compte', () => {
		expect(inRegistry('.tabuler f de 0 à a').split('\n')).toEqual([
			'Tableau de f, de 0 à a pas 1 (3 lignes)',
			'f(0) = 0',
			'f(1) = 1',
			'f(2) = 4'
		]);
		const quarter = inRegistry('.tabuler t de 0 à π pas π/4').split('\n');
		expect(quarter[0]).toBe('Tableau de t, de 0 à π pas π/4 (5 lignes)');
		expect(quarter[2]).toMatch(/^t\(π\/4\) = .+ ≈ 0,7071$/);
		expect(quarter[5]).toMatch(/^t\(π\) = 0$/);
	});

	it('dans l’Atelier, une borne valuée s’écrit en formule, vivante', () => {
		const { text, atelier } = inAtelier('.tabuler f de a à 4');
		expect(text).toBe('Tableau de f écrit dans la grille, colonnes A et B (3 lignes).');
		expect(atelier.cell(A, 1)).toBe('=a');
		expect(grid(atelier)).toEqual(['2 → 4', '3 → 9', '4 → 16']);

		const quarter = inAtelier('.tabuler t de 0 à π pas π/4').atelier;
		expect(quarter.cell(A, 2)).toBe('=A1+(π/4)');
		expect(shown(quarter, B, 3)).toBe('1');
	});

	it('une lettre sans valeur, un mot : refusés', () => {
		expect(inRegistry('.tabuler f de 0 à z')).toBe('REFUS: « z » n’a pas de valeur.');
		expect(inAtelier('.tabuler f de 0 à z').text).toBe('REFUS: « z » n’a pas de valeur.');
		expect(inRegistry('.tabuler f de 0 à abc')).toBe('REFUS: « abc » n’est pas un nombre.');
	});
});

describe('une suite au registre (C8c-N2, Q-C8-4, Q-C8c-3)', () => {
	it('explicite et récurrente, termes exacts', () => {
		expect(inRegistry('.tabuler u de 0 à 3').split('\n')).toEqual([
			'Tableau de u, de 0 à 3 pas 1 (4 lignes)',
			'u(0) = 1',
			'u(1) = 3',
			'u(2) = 5',
			'u(3) = 7'
		]);
		expect(inRegistry('.tabuler v de 30 à 30')).toContain('v(30) = 4294967295');
		expect(registry('.tabuler u de 0 à 3').tabulation).toMatchObject({
			kind: 'sequence',
			letter: 'n'
		});
	});

	it('sans bornes : du premier rang aux dix suivants', () => {
		expect(inRegistry('.tabuler u').split('\n')[0]).toBe(
			'Tableau de u, de 0 à 10 pas 1 (11 lignes)'
		);
		const s = inRegistry('.tabuler s').split('\n');
		expect(s[0]).toBe('Tableau de s, de 1 à 11 pas 1 (11 lignes)');
		expect(s[1]).toBe('s(1) = 5');
	});

	it('un terme sans écriture exacte : son arrondi seul, une fois (K10a du chantier calculatrice)', () => {
		const made = session();
		runInput(made, 'm(n+1) = sqrt(m(n)+2)');
		runInput(made, 'm(0) = 0');
		const result = registry('.tabuler m de 0 à 1', made);
		// Avant : `m(1) = ≈ 1.4142135623731 ≈ 1,4142`
		expect(result.output.split('\n').slice(1)).toEqual(['m(0) = 0', 'm(1) ≈ 1,4142']);
		expect(result.tabulation?.rows[1].image).toMatchObject({
			text: '1,4142',
			approximate: '1,4142',
			approximateOnly: true
		});
		expect(result.tabulation?.rows[1].image?.value).toBeCloseTo(Math.SQRT2, 10);
		expect(result.tabulation?.rows[1].image?.latex).toBeUndefined();
	});

	it('un rang entier, à partir du premier', () => {
		expect(inRegistry('.tabuler u de 0 à 5 pas 0,5')).toBe(
			'REFUS: Le rang avance d’un nombre entier : écris par exemple pas 1.'
		);
		expect(inRegistry('.tabuler u de 0,5 à 5')).toBe(
			'REFUS: Un rang est un nombre entier : écris par exemple de 0 à 10.'
		);
		expect(inRegistry('.tabuler s de 0 à 5')).toBe(
			'REFUS: s commence au rang 1 : le tableau part de 1 au plus tôt.'
		);
	});

	it('l’Atelier continue de refuser une suite', () => {
		expect(inAtelier('.tabuler u de 0 à 5').text).toBe(
			'REFUS: On tabule une fonction : « u » n’en est pas une.'
		);
		expect(inAtelier('.tabuler v').text).toBe(
			'REFUS: On tabule une fonction : « v » n’en est pas une.'
		);
	});
});

describe('la dérivée et la réciproque (« vus » de la phase 0)', () => {
	it('`f′` se tabule, au registre et dans la grille', () => {
		expect(inRegistry(".tabuler f' de 0 à 2").split('\n')).toEqual([
			'Tableau de f′, de 0 à 2 pas 1 (3 lignes)',
			'f′(0) = 0',
			'f′(1) = 2',
			'f′(2) = 4'
		]);
		const { text, atelier } = inAtelier(".tabuler f' de 0 à 2");
		expect(text).toBe('Tableau de f′ écrit dans la grille, colonnes A et B (3 lignes).');
		expect(atelier.cell(B, 1)).toBe("=f'(A1)");
		expect(grid(atelier)).toEqual(['0 → 0', '1 → 2', '2 → 4']);
	});

	it('`f⁻¹` dit quoi faire, qu’elle existe ou non', () => {
		const said =
			'REFUS: La réciproque f⁻¹ ne se tabule pas encore : tabule f, et lis son tableau à l’envers.';
		expect(inRegistry('.tabuler f^-1')).toBe(said);
		expect(inRegistry('.tabuler f⁻¹ de 0 à 2')).toBe(said);
		expect(inAtelier('.tabuler f^-1').text).toBe(said);
		expect(inAtelier('.tabuler f⁻¹').text).toBe(said);
	});
});

describe('les refus, mêmes phrases partout (C8c-E1, C8c-L3)', () => {
	it.each([
		['.tabuler f de 0 à 2 pas 0', 'Le pas doit être positif.'],
		['.tabuler f de 3 à 1', 'La fin doit être après le début.'],
		['.tabuler f de 0', 'Écris par exemple .tabuler f de -2 à 3 pas 0,5 (ou .tabuler f).'],
		['.tabuler', 'Écris par exemple .tabuler f de -2 à 3 pas 0,5 (ou .tabuler f).'],
		[
			'.tabuler x^2 de 0 à 3',
			'On tabule une fonction nommée : définis-la d’abord, par exemple k(x) = x^2, puis .tabuler k de 0 à 3.'
		],
		['.tabuler h', "Le résultat dépend de k : donne-lui une valeur (k = 2) pour l'étudier."],
		['.tabuler z', '« z » n’existe pas : définis-la d’abord, par exemple z(x) = x^2.'],
		['.tabuler a', 'On tabule une fonction : « a » n’en est pas une.']
	])('%s', (line, message) => {
		expect(inRegistry(line)).toBe(`REFUS: ${message}`);
		expect(inAtelier(line).text).toBe(`REFUS: ${message}`);
	});

	it('trop de lignes : au plus 200 ; l’Atelier dit la grille', () => {
		expect(inRegistry('.tabuler f de 0 à 1000')).toBe(
			'REFUS: Ce tableau aurait 1001 lignes, au plus 200 : agrandis le pas.'
		);
		expect(inAtelier('.tabuler f de 0 à 1000').text).toBe(
			'REFUS: Ce tableau aurait 1001 lignes, la grille en a 200 : agrandis le pas.'
		);
		expect(inRegistry('.tabuler f de 0 à 1 pas 0,0000001')).toBe(
			'REFUS: Ce tableau aurait plus de 10 000 lignes, au plus 200 : agrandis le pas.'
		);
	});

	it('un refus n’écrit rien dans la grille', () => {
		const { atelier } = inAtelier('.tabuler f de 0 à 1000');
		expect(shown(atelier, A, 1)).toBe('empty');
	});
});

describe('sans contexte, et dans `pnpm math` (C8c-E2)', () => {
	it('sans contexte, la fonction n’existe pas', () => {
		const result = new WebReplEngine().executeTyped('.tabulate f');
		expect(result.error?.message).toBe(
			'« f » n’existe pas : définis-la d’abord, par exemple f(x) = x^2.'
		);
	});

	it('`pnpm math` tabule ses fonctions et ses suites', () => {
		const terminal = createSession();
		for (const step of ['f(x) = x^2', 'u(n) = 2n+1']) runLine(terminal, step);
		expect(runLine(terminal, '.tabuler f de 0 à 1 pas 0,5').text.split('\n')).toEqual([
			'Tableau de f, de 0 à 1 pas 0,5 (3 lignes)',
			'f(0) = 0',
			'f(0,5) = 0,25',
			'f(1) = 1'
		]);
		expect(runLine(terminal, '.tabuler u de 0 à 2').text).toContain('u(2) = 5');
	});
});

describe('retours de la revue (C8c)', () => {
	it.each([
		['.tabuler u de 0 à 5 pas 0,5', 'u'],
		['.tabuler u de 0 à 300', 'u'],
		['.tabuler u de 0,5 à 3', 'u'],
		['.tabuler s de 0 à 3', 's']
	])('l’Atelier refuse la suite avant de lire ses bornes : %s', (line, name) => {
		expect(inAtelier(line).text).toBe(
			`REFUS: On tabule une fonction : « ${name} » n’en est pas une.`
		);
	});

	it('une espace dans un champ de la fenêtre « Tabuler » ne coupe pas la commande', () => {
		const made = session();
		expect(made.atelier.tabulate({ name: 'f', from: '0', to: '2', step: '1 / 2' })).toMatchObject({
			ok: true,
			rows: 5
		});
		expect(made.atelier.tabulate({ name: 'f', from: '- 1,5', to: '0', step: '' })).toMatchObject({
			ok: true,
			rows: 2
		});
	});

	it('une mesure compte dans la fenêtre comme dans Calcul ; la note et la grille gardent la saisie', () => {
		const figure = () => {
			const made = session();
			for (const step of ['A = (0;0)', 'B = (4;0)', 'E = (1;2)']) runInput(made, step);
			return made;
		};
		const card = figure();
		expect(card.atelier.tabulate({ name: 'f', from: '0', to: 'AB', step: '' })).toMatchObject({
			ok: true,
			rows: 5
		});

		const fromMeasure = figure();
		const written = runInput(fromMeasure, '.tabuler f de AB à 6');
		expect(written.kind).toBe('commande');
		expect(fromMeasure.atelier.cell(A, 1)).toBe('4');

		const note = runInput(figure(), '.tabuler f de 0 à AE');
		expect(note.kind === 'commande' ? note.output : '').toContain(
			'Le pas ne tombe pas juste sur AE : le tableau s’arrête à 2.'
		);
	});

	it('une borne qui définit ou commande est refusée, sans rien laisser derrière', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('.tabulate f de g(x)=7 à 8').success).toBe(false);
		expect(engine.executeTyped('g(2)').output).not.toBe('7');
		expect(inRegistry('.tabuler f de 0 à .decimal')).toBe(
			'REFUS: « .decimal » n’est pas un nombre.'
		);
	});
});
