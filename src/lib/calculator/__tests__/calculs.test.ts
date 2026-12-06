/**
 * K1 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « Phase 0 ») :
 * l'application Calculs, sans noms. Les lignes sont écrites comme les rend le
 * champ MathLive (LaTeX), et la réponse vient du registre (D1).
 */

import { afterEach, describe, expect, it, vi } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { Preset } from '../presets';
import { createNameMemory } from '../names';

const engine = createCalculsEngine();

function run(
	latex: string,
	preset: Preset,
	options: { angleUnit?: AngleUnit; ans?: string | null } = {}
): CalculsOutcome {
	return runCalculsLine(latex, {
		engine,
		preset,
		memory: createNameMemory(),
		angleUnit: options.angleUnit ?? (preset === 'college' ? 'deg' : 'rad'),
		ans: options.ans ?? null
	});
}

/** Ce que l'écran montre, en une chaîne : `exact = approchée`, `exact ≈ approchée`, ou un seul. */
function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'refusal') return `REFUS ${outcome.message}`;
	if (outcome.kind === 'help') return 'AIDE';
	if (outcome.kind === 'stored' || outcome.kind === 'confirm') return outcome.kind.toUpperCase();
	const { exact, relation, approx, text } = outcome;
	if (text !== undefined) return text;
	return [exact, exact !== undefined && approx !== undefined ? relation : undefined, approx]
		.filter((part) => part !== undefined)
		.join(' ');
}

describe('K1-N2 — Collège', () => {
	it('3/4 + 1/6 → 11/12 ≈ 0,9166667', () => {
		expect(shown(run('\\frac{3}{4}+\\frac{1}{6}', 'college'))).toBe(
			'\\dfrac{11}{12} ≈ 0{,}9166667'
		);
	});

	it('2 + 3 → 5, seul', () => {
		expect(shown(run('2+3', 'college'))).toBe('5');
	});

	it('√34 → √34 ≈ 5,830952', () => {
		expect(shown(run('\\sqrt{34}', 'college'))).toBe('\\sqrt{34} ≈ 5{,}830952');
	});

	it('−2² → −4', () => {
		expect(shown(run('-2^2', 'college'))).toBe('-4');
	});

	it('cos(60) → 1/2 = 0,5, en degrés sans réglage', () => {
		expect(shown(run('\\cos(60)', 'college'))).toBe('\\dfrac{1}{2} = 0{,}5');
	});

	it('Q8 : arccos(0,6) en degrés → la valeur approchée seule', () => {
		const outcome = run('\\arccos(0{,}6)', 'college');
		// Sept chiffres significatifs, le zéro final compris : c'est un arrondi
		expect(shown(outcome)).toBe('53{,}13010');
		expect(outcome.kind === 'answer' && outcome.relation).toBe('≈');
		expect(outcome.kind === 'answer' && outcome.exact).toBeUndefined();
	});

	it('arccos(1/2) en degrés → 60 (une exacte lisible reste)', () => {
		expect(shown(run('\\arccos\\left(\\frac12\\right)', 'college'))).toBe('60');
	});
});

describe('K1-N3 — Lycée', () => {
	it('démarre en radians : cos(π/3) → 1/2 = 0,5', () => {
		expect(shown(run('\\cos\\left(\\frac{\\pi}{3}\\right)', 'lycee'))).toBe(
			'\\dfrac{1}{2} = 0{,}5'
		);
	});

	it('en DEG : cos(60) → 1/2', () => {
		expect(shown(run('\\cos(60)', 'lycee', { angleUnit: 'deg' }))).toBe('\\dfrac{1}{2} = 0{,}5');
	});

	it('cos(60°) → 1/2 quel que soit le réglage', () => {
		expect(shown(run('\\cos(60\\degree)', 'lycee', { angleUnit: 'rad' }))).toBe(
			'\\dfrac{1}{2} = 0{,}5'
		);
		expect(shown(run('\\cos(60\\degree)', 'lycee', { angleUnit: 'deg' }))).toBe(
			'\\dfrac{1}{2} = 0{,}5'
		);
	});

	it('ln(e²) → 2', () => {
		expect(shown(run('\\ln(\\exponentialE^2)', 'lycee'))).toBe('2');
	});

	it('arccos(0,6) en radians : exacte et approchée', () => {
		expect(shown(run('\\arccos(0{,}6)', 'lycee'))).toBe(
			'\\arccos\\left( \\dfrac{3}{5} \\right) ≈ 0{,}9272952'
		);
	});
});

