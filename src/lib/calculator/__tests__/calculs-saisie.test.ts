/**
 * Lot d'écarts `calc-saisie` (`docs/wip/ecarts-calc-saisie-progress.md`, phase 0
 * validée par David le 2026-12-07) : ce que Calculs lit de la saisie d'un élève,
 * et ses phrases de refus. Les lignes sont écrites comme les rend le champ
 * MathLive (LaTeX).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { AppId, Preset } from '../presets';
import { createNameMemory } from '../names';

const engine = createCalculsEngine();

function run(
	latex: string,
	preset: Preset = 'lycee',
	options: { angleUnit?: AngleUnit; apps?: readonly AppId[] } = {}
): CalculsOutcome {
	return runCalculsLine(latex, {
		engine,
		preset,
		memory: createNameMemory(),
		angleUnit: options.angleUnit ?? (preset === 'college' ? 'deg' : 'rad'),
		ans: null,
		...(options.apps !== undefined && { apps: options.apps })
	});
}

/** Ce que l'écran montre : `exact = approchée`, un seul des deux, ou le refus. */
function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'refusal') return `REFUS ${outcome.message}`;
	if (outcome.kind === 'help') return outcome.lines.join('\n');
	if (outcome.kind !== 'answer') return outcome.kind.toUpperCase();
	const { exact, relation, approx, text } = outcome;
	if (text !== undefined) return text;
	return [exact, exact !== undefined && approx !== undefined ? relation : undefined, approx]
		.filter((part) => part !== undefined)
		.join(' ');
}

describe('V231 : « 20 % de 80 » (Q-S-2 (a))', () => {
	// `20\\,\\%\\,de\\,80` : tapé au clavier avec des espaces (vu à l'écran)
	it.each(['20\\%\\text{ de }80', '20\\%de80', '20\\%\\,\\text{de}\\,80', '20\\,\\%\\,de\\,80'])(
		'%s : « de » après un pourcentage se lit ×',
		(latex) => {
			expect(shown(run(latex))).toBe('16');
		}
	);

	it('au collège aussi', () => {
		expect(shown(run('20\\%de80', 'college'))).toBe('16');
	});
});

describe('V232 : les espaces de milliers (Q-S-3 (a))', () => {
	it.each(['1\\,000\\,000/4', '1\\ 000\\ 000/4', '1 000 000/4'])('%s : un seul nombre', (latex) => {
		expect(shown(run(latex))).toBe('250000');
	});

	it.each(['1\\,000\\,\\frac{000}{4}', '1\\,000\\,000\\div4'])(
		'%s : tapé au clavier, la fraction prend tout le nombre',
		(latex) => {
			expect(shown(run(latex))).toBe('250000');
		}
	);

	it.each([
		['1\\,\\frac{000}{4}', '250'],
		['2\\,\\frac{360}{4}', '180'],
		['2\\,\\frac{100}{4}', '50']
	])('%s : la fraction ne reprend qu’un nombre écrit en milliers (revue)', (latex, expected) => {
		expect(shown(run(latex))).toBe(expected);
	});

	it('12 345 + 1 : un groupe de trois chiffres après un à trois chiffres', () => {
		expect(shown(run('12\\,345+1'))).toBe('12346');
	});
});

