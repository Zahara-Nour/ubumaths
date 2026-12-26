/**
 * K10a du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « K10 —
 * phase 0 », validée par David le 2026-12-06) : les suites tapées dans Calculs
 * (Q-K10-2 (a)), au lycée, quand l'application Suites est là. Les lignes sont
 * écrites comme les rend le champ MathLive (LaTeX).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import {
	createNameMemory,
	nameChipsOf,
	removeName,
	restoreNames,
	savedNamesOf,
	type NameMemory
} from '../names';
import type { AppId, Preset } from '../presets';

const engine = createCalculsEngine();

interface Run {
	readonly memory: NameMemory;
	(latex: string, options?: { replace?: boolean }): CalculsOutcome;
}

function calculator(
	preset: Preset = 'lycee',
	apps?: readonly AppId[],
	memory: NameMemory = createNameMemory()
): Run {
	const run = (latex: string, options: { replace?: boolean } = {}) =>
		runCalculsLine(latex, {
			engine,
			preset,
			memory,
			angleUnit: preset === 'college' ? 'deg' : 'rad',
			ans: null,
			...(apps !== undefined && { apps }),
			...(options.replace === true && { replace: true })
		});
	return Object.assign(run, { memory });
}

/** Ce que l'écran montre, en une chaîne. */
function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'refusal') return `REFUS ${outcome.message}`;
	if (outcome.kind === 'stored') return `GARDÉ ${outcome.message}`;
	if (outcome.kind === 'confirm') return `DEMANDE ${outcome.name} : ${outcome.current}`;
	if (outcome.kind === 'help') return 'AIDE';
	const { exact, relation, approx, text } = outcome;
	if (text !== undefined) return text;
	return [exact, relation, approx].filter((part) => part !== undefined).join(' ');
}

const STORED = 'GARDÉ Gardé dans la mémoire.';
const RECURRENCE_U = 'u(n+1)=0{,}5u(n)+3\\text{ avec }u(0)=3';

describe('K10-N2 — une suite tapée dans Calculs', () => {
	it('récurrente : gardée, u(5) et u_5 calculés', () => {
		const run = calculator();
		expect(shown(run(RECURRENCE_U))).toBe(STORED);
		expect(shown(run('u(5)'))).toBe('= 5{,}90625');
		expect(shown(run('u_5'))).toBe('= 5{,}90625');
	});

	it('l’écriture du cours et celle de MathLive : u_{n+1} = 2u_n avec u_0 = 3', () => {
		const run = calculator();
		expect(shown(run('u_{n+1}=2u_n\\text{ avec }u_0=3'))).toBe(STORED);
		expect(shown(run('u\\left(3\\right)'))).toBe('= 24');
	});

	it('explicite : v(n) = 2n + 1, v(10) → 21 ; u(2) + v(3) mêle les deux', () => {
		const run = calculator();
		run(RECURRENCE_U);
		expect(shown(run('v(n)=2n+1'))).toBe(STORED);
		expect(shown(run('v(10)'))).toBe('= 21');
		expect(shown(run('u(2)+v(3)'))).toBe('= 12{,}25');
	});

	it('exacte et approchée (décision 14) : u(4) = 121/81 ≈ 1,493827', () => {
		const run = calculator();
		run('u(n+1)=\\frac{u(n)}{3}+1\\text{ avec }u(0)=1');
		expect(shown(run('u(4)'))).toBe('\\dfrac{121}{81} ≈ 1{,}493827');
	});

	it('départ u₁ : u(n+1) = u(n) + 2 avec u(1) = 5, u(4) → 11', () => {
		const run = calculator();
		run('u(n+1)=u(n)+2\\text{ avec }u(1)=5');
		expect(shown(run('u(4)'))).toBe('= 11');
	});

	it('une valeur de la mémoire dans la relation : a = 3, t(n+1) = a t(n)', () => {
		const run = calculator();
		run('a=3');
		run('t(n+1)=a\\,t(n)\\text{ avec }t(0)=1');
		expect(shown(run('t(3)'))).toBe('= 27');
	});

	it('tabuler et évaluer sont acceptés', () => {
		const run = calculator();
		run('v(n)=2n+1');
		expect(shown(run('tabuler v de 0 à 2'))).toBe(
			'Tableau de v, de 0 à 2 pas 1 (3 lignes)\nv(0) = 1\nv(1) = 3\nv(2) = 5'
		);
		expect(shown(run('évaluer v en n=3'))).toBe('7');
	});

	it('u(0) = 5 tapé seul change le premier terme', () => {
		const run = calculator();
		run(RECURRENCE_U);
		expect(shown(run('u(0)=5'))).toBe('GARDÉ Premier terme changé.');
		expect(shown(run('u(1)'))).toBe('= 5{,}5');
	});
});

