/**
 * K7 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « K7 — phase 0 »,
 * validée par David le 2026-12-03) : les noms, au collège comme au lycée. Les
 * lignes sont écrites comme les rend le champ MathLive (LaTeX).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import {
	createNameMemory,
	nameChipsOf,
	removeName,
	restoreNames,
	savedNamesOf,
	MAX_NAME_LINE_LENGTH,
	type NameMemory
} from '../names';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { Preset } from '../presets';

const engine = createCalculsEngine();

interface Run {
	readonly memory: NameMemory;
	(latex: string, options?: { angleUnit?: AngleUnit; replace?: boolean }): CalculsOutcome;
}

/** Une calculatrice neuve : sa mémoire, ses lignes. */
function calculator(preset: Preset, memory: NameMemory = createNameMemory()): Run {
	const run = (latex: string, options: { angleUnit?: AngleUnit; replace?: boolean } = {}) =>
		runCalculsLine(latex, {
			engine,
			preset,
			memory,
			angleUnit: options.angleUnit ?? (preset === 'college' ? 'deg' : 'rad'),
			ans: null,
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
	return [exact, exact !== undefined && approx !== undefined ? relation : undefined, approx]
		.filter((part) => part !== undefined)
		.join(' ');
}

describe('K7-N1 — une valeur', () => {
	it.each<Preset>(['college', 'lycee'])('%s : a = 5, puis a + 1 → 6', (preset) => {
		const run = calculator(preset);
		expect(shown(run('a=5'))).toBe('GARDÉ Gardé dans la mémoire.');
		expect(shown(run('a+1'))).toBe('6');
	});

	it('a = 7 remplace a sans rien demander', () => {
		const run = calculator('lycee');
		run('a=5');
		expect(shown(run('a=7'))).toBe('GARDÉ Remplacé dans la mémoire.');
		expect(shown(run('a^2'))).toBe('49');
	});

	it('une fraction tapée au clavier : a = 1/3, a + 1 → 4/3', () => {
		const run = calculator('college');
		run('a=\\frac{1}{3}');
		expect(shown(run('a+1'))).toMatch(/^\\dfrac\{4\}\{3\}/);
	});

	it('une définition ne change pas Ans', () => {
		const run = calculator('lycee');
		const outcome = run('a=5');
		expect(outcome.kind).toBe('stored');
		expect('ans' in outcome).toBe(false);
	});
});

describe('K7-N2 — une fonction', () => {
	it.each<Preset>(['college', 'lycee'])('%s : f(x) = 2x + 3, puis f(4) → 11', (preset) => {
		const run = calculator(preset);
		expect(shown(run('f\\left(x\\right)=2x+3'))).toBe('GARDÉ Gardé dans la mémoire.');
		expect(shown(run('f\\left(4\\right)'))).toBe('11');
	});

	it('f(a), et une fonction qui en cite une autre', () => {
		const run = calculator('lycee');
		run('a=5');
		run('f(x)=x^2-3x+1');
		expect(shown(run('f(a)'))).toBe('11');
		run('g(x)=f(x)+a');
		expect(shown(run('g(1)'))).toBe('4');
	});

	it('un nom changé change ceux qui le citent', () => {
		const run = calculator('lycee');
		run('a=5');
		run('g(x)=x+a');
		run('a=7');
		expect(shown(run('g(1)'))).toBe('8');
	});

	it('une autre lettre : f(t) = t² + 1, f(2) → 5', () => {
		const run = calculator('lycee');
		run('f(t)=t^2+1');
		expect(shown(run('f(2)'))).toBe('5');
	});

	it('les commandes en mots lisent les noms', () => {
		const run = calculator('lycee');
		run('f(x)=x^2-3x+1');
		expect(shown(run('\\text{dériver}\\,f'))).toMatch(/2 ?x - 3/);
		expect(run('\\text{factoriser}\\,f(x)').kind).toBe('answer');
	});

	it('f(2) = 5, f connue : une comparaison jugée', () => {
		const run = calculator('lycee');
		run('f(x)=2x+1');
		expect(shown(run('f(2)=5'))).toMatch(/vrai/);
		expect(shown(run('f(2)=4'))).toMatch(/faux/);
	});
});

describe('K7-N3 — f(x) = … sur une f qui existe (décision 32)', () => {
	it('demande, sans rien remplacer', () => {
		const run = calculator('lycee');
		run('f(x)=2x+3');
		const outcome = run('f(x)=0');
		expect(outcome.kind).toBe('confirm');
		expect(shown(outcome)).toMatch(/^DEMANDE f : f\\left\(x\\right\) ?= ?2 ?x ?\+ ?3$/);
		// Rien n'a changé
		expect(shown(run('f(1)'))).toBe('5');
	});

	it('« Remplacer f » : la ligne rejouée avec replace', () => {
		const run = calculator('college');
		run('f(x)=2x+3');
		expect(shown(run('f(x)=0', { replace: true }))).toBe('GARDÉ Remplacé dans la mémoire.');
		expect(shown(run('f(1)'))).toBe('0');
	});

	it('la même formule retapée : rien à demander', () => {
		const run = calculator('lycee');
		run('f(x)=2x+3');
		expect(run('f(x)=2x+3').kind).toBe('stored');
	});
});

describe('K7-L1 — les suites (gardées depuis K10a, voir calculs-suites.test.ts)', () => {
	const COLLEGE = 'REFUS Les suites ne sont pas dans la calculatrice du collège.';

	it('lycée : u(n) = …, u_{n+1} = … avec u_0 = … gardées', () => {
		const run = calculator('lycee');
		expect(shown(run('u(n)=2n+1'))).toBe('GARDÉ Gardé dans la mémoire.');
		expect(shown(run('v_{n+1}=2v_n\\text{ avec }v_0=3'))).toBe('GARDÉ Gardé dans la mémoire.');
		expect(savedNamesOf(run.memory)).toEqual(['u(n) = 2n+1', 'v(n+1) = 2v(n) avec v(0) = 3']);
	});

	it('collège : pas de suites', () => {
		const run = calculator('college');
		expect(shown(run('u(n)=2n+1'))).toBe(COLLEGE);
		expect(shown(run('u(n+1)=2u(n)+1'))).toBe(COLLEGE);
	});

	it('u(0) = 3, u inconnue : refusé, pas « faux »', () => {
		const run = calculator('lycee');
		expect(shown(run('u(0)=3'))).toMatch(/^REFUS « u » n’est pas définie/);
		expect(shown(run('u_0=3'))).toBe(
			'REFUS « u » n’est pas définie : définis d’abord la suite, comme u(n) = 2n + 1.'
		);
		// Une valeur à indice d'une autre lettre reste une valeur
		expect(run('a_1=5').kind).toBe('stored');
	});

	it('les comparaisons de nombres restent jugées', () => {
		expect(shown(calculator('college')('2+3=5'))).not.toMatch(/^REFUS/);
		expect(shown(calculator('lycee')('e(1)=e'))).not.toMatch(/^REFUS/);
	});
});

describe('K7-E1, E2 — les refus', () => {
	it('x = 3 : la phrase du registre', () => {
		expect(shown(calculator('lycee')('x=3'))).toMatch(/^REFUS « x » est réservé/);
	});

	it('f(x, y) = … : la phrase du registre', () => {
		expect(shown(calculator('lycee')('f(x,y)=x+y'))).toMatch(/^REFUS .*plusieurs variables/);
	});

	it('f(2) sans f → « f » n’est pas définie', () => {
		expect(shown(calculator('lycee')('f(2)'))).toMatch(/^REFUS .*f/);
		expect(shown(calculator('college')('f(2)=5'))).toMatch(/^REFUS « f » n’est pas définie/);
	});

	it('une liste, un ensemble après « sur » : pas dans cette calculatrice', () => {
		const run = calculator('lycee');
		expect(run('L=1;2;3').kind).toBe('refusal');
		expect(run('h(x)=x^2\\text{ sur }[0;1]').kind).toBe('refusal');
		expect(savedNamesOf(run.memory)).toEqual([]);
	});
});

describe('Q-K7-4 — un nom qui en cite un inconnu', () => {
	it('b = c + 1 sans c : refus, rien n’est gardé', () => {
		const run = calculator('lycee');
		expect(shown(run('b=c+1'))).toBe('REFUS « c » n’a pas de valeur : définis d’abord c.');
		expect(savedNamesOf(run.memory)).toEqual([]);
	});

	it('une fonction qui cite une lettre inconnue : refus', () => {
		const run = calculator('college');
		expect(shown(run('f(x)=ax+1'))).toMatch(/^REFUS « a » n’a pas de valeur/);
	});

	it('a = c + 1 sur une a qui existe : refus, a garde sa valeur', () => {
		const run = calculator('lycee');
		run('a=5');
		expect(run('a=c+1').kind).toBe('refusal');
		expect(shown(run('a+1'))).toBe('6');
	});
});

describe('Q-K7-1 — une fonction de l’élève suit DEG / RAD', () => {
	it('DEG : h(x) = cos(x), h(60) → 0,5', () => {
		const run = calculator('lycee');
		run('h(x)=\\cos(x)');
		expect(shown(run('h(60)', { angleUnit: 'deg' }))).toMatch(/^\\dfrac\{1\}\{2\}|^0\{,\}5$/);
	});

	it('RAD : h(π) → −1', () => {
		const run = calculator('lycee');
		run('h(x)=\\cos(x)');
		expect(shown(run('h(\\pi)', { angleUnit: 'rad' }))).toMatch(/^-1/);
	});

	it('collège (toujours en degrés) : f(x) = sin(x), f(30) → 1/2', () => {
		const run = calculator('college');
		run('f(x)=\\sin(x)');
		expect(shown(run('f(30)'))).toMatch(/^\\dfrac\{1\}\{2\}|^0\{,\}5$/);
	});

	it('DEG : une valeur nommée garde la lecture en degrés (a = sin(30) → a = 1/2)', () => {
		const run = calculator('lycee');
		run('a=\\sin(30)', { angleUnit: 'deg' });
		expect(shown(run('a', { angleUnit: 'deg' }))).toMatch(/^\\dfrac\{1\}\{2\} = 0\{,\}5$/);
		expect(shown(run('a+1', { angleUnit: 'deg' }))).toMatch(/^\\dfrac\{3\}\{2\} = 1\{,\}5$/);
	});

	it('collège : a = sin(30), puis a → 1/2', () => {
		const run = calculator('college');
		run('a=\\sin(30)');
		expect(shown(run('a'))).toMatch(/^\\dfrac\{1\}\{2\} = 0\{,\}5$/);
	});

	it('DEG : une réciproque dans une fonction répond en degrés', () => {
		const run = calculator('lycee');
		run('k(x)=\\arccos(x)');
		expect(shown(run('k(\\frac{1}{2})', { angleUnit: 'deg' }))).toBe('60');
	});
});

describe('Q-K7-2 — la bande « Mémoire »', () => {
	it('chaque nom, dans l’ordre, avec sa définition en LaTeX', () => {
		const run = calculator('lycee');
		run('a=5');
		run('f(t)=t^2+a');
		const chips = nameChipsOf(run.memory);
		expect(chips.map((chip) => chip.name)).toEqual(['a', 'f']);
		expect(chips[0].latex).toBe('a = 5');
		expect(chips[1].latex).toMatch(/^f\\left\(t\\right\) = t\^2 ?\+ ?a$/);
		expect(chips[1].insert).toBe('f\\left(\\placeholder{}\\right)');
		expect(chips[0].insert).toBe('a');
	});

	it('✕ efface le nom, et ce qui le cite', () => {
		const run = calculator('lycee');
		run('a=5');
		run('g(x)=x+a');
		run('b=2');
		expect(removeName(run.memory, 'a')).toEqual(['a', 'g']);
		expect(nameChipsOf(run.memory).map((chip) => chip.name)).toEqual(['b']);
	});
});

describe('Q-K7-3 — la mémoire relue', () => {
	it('gardée puis relue : mêmes noms, mêmes réponses', () => {
		const run = calculator('lycee');
		run('a=5');
		run('f(t)=t^2+a');
		run('h(x)=\\cos(x)');
		const saved = savedNamesOf(run.memory);
		const again = calculator('lycee', restoreNames(saved));
		expect(savedNamesOf(again.memory)).toEqual(saved);
		expect(shown(again('f(2)'))).toBe('9');
	});

	it('une valeur redéfinie d’après un nom plus récent se relit quand même', () => {
		const run = calculator('lycee');
		run('a=5');
		run('b=2');
		run('a=b+1');
		const again = calculator('lycee', restoreNames(savedNamesOf(run.memory)));
		expect(shown(again('a'))).toBe('3');
	});

	it('une ligne forgée ou refusée tombe, les autres restent', () => {
		const memory = restoreNames(['a = 5', 'u(n) = 2n', 'b = c + 1', 'x = 3', '<img>', 'f(x) = 2x']);
		expect(nameChipsOf(memory).map((chip) => chip.name)).toEqual(['a', 'u', 'f']);
	});

	it('une ligne trop imbriquée tombe sans exception, les autres restent', () => {
		const deep = `a = ${'('.repeat(240)}1${')'.repeat(240)}`;
		const memory = restoreNames(['b = 2', deep, 'f(x) = 2x']);
		expect(nameChipsOf(memory).map((chip) => chip.name)).toEqual(['b', 'f']);
	});
});

describe('une ligne tapée trop imbriquée', () => {
	it('un calcul de 130 termes : un refus, pas une exception', () => {
		const run = calculator('lycee');
		expect(run(Array.from({ length: 130 }, () => '1').join('+')).kind).toBe('refusal');
	});

	it('une définition de 130 termes : un refus, rien de gardé', () => {
		const run = calculator('lycee');
		expect(run(`a=${Array.from({ length: 130 }, () => '1').join('+')}`).kind).toBe('refusal');
		expect(nameChipsOf(run.memory)).toEqual([]);
	});
});

describe('revue de K7, défaut 1 — une ligne trop longue ne fait pas tomber les autres', () => {
	it('elle n’est pas gardée ; les autres noms le sont', () => {
		const run = calculator('lycee');
		run('b=2');
		expect(run(`f(x)=x+${'1234567890'.repeat(55)}`).kind).toBe('stored');
		const saved = savedNamesOf(run.memory);
		expect(saved).toEqual(['b = 2']);
		expect(saved.every((line) => line.length <= MAX_NAME_LINE_LENGTH)).toBe(true);
	});
});