describe('V233 : « binomiale(10;0,5;3) » (Q-S-4 (a))', () => {
	it.each(['binomiale(10;0{,}5;3)', '\\text{binomiale}\\left(10;0{,}5;3\\right)'])(
		'%s : le refus donne le chemin en deux lignes',
		(latex) => {
			expect(shown(run(latex))).toBe('REFUS Écris d’abord binomiale X 10 0,5, puis P(X = 3).');
		}
	);

	it('sans k : la loi seule, puis une probabilité', () => {
		expect(shown(run('binomiale(10;0{,}5)'))).toBe(
			'REFUS Écris d’abord binomiale X 10 0,5, puis une probabilité comme P(X ⩽ 3).'
		);
	});

	it('binomiale(1 000;0,5;3) : les espaces de milliers ôtés (revue)', () => {
		expect(shown(run('binomiale(1\\,000;0{,}5;3)'))).toBe(
			'REFUS Écris d’abord binomiale X 1000 0,5, puis P(X = 3).'
		);
	});

	it('géométrique(0,2;3) : même chemin', () => {
		expect(shown(run('\\text{géométrique}\\left(0{,}2;3\\right)'))).toBe(
			'REFUS Écris d’abord géométrique X 0,2, puis P(X = 3).'
		);
	});

	it('sans Probabilités : le refus des lois reste', () => {
		expect(shown(run('binomiale(10;0{,}5;3)', 'lycee', { apps: ['resoudre'] }))).toBe(
			'REFUS Les lois de probabilité ne sont pas dans cette calculatrice.'
		);
	});

	it('la commande elle-même marche toujours', () => {
		expect(shown(run('\\text{binomiale}\\,X\\,10\\,0{,}5'))).toContain('X suit B(10 ; 0,5)');
	});
});

describe('V235 : « aide » cite les commandes acceptées (Q-S-6 (b))', () => {
	it('lycée : Calculs, puis les applications', () => {
		const help = shown(run('\\text{aide}'));
		expect(help).toContain('Commandes : factoriser, développer');
		expect(help).toContain('Avec les applications : résoudre, tabuler');
		expect(help).toContain('binomiale');
	});

	it('les applications de la question comptent', () => {
		const help = shown(run('\\text{aide}', 'lycee', { apps: ['resoudre'] }));
		expect(help).toContain('Avec les applications : résoudre.');
		expect(help).not.toContain('binomiale');
	});

	it('aucune application : pas de ligne', () => {
		const help = shown(run('\\text{aide}', 'lycee', { apps: [] }));
		expect(help).not.toContain('Avec les applications');
	});
});

describe('V244 : arccos, arcsin, arctan en degrés au lycée (décision de David)', () => {
	it.each([
		['\\arccos\\left(0{,}5\\right)', '60^{\\circ}'],
		['\\arcsin(0{,}5)', '30^{\\circ}'],
		['\\arctan\\left(1\\right)', '45^{\\circ}']
	])('%s → %s', (latex, expected) => {
		expect(shown(run(latex, 'lycee', { angleUnit: 'deg' }))).toBe(expected);
	});

	it('une réponse qui n’est pas un nombre : rien (revue)', () => {
		expect(shown(run('\\arctan\\left(x\\right)', 'lycee', { angleUnit: 'deg' }))).not.toContain(
			'circ'
		);
	});

	it('en radians : rien', () => {
		expect(shown(run('\\arccos\\left(0{,}5\\right)', 'lycee', { angleUnit: 'rad' }))).not.toContain(
			'circ'
		);
	});

	it('au collège, où tout est en degrés : rien', () => {
		expect(shown(run('\\arccos\\left(0{,}5\\right)', 'college'))).toBe('60');
	});
});

describe('V245 : 0⁰ refusé dans le calcul tapé (décision de David)', () => {
	it.each(['0^0', '0^{0}', '0{,}0^{0}', '\\left(0\\right)^{0}'])('%s : refusé', (latex) => {
		expect(shown(run(latex))).toBe('REFUS 0⁰ n’est pas défini.');
	});

	it('au collège aussi', () => {
		expect(shown(run('0^{0}', 'college'))).toBe('REFUS 0⁰ n’est pas défini.');
	});

	it.each([
		['10^0', '1'],
		['0^{10}', '0'],
		['2^{0}', '1']
	])('%s : calculé', (latex, expected) => {
		expect(shown(run(latex))).toBe(expected);
	});

	it('la loi binomiale avec p = 0 garde 0⁰ = 1 en interne', () => {
		const memory = createNameMemory();
		const settings = { engine, preset: 'lycee' as const, memory, angleUnit: 'rad' as const };
		runCalculsLine('\\text{binomiale}\\,X\\,10\\,0', { ...settings, ans: null });
		expect(shown(runCalculsLine('P(X=0)', { ...settings, ans: null }))).toBe('P(X = 0) = 1');
	});
});