describe('K10-N5 — décision 32 : une suite n’est jamais remplacée en silence', () => {
	it('u(n) = 3n sur une récurrente u : « Remplacer u ? », puis remplacée', () => {
		const run = calculator();
		run(RECURRENCE_U);
		expect(shown(run('u(n)=3n'))).toBe(
			'DEMANDE u : u\\left(n+1\\right) = 0{,}5 u\\left( n \\right) + 3\\ ;\\ u\\left(0\\right) = 3'
		);
		expect(shown(run('u(2)'))).toBe('= 5{,}25');
		expect(shown(run('u(n)=3n', { replace: true }))).toBe('GARDÉ Remplacé dans la mémoire.');
		expect(shown(run('u(2)'))).toBe('= 6');
	});

	it('un autre premier terme sur la ligne demande aussi ; la même ligne, non', () => {
		const run = calculator();
		run(RECURRENCE_U);
		expect(run('u(n+1)=0{,}5u(n)+3\\text{ avec }u(0)=4').kind).toBe('confirm');
		expect(shown(run(RECURRENCE_U))).toBe('GARDÉ Remplacé dans la mémoire.');
	});
});

describe('K10-L — les limites', () => {
	it('K10-L1 : un terme trop grand, la phrase du registre', () => {
		const run = calculator();
		run('t(n+1)=t(n)^2+1\\text{ avec }t(0)=1');
		expect(shown(run('t(30)'))).toBe('REFUS t(30) est trop grand pour être calculé.');
	});

	it('K10-L2 : un terme non exact, 7 chiffres, jamais 15', () => {
		const run = calculator();
		run('s(n+1)=\\sqrt{s(n)+2}\\text{ avec }s(0)=0');
		const outcome = run('s(3)');
		expect(shown(outcome)).toBe('≈ 1{,}961571');
		// Ans garde la pleine précision, sans « ≈ » devant
		expect(outcome.kind === 'answer' && outcome.ans).toBe('1{,}96157056080646');
		expect(shown(run('tabuler s de 0 à 1'))).toBe(
			'Tableau de s, de 0 à 1 pas 1 (2 lignes)\ns(0) = 0\ns(1) ≈ 1,4142'
		);
	});

	it('Q-K10-4 (b) : la limite d’une explicite reste, celle d’une récurrente se conjecture', () => {
		const run = calculator();
		run('v(n)=2n+1');
		run(RECURRENCE_U);
		expect(shown(run('limite v'))).toBe('\\lim\\limits_{n\\to +\\infty} v_n = +\\infty');
		expect(shown(run('limite u'))).toBe(
			'REFUS La limite d’une suite récurrente se conjecture avec le tableau des termes.'
		);
	});
});