describe('K1-N4 — notation scientifique', () => {
	it('0,00002 × 1,25 → 2,5 × 10⁻⁵, seul (décimal exact)', () => {
		expect(shown(run('0{,}00002\\times1{,}25', 'college'))).toBe('2{,}5 \\times 10^{-5}');
	});

	it('2^40 → la valeur exacte et ≈ 1,099512 × 10¹²', () => {
		expect(shown(run('2^{40}', 'college'))).toBe('1099511627776 ≈ 1{,}099512 \\times 10^{12}');
	});
});

describe('K1-N5 — Ans, et pas d’Ans implicite', () => {
	it('Ans + 1 reprend la dernière réponse', () => {
		const first = run('\\frac{3}{4}+\\frac{1}{6}', 'college');
		const ans = first.kind === 'answer' ? first.ans : null;
		expect(ans).toBe('\\dfrac{11}{12}');
		expect(shown(run('Ans+1', 'college', { ans }))).toBe('\\dfrac{23}{12} ≈ 1{,}916667');
	});

	it('\\text{Ans} (mot fini par le champ) se lit aussi', () => {
		expect(shown(run('\\text{Ans}\\times2', 'college', { ans: '5' }))).toBe('10');
	});

	it('Ans sans calcul avant → refus qui le dit', () => {
		expect(shown(run('Ans+1', 'college'))).toMatch(/^REFUS .*Ans/);
	});

	it('+7 en début de ligne est un nombre, comme −7 (David, 2026-12-06)', () => {
		expect(shown(run('+7', 'college', { ans: '5' }))).toBe('7');
		expect(shown(run('+7-7', 'lycee', { ans: '5' }))).toBe('0');
	});

	it('× 3 en début de ligne → refus qui cite LA bonne opération', () => {
		const outcome = run('\\times3', 'college', { ans: '5' });
		expect(outcome.kind).toBe('refusal');
		expect(shown(outcome)).toContain('Ans × 3');
		expect(shown(outcome)).toContain('ligne du dessus');
		expect(shown(outcome)).not.toContain('+');
	});

	it('÷ 2 en début de ligne → « Ans ÷ 2 »', () => {
		expect(shown(run('\\div2', 'lycee', { ans: '5' }))).toContain('Ans ÷ 2');
	});

	it('% seul → refus sans LaTeX', () => {
		const message = shown(run('\\%', 'lycee', { ans: '5' }));
		expect(message).toMatch(/^REFUS /);
		expect(message).not.toContain('\\');
		expect(message).toContain('Ans %,');
	});

	it('ans et ANS se lisent comme Ans (David, 2026-12-06)', () => {
		expect(shown(run('ans+7', 'lycee', { ans: '8' }))).toBe('15');
		expect(shown(run('ANS+1', 'college', { ans: '8' }))).toBe('9');
		expect(shown(run('\\text{ans}\\times2', 'college', { ans: '5' }))).toBe('10');
	});

	it('−3 en début de ligne est un nombre (décision 12)', () => {
		expect(shown(run('-3+1', 'college'))).toBe('-2');
	});

	it('en radians aussi : Ans ne garde pas sin(1), relu en degrés après la bascule', () => {
		const outcome = run('\\sin(1)', 'lycee', { angleUnit: 'rad' });
		const ans = outcome.kind === 'answer' ? outcome.ans : null;
		expect(ans).toMatch(/^0\{,\}84147098/);
		expect(shown(run('Ans', 'lycee', { angleUnit: 'deg', ans }))).toMatch(/^0\{,\}84147098/);
	});

	it('en degrés, une réponse qui garde un cosinus donne son approchée à Ans', () => {
		const outcome = run('\\cos(37)', 'college');
		expect(outcome.kind === 'answer' && outcome.exact).toBeUndefined();
		const ans = outcome.kind === 'answer' ? outcome.ans : null;
		expect(ans).toMatch(/^0\{,\}79863551/);
	});
});

