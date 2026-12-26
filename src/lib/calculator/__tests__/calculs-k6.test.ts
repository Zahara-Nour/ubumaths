/**
 * K6 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « K6 — phase 0
 * détaillée », validée par David le 2026-12-03) : division euclidienne et facteurs
 * premiers dans Calculs, au collège seulement (décision 13). Les lignes sont
 * écrites comme les rend le champ MathLive (LaTeX).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory, type NameMemory } from '../names';
import { acceptedCommands } from '../presets';
import { fixedPad, toolFamilies } from '../keyboard';
import type { Preset } from '../presets';

const engine = createCalculsEngine();

function run(
	latex: string,
	preset: Preset = 'college',
	options: { memory?: NameMemory; ans?: string | null } = {}
): CalculsOutcome {
	return runCalculsLine(latex, {
		engine,
		preset,
		memory: options.memory ?? createNameMemory(),
		angleUnit: preset === 'college' ? 'deg' : 'rad',
		ans: options.ans ?? null
	});
}

const DIVIDE = (a: string, b: string) => `\\text{diviser}\\,${a}\\,\\text{par}\\,${b}`;
const DECOMPOSE = (n: string) => `\\text{décomposer}\\,${n}`;

describe('K6-N1 — la division euclidienne au collège', () => {
	it('diviser 17 par 5 → 17 = 5 × 3 + 2, quotient 3, reste 2', () => {
		const outcome = run(DIVIDE('17', '5'));
		expect(outcome).toMatchObject({
			kind: 'answer',
			exact: '17 = 5 \\times 3 + 2',
			note: 'quotient 3, reste 2'
		});
	});

	it('Ans ne change pas', () => {
		expect(run(DIVIDE('17', '5'), 'college', { ans: '12' })).toMatchObject({ ans: '12' });
	});

	it('graphie conjuguée : divise 17 par 5', () => {
		expect(run('\\text{divise}\\,17\\,\\text{par}\\,5')).toMatchObject({
			exact: '17 = 5 \\times 3 + 2'
		});
	});
});

describe('K6-N2 — la décomposition au collège', () => {
	it('décomposer 360 → 2³ × 3² × 5', () => {
		expect(run(DECOMPOSE('360'))).toMatchObject({ exact: '2^{3} \\times 3^{2} \\times 5' });
	});

	it('décomposer 17 → 17, « 17 est un nombre premier. »', () => {
		expect(run(DECOMPOSE('17'))).toMatchObject({
			exact: '17',
			note: '17 est un nombre premier.'
		});
	});

	it('décomposer 1 → la phrase', () => {
		expect(run(DECOMPOSE('1'))).toMatchObject({ text: '1 n’a pas de facteur premier.' });
	});
});

describe('K6-N3 — un calcul, Ans ou un nom', () => {
	it('décomposer Ans', () => {
		expect(run(DECOMPOSE('\\mathrm{Ans}'), 'college', { ans: '360' })).toMatchObject({
			exact: '2^{3} \\times 3^{2} \\times 5'
		});
	});

	it('décomposer 12 × 30', () => {
		expect(run(DECOMPOSE('12\\times30'))).toMatchObject({
			exact: '2^{3} \\times 3^{2} \\times 5'
		});
	});

	it('diviser a par 3, a gardé', () => {
		const memory = createNameMemory();
		expect(run('a=5', 'college', { memory }).kind).toBe('stored');
		expect(run(DIVIDE('a', '3'), 'college', { memory })).toMatchObject({
			exact: '5 = 3 \\times 1 + 2'
		});
		expect(run(DECOMPOSE('a^2\\times4'), 'college', { memory })).toMatchObject({
			exact: '2^{2} \\times 5^{2}'
		});
	});
});

describe('K6-E1 — refus', () => {
	it('diviser par 0', () => {
		expect(run(DIVIDE('17', '0'))).toEqual({ kind: 'refusal', message: 'On ne divise pas par 0.' });
	});

	it('diviser 17,5 par 2', () => {
		expect(run(DIVIDE('17{,}5', '2'))).toEqual({
			kind: 'refusal',
			message: 'La division euclidienne se fait entre deux nombres entiers positifs.'
		});
	});
});

describe('K6-L1 — le lycée n’a pas ces commandes (décision 13)', () => {
	it.each([DIVIDE('17', '5'), DECOMPOSE('360')])('%s → refus', (line) => {
		const outcome = run(line, 'lycee');
		expect(outcome.kind).toBe('refusal');
		expect(outcome.kind === 'refusal' && outcome.message).toMatch(
			/n’est pas dans cette calculatrice/
		);
	});

	it('acceptées au collège, pas au lycée', () => {
		expect(acceptedCommands('college')).toEqual(expect.arrayContaining(['diviser', 'décomposer']));
		expect(acceptedCommands('lycee')).not.toContain('diviser');
		expect(acceptedCommands('lycee')).not.toContain('décomposer');
	});
});

describe('K6 — les touches (décision 27)', () => {
	it('collège : « ÷ reste » à la place de x, qui apporte diviser ▢ par ▢', () => {
		const pad = fixedPad('college');
		const key = pad.find((k) => k.label === '÷ reste');
		expect(key?.action).toEqual({ kind: 'template', french: 'diviser' });
		expect(pad.some((k) => k.label === 'x')).toBe(false);
	});

	it('lycée : la touche x reste', () => {
		const pad = fixedPad('lycee');
		expect(pad.some((k) => k.label === 'x')).toBe(true);
		expect(pad.some((k) => k.label === '÷ reste')).toBe(false);
	});

	it('collège : x reste dans « Outils › Lettres », les deux commandes dans « Commandes »', () => {
		const families = toolFamilies('college', acceptedCommands('college'));
		const labels = (title: string) =>
			families.find((family) => family.title === title)?.keys.map((k) => k.label) ?? [];
		expect(labels('Lettres')).toContain('x');
		expect(labels('Commandes')).toEqual(expect.arrayContaining(['diviser', 'décomposer']));
	});

	it('le modèle à trous de diviser', () => {
		const word = engine.presetWords.college.find((w) => w.french === 'diviser');
		expect(word?.template).toBe(
			'\\text{diviser}\\,\\placeholder{}\\,\\text{par}\\,\\placeholder{}'
		);
	});
});