describe('K10-E — les refus', () => {
	it('Q-K10-3 : une récurrence sans premier terme', () => {
		const run = calculator();
		expect(shown(run('w(n+1)=2w(n)'))).toBe(
			'REFUS Donne le premier terme : w(n+1) = 2w(n) avec w(0) = 3.'
		);
		expect(shown(run('w_{n+1}=2w_n'))).toBe(
			'REFUS Donne le premier terme : w(n+1) = 2w(n) avec w(0) = 3.'
		);
		expect(savedNamesOf(run.memory)).toEqual([]);
	});

	it('K10-E1 : ordre 2, rang décalé, départ en u₂, lettre réservée, nom pris', () => {
		const run = calculator();
		expect(shown(run('p(n+2)=p(n)'))).toBe(
			'REFUS Je ne lis qu’une récurrence d’ordre 1 : p(n+1) = … en fonction de p(n).'.replace(
				/’/g,
				"'"
			)
		);
		expect(shown(run('q(n+1)=q(n-1)+2\\text{ avec }q(0)=1'))).toMatch(
			/^REFUS Seul « q\(n\) » est accepté/
		);
		expect(shown(run('s(n+1)=2s(n)\\text{ avec }s(2)=1'))).toMatch(
			/^REFUS Après « avec », écris le premier terme/
		);
		expect(shown(run('x(n)=n^2'))).toMatch(/^REFUS « x » est réservé/);
		run('f(x)=x^2');
		expect(shown(run('f(n+1)=f(n)+1\\text{ avec }f(0)=1'))).toMatch(
			/^REFUS « f » est déjà une fonction/
		);
	});

	it('un terme d’une suite qui n’existe pas', () => {
		expect(shown(calculator()('w_3'))).toBe(
			'REFUS « w » n’est pas définie : définis d’abord la suite, comme w(n) = 2n + 1.'
		);
	});

	it('K10-E2 : au collège, pas de suites', () => {
		const run = calculator('college');
		expect(shown(run('u(n)=2n+1'))).toBe(
			'REFUS Les suites ne sont pas dans la calculatrice du collège.'
		);
	});

	it('dans une question sans l’application Suites : pas de suites', () => {
		const run = calculator('lycee', ['calculs', 'fonctions']);
		expect(shown(run('u(n)=2n+1'))).toBe('REFUS Les suites ne sont pas dans cette calculatrice.');
		expect(shown(run(RECURRENCE_U))).toBe('REFUS Les suites ne sont pas dans cette calculatrice.');
		expect(shown(run('u_3'))).toBe('REFUS Les suites ne sont pas dans cette calculatrice.');
	});
});

describe('la mémoire : bande, effacement, navigateur', () => {
	it('la bande « Mémoire » montre la suite et son premier terme ; toucher insère u(▢)', () => {
		const run = calculator();
		run(RECURRENCE_U);
		run('v(n)=2n+1');
		expect(nameChipsOf(run.memory)).toEqual([
			{
				name: 'u',
				latex: 'u\\left(n+1\\right) = 0{,}5 u\\left( n \\right) + 3\\ ;\\ u\\left(0\\right) = 3',
				insert: 'u\\left(\\placeholder{}\\right)'
			},
			{
				name: 'v',
				latex: 'v\\left(n\\right) = 2 n + 1',
				insert: 'v\\left(\\placeholder{}\\right)'
			}
		]);
	});

	it('✕ efface la suite et ce qui la cite', () => {
		const run = calculator();
		run('v(n)=2n');
		run('b=v(2)');
		expect(removeName(run.memory, 'v')).toEqual(['v', 'b']);
		expect(savedNamesOf(run.memory)).toEqual([]);
	});

	it('une valeur ne cite pas une récurrente (règle du registre) : rien n’est gardé', () => {
		const run = calculator();
		run(RECURRENCE_U);
		expect(shown(run('a=u(2)'))).toMatch(/^REFUS « u » est une suite récurrente/);
		expect(savedNamesOf(run.memory)).toEqual(['u(n+1) = 0,5u(n)+3 avec u(0) = 3']);
	});

	it('relue du navigateur, la même mémoire', () => {
		const run = calculator();
		run('a=2');
		run('u(n+1)=a\\,u(n)\\text{ avec }u(1)=5');
		run('v(n)=\\frac{1}{n+1}');
		const saved = savedNamesOf(run.memory);
		expect(saved).toEqual(['a = 2', 'u(n+1) = a u(n) avec u(1) = 5', 'v(n) = \\frac{1}{n+1}']);
		const again = calculator('lycee', undefined, restoreNames(saved));
		expect(savedNamesOf(again.memory)).toEqual(saved);
		expect(shown(again('u(3)'))).toBe('= 20');
	});
});