describe('K1-N6 — Lycée, commandes sans noms', () => {
	it('factoriser x² − 1 → réponse du registre', () => {
		expect(shown(run('\\text{factoriser}\\,x^2-1', 'lycee'))).toBe(
			'\\left( x - 1 \\right) \\left( x + 1 \\right)'
		);
	});

	it('dériver x ln x, et ses graphies « derive », « dérive »', () => {
		const expected = '\\ln\\left( x \\right) + 1';
		expect(shown(run('\\text{dériver}\\,x\\ln x', 'lycee'))).toBe(expected);
		expect(shown(run('\\text{derive}\\,x\\ln x', 'lycee'))).toBe(expected);
		expect(shown(run('\\text{dérive}\\,x\\ln x', 'lycee'))).toBe(expected);
	});

	it('limite 1/x en +∞ : la réponse de l’Atelier, toute l’égalité (B1, Q-B2)', () => {
		expect(shown(run('\\text{limite}\\,\\frac{1}{x}\\,\\text{en}\\,+\\infty', 'lycee'))).toBe(
			'\\lim\\limits_{x\\to +\\infty} \\dfrac{1}{x} = 0'
		);
	});

	it('une commande ne change pas Ans', () => {
		const outcome = run('\\text{développer}\\,(x+1)^2', 'lycee', { ans: '7' });
		expect(outcome.kind === 'answer' && outcome.ans).toBe('7');
	});
});

describe('K1-L1 — commande d’une application absente', () => {
	it('résoudre dans une question sans Résoudre → « pas dans cette calculatrice »', () => {
		const outcome = runCalculsLine('\\text{résoudre}\\,x^2=4', {
			engine,
			preset: 'lycee',
			memory: createNameMemory(),
			angleUnit: 'rad',
			ans: null,
			apps: ['calculs']
		});
		expect(shown(outcome)).toMatch(/^REFUS .*pas dans cette calculatrice/);
	});

	it('simuler au lycée → même refus ; binomiale passe (Probabilités, K12a)', () => {
		expect(shown(run('\\text{simuler}\\,10', 'lycee'))).toMatch(/pas dans cette calculatrice/);
		// Sans variable : l'usage, écrit comme une commande de la calculatrice (sans point)
		expect(shown(run('\\text{binomiale}\\,10\\,0{,}3', 'lycee'))).toBe(
			'REFUS Écris la commande ainsi : binomiale X 10 0,3'
		);
	});

	it('K4 : simuler au collège → l’application Hasard, sans passer par le registre', () => {
		expect(shown(run('\\text{simuler}\\,10', 'college'))).toBe(
			'REFUS Les simulations se font dans l’application Hasard.'
		);
	});

	it('au collège, dériver et limite → même refus (lycée seulement, décision 22 révisée)', () => {
		expect(shown(run('\\text{dériver}\\,x^2', 'college'))).toMatch(
			/^REFUS .*pas dans cette calculatrice/
		);
		expect(shown(run('\\text{limite}\\,x^2', 'college'))).toMatch(
			/^REFUS .*pas dans cette calculatrice/
		);
	});
});

describe('Q10 — collège : commandes de calcul littéral et lettres (décisions 13 et 22 révisées)', () => {
	it('factoriser, développer, simplifier répondent au collège', () => {
		expect(shown(run('\\text{factoriser}\\,x^2-1', 'college'))).toBe(
			shown(run('\\text{factoriser}\\,x^2-1', 'lycee'))
		);
		expect(shown(run('\\text{factoriser}\\,x^2-1', 'college'))).not.toMatch(/^REFUS/);
		expect(shown(run('\\text{développer}\\,(x+1)^2', 'college'))).not.toMatch(/^REFUS/);
		expect(shown(run('\\text{simplifier}\\,\\frac{2x}{4}', 'college'))).not.toMatch(/^REFUS/);
	});

	it('une commande ne fait pas passer ce que le collège n’a pas (revue)', () => {
		for (const line of [
			'\\text{simplifier}\\,\\ln(x)',
			'\\text{simplifier}\\,e^{x}',
			'\\text{simplifier}\\,\\sqrt[3]{x}',
			'\\text{développer}\\,|x-1|',
			'\\text{factoriser}\\,\\log(x)'
		]) {
			expect(shown(run(line, 'college')), line).toMatch(/^REFUS .*collège/);
		}
		expect(shown(run('\\text{factoriser}\\,\\log(x)', 'lycee'))).toMatch(/^REFUS .*ln/);
	});

	it('dériver au collège : le refus nomme les commandes qui y sont', () => {
		expect(shown(run('\\text{dériver}\\,x^2', 'college'))).toMatch(/factoriser/);
	});

	it('la complétion du collège propose le calcul littéral, pas l’analyse', () => {
		const words = engine.presetWords.college.map((word) => word.french);
		expect(words).toEqual(expect.arrayContaining(['factoriser', 'développer', 'simplifier']));
		expect(words).not.toContain('dériver');
	});

	it('une lettre dans un calcul : le registre répond (3x + 2x → 5x)', () => {
		expect(shown(run('3x+2x', 'college'))).toBe('5 x');
	});
});