describe('revue de K10a', () => {
	it('u(n) = u(n) + 1 (la formule cite u) : refusée, pas de u(0) = 0 en silence', () => {
		const run = calculator();
		expect(shown(run('u(n)=u(n)+1'))).toBe(
			'REFUS « u(n) = … » cite u(n) : pour une récurrence, écris u(n+1) = … avec u(0) = 3.'
		);
		expect(savedNamesOf(run.memory)).toEqual([]);
	});

	it('relue du navigateur, une récurrence sans premier terme tombe', () => {
		const memory = restoreNames(['u(n+1) = 2u(n)', 'v(n) = v(n)', 'w(n) = 2n']);
		expect(savedNamesOf(memory)).toEqual(['w(n) = 2n']);
	});

	it('relue dans la mémoire du collège, une suite tombe', () => {
		const memory = restoreNames(['a = 2', 'u(n) = 2n'], 'college');
		expect(savedNamesOf(memory)).toEqual(['a = 2']);
	});

	it('u_0 = 3 sur une suite explicite : la phrase juste', () => {
		const run = calculator();
		run('u(n)=n+1');
		expect(shown(run('u_0=3'))).toBe(
			'REFUS « u » est définie par une formule : u_0 se calcule, il ne se pose pas.'
		);
	});

	it('trois suites au plus, dans Calculs aussi ; une suite existante se redéfinit', () => {
		const run = calculator();
		run('u(n)=n');
		run('v(n)=2n');
		run('w(n)=3n');
		expect(shown(run('p(n)=4n'))).toBe('REFUS 3 suites au plus : efface-en une dans la mémoire.');
		expect(run('w(n)=5n', { replace: true }).kind).toBe('stored');
	});
});

describe('K10b — seuil et somme dans Calculs (Q-K10-5 (a), Q-K10-6 (a))', () => {
	const HALF = 'u(n+1)=0{,}5u(n)\\text{ avec }u(0)=1';

	it('seuil : n, et dessous les deux termes qui l’encadrent', () => {
		const run = calculator();
		run(HALF);
		const outcome = run('seuil u\\left(n\\right)<0{,}01');
		expect(shown(outcome)).toBe('n = 7');
		expect(outcome.kind === 'answer' && outcome.note).toBe('u(6) = 0,015625 et u(7) = 0,0078125.');
		expect(shown(run('seuil u(n)\\le\\frac{1}{8}'))).toBe('n = 3');
	});

	it('somme : exacte et approchée comme un calcul, et Ans la garde', () => {
		const run = calculator();
		run(HALF);
		expect(shown(run('somme u de 0 à 3'))).toBe('= 1{,}875');
		run('t(n+1)=\\frac{t(n)}{3}+1\\text{ avec }t(0)=1');
		const thirds = run('somme t de 0 à 4');
		expect(shown(thirds)).toBe('\\dfrac{547}{81} ≈ 6{,}753086');
		expect(thirds.kind === 'answer' && thirds.ans).toBe('\\dfrac{547}{81}');
	});

	it('somme d’une suite non exacte : 7 chiffres, jamais 15 (K10-L2)', () => {
		const run = calculator();
		run('s(n+1)=\\sqrt{s(n)+2}\\text{ avec }s(0)=0');
		expect(shown(run('somme s de 0 à 2'))).toMatch(/^≈ 3{,}26\d{4}$/);
	});

	it('les refus de la calculatrice s’écrivent sans point', () => {
		const run = calculator();
		run(HALF);
		expect(shown(run('somme u'))).toBe('REFUS Écris par exemple somme u de 0 à 10.');
		expect(shown(run('seuil u(n)=3'))).toBe(
			'REFUS Un seuil compare avec <, >, ⩽ ou ⩾ : écris par exemple seuil u(n) < 0,01.'
		);
		expect(shown(run('seuil u(n)<0'))).toBe('REFUS Pas atteint avant n = 1000.');
	});

	it('au collège, ou sans l’application Suites : refusés', () => {
		expect(calculator('college')('somme u de 0 à 3').kind).toBe('refusal');
		const run = calculator('lycee', ['calculs', 'fonctions']);
		expect(run('seuil u(n)<1').kind).toBe('refusal');
	});
});