// K1-L2 (pas de définitions avant K7) : remplacé par `calculs-noms.test.ts` (K7)

describe('K1-E1 — les refus', () => {
	it('1/0 → le refus du registre, mot pour mot', () => {
		expect(shown(run('\\frac{1}{0}', 'college'))).toBe('REFUS Division par zéro');
	});

	it('log(100) → refus qui nomme ce qui existe', () => {
		expect(shown(run('\\log(100)', 'lycee'))).toMatch(/^REFUS .*ln/);
		expect(run('\\log(100)', 'college').kind).toBe('refusal');
	});

	it('variations, latex → refus qui nomme ce qui existe', () => {
		expect(shown(run('\\text{variations}\\,x^2', 'lycee'))).toMatch(/^REFUS .*factoriser/);
		expect(shown(run('latex\\,x^2', 'lycee'))).toMatch(/^REFUS .*factoriser/);
		expect(shown(run('\\text{latex}\\,x^2', 'college'))).toMatch(/^REFUS .*factoriser/);
	});

	it('collège : ln et exp n’y sont pas (décision 13)', () => {
		expect(shown(run('\\ln(2)', 'college'))).toMatch(/^REFUS .*collège/);
		expect(shown(run('\\exp(1)', 'college'))).toMatch(/^REFUS .*collège/);
	});

	it('une case vide du modèle → refus', () => {
		expect(run('\\frac{\\placeholder{}}{2}', 'college').kind).toBe('refusal');
	});
});

describe('aide', () => {
	it('aide répond partout, et cite les commandes de chaque préréglage', () => {
		const lycee = run('\\text{aide}', 'lycee');
		expect(lycee.kind).toBe('help');
		expect(lycee.kind === 'help' && lycee.lines.join(' ')).toContain('factoriser');
		expect(lycee.kind === 'help' && lycee.lines.join(' ')).toContain('dériver');
		const college = run('\\text{aide}', 'college');
		expect(college.kind === 'help' && college.lines.join(' ')).toContain('factoriser');
		expect(college.kind === 'help' && college.lines.join(' ')).not.toContain('dériver');
	});
});

describe('K1-E2 — rien ne part vers le serveur', () => {
	afterEach(() => vi.restoreAllMocks());

	it('aucun appel réseau pendant un calcul', () => {
		const fetchSpy = vi.spyOn(globalThis, 'fetch');
		run('\\frac{3}{4}+\\frac{1}{6}', 'college');
		run('\\text{factoriser}\\,x^2-1', 'lycee');
		run('\\frac{1}{0}', 'college');
		expect(fetchSpy).not.toHaveBeenCalled();
	});
});

describe('Un mot que la calculatrice ne connaît pas : un refus lisible (essais de David, 2026-12-06)', () => {
	it.each([
		['arrondir 3{,}14159', 'arrondir'],
		['17\\text{ reste }5', 'reste'],
		['bonjour+1', 'bonjour'],
		['prix+1', 'prix'],
		['fraction', 'fraction'],
		['cosinus(3)', 'cosinus'],
		['maximum+1', 'maximum'],
		['prix=5', 'prix']
	])('%s → « %s » n’est pas dans cette calculatrice', (line, word) => {
		const message = shown(run(line, 'college', { ans: '5' }));
		expect(message).toContain(`« ${word} » n’est pas dans cette calculatrice`);
		expect(message).not.toContain('\\');
	});

	it('15 % de 80 → refus sans \\cdot', () => {
		const message = shown(run('15\\%\\text{ de }80', 'college', { ans: '5' }));
		expect(message).toMatch(/^REFUS /);
		expect(message).not.toContain('\\');
	});

	it('un produit de lettres et les fonctions passent toujours', () => {
		expect(shown(run('2ab+3ab', 'college'))).toBe('5 a b');
		expect(shown(run('arccos(1)', 'lycee'))).toBe('0');
		expect(shown(run('\\sqrt{4}', 'college'))).toBe('2');
		expect(shown(run('floor(2{,}5)', 'lycee'))).toBe('2');
		// sinx garde le refus du registre, qui dit quoi faire
		expect(shown(run('sinx', 'lycee'))).toContain('écris sin(x)');
	});
});

describe('Un mot connu de la conduite garde son propre refus', () => {
	it('3 parmi 10 → 120 ; reste seul → refusé', () => {
		expect(shown(run('3 parmi 10', 'lycee'))).toBe('120');
		expect(shown(run('reste', 'college'))).toContain('« reste » n’est pas dans cette calculatrice');
	});
});
