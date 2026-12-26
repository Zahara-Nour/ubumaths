/**
 * Valeurs et fonctions dans les commandes, boutons des cartes (registre-reference,
 * étape C, PR C4).
 *
 * Le registre remplace lui-même, à partir du contexte de calcul, les noms, les
 * appels et les dérivées de l'argument d'une commande : ce que l'Atelier faisait
 * à la main (`substituteNames`, `replaceCalls`, `substituteArguments`, la lettre
 * `f(t)`, les refus « en erreur » / « en attente »). L'Atelier et `pnpm math`
 * répondent pareil. Tranché par David le 2026-12-02 : Q-C4-1 à Q-C4-5.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runAction, runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';
import { createSession, runLine } from '#lib/math-terminal/session.ts';

function atelier(setup: readonly string[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of setup) runInput(s, line);
	return s;
}

/** La réponse de l'Atelier : le LaTeX (ou le texte) d'une commande ou d'un calcul, ou « REFUS: … ». */
function inAtelier(setup: readonly string[], line: string): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.latex ?? result.output;
}

/** La réponse de `pnpm math`. */
function inTerminal(setup: readonly string[], line: string): string {
	const t = createSession();
	for (const l of setup) runLine(t, l);
	return runLine(t, line).text;
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(setup: readonly string[], line: string): string {
	const s = atelier(setup);
	const result = s.engine.executeTyped(
		resolveCommand(line),
		calculationContextOf(s.atelier.memory)
	);
	return result.success
		? (result.answer ?? result.output)
		: `REFUS: ${result.error?.message ?? result.output}`;
}

/** Le bouton d'une carte. */
function button(setup: readonly string[], action: string, name: string): string {
	const outcome = runAction(atelier(setup), action, name);
	return outcome.ok ? (outcome.latex ?? outcome.output) : `REFUS: ${outcome.message}`;
}

const DEPENDS_ON_A = "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier.";
const READY = ['a = 2', 'f(x) = x^2', 'g(t) = t^3', 'u(n) = 2n+1', 'h(x) = a x^2', 'k(x) = 1/x'];
const PARAMETER = ['f(x) = a x', 'k(x) = a x^2 + b', 'u(n) = a n', 'c = b + 1', 'g(x) = x^2'];

describe('C4-N1 — objets prêts : inchangé, partout', () => {
	it.each([
		['.dériver f', "f'\\left( x \\right) = 2 x", "f'(x) = 2x"],
		['.dériver f(2x)', '8 x', '8x'],
		['.dériver h', "h'\\left( x \\right) = 4 x", "h'(x) = 4x"],
		['.dériver f(g(x))', '6 x^5', '6x^5'],
		['.résoudre f(x) = 4', 'S = \\left\\{ -2 \\,;\\, 2 \\right\\}', 'S = {-2 ; 2}'],
		['.résoudre u_n = 11', 'S = \\left\\{ 5 \\right\\}', 'S = {5}'],
		['.résoudre u_n > 10', 'n \\geq 5', 'n ≥ 5'],
		['.intégrer f de 0 à a', '\\dfrac{8}{3}', '8/3'],
		['.simplifier f(a)', '4', '4'],
		['.développer f(x+1)', 'x^2 + 2 x + 1', 'x^2+2x+1'],
		['.factoriser f(x) - a^2', '\\left( x - 2 \\right) \\left( x + 2 \\right)', '(x-2)(x+2)'],
		['.taylor f(2x) ordre 4', '4 x^2', '4x^2']
	])('%s', (line, latex, text) => {
		expect(inAtelier(READY, line)).toBe(latex);
		expect(inTerminal(READY, line)).toContain(text);
	});
});

describe('C4-N2 — la lettre de la fonction', () => {
	it('.dériver g, en t, partout', () => {
		expect(inAtelier(READY, '.dériver g')).toBe("g'\\left( t \\right) = 3 t^2");
		expect(inTerminal(READY, '.dériver g')).toContain("g'(t) = 3t^2");
		expect(inRegistry(READY, '.dériver g')).toBe("g'\\left( t \\right) = 3 t^2");
	});
	it('.dériver g pour x : g est lue en x', () => {
		expect(inAtelier(READY, '.dériver g pour x')).toBe('3 x^2');
		expect(inTerminal(READY, '.dériver g pour x')).toContain('3x^2');
		expect(inTerminal(READY, '.dériver g pour x')).not.toContain("g'");
	});
	it('.évaluer g en t=2 → 8', () => {
		expect(inAtelier(READY, '.évaluer g en t=2')).toBe('g(2) = 8');
		expect(inTerminal(READY, '.évaluer g en t=2')).toContain('8');
		expect(inRegistry(READY, '.évaluer g en t=2')).toContain('8');
	});
	it('.dériver f + g : en x, et la note des lettres', () => {
		const result = runInput(atelier(READY), '.dériver f + g');
		expect(result.kind === 'commande' && result.latex).toBe('2 x + 3 x^2');
		expect(result.kind === 'commande' && result.note).toContain('lettres différentes');
		expect(inTerminal(READY, '.dériver f + g')).toContain('2x+3x^2');
		expect(inTerminal(READY, '.dériver f + g')).toContain('lettres différentes');
	});
	it('.variations g : en t', () => {
		expect(inAtelier(READY, '.variations g')).toContain('3 t^2');
		expect(inTerminal(READY, '.variations g')).toContain('3t^2');
	});
});

describe('C4-N3 — dérivée et valeur dans une commande', () => {
	it(".résoudre f'(x) = 0 → S = {0}", () => {
		expect(inAtelier(READY, ".résoudre f'(x) = 0")).toBe('S = \\left\\{ 0 \\right\\}');
		expect(inTerminal(READY, ".résoudre f'(x) = 0")).toContain('S = {0}');
		expect(inRegistry(READY, ".résoudre f'(x) = 0")).toBe('S = \\left\\{ 0 \\right\\}');
	});
	it('.limite k en a → 1/2', () => {
		expect(inAtelier(READY, '.limite k en a')).toContain('\\dfrac{1}{2}');
		expect(inTerminal(READY, '.limite k en a')).toContain('1/2');
	});
	it('.équivalent f et x^2 → vrai', () => {
		expect(inAtelier(READY, '.équivalent f et x^2')).toContain('Equivalent: true');
		expect(inTerminal(READY, '.équivalent f et x^2')).toContain('Equivalent: true');
	});
});

describe('C4-N4 — fonction à paramètre : la lettre reste', () => {
	it.each([
		['.dériver f', "f'\\left( x \\right) = a", "f'(x) = a"],
		['.dériver f(2x)', '2 a', '2a'],
		['.dériver g(f(x))', '2 a^2 x', '2a^2x'],
		['.intégrer f de 0 à 1', '\\dfrac{a}{2}', '{1/2}a'],
		['.simplifier f(2)', '2 a', '2a'],
		['.simplifier f(x) + f(x)', '2 a x', '2ax'],
		['.développer f(x+1)', 'a x + a', 'ax+a'],
		['.évaluer f en x=1 ; a=2', '2', '2'],
		['.évaluer f(f(x)) en x=1 ; a=2', '4', '4']
	])('%s', (line, latex, text) => {
		expect(inAtelier(PARAMETER, line)).toBe(latex);
		expect(inTerminal(PARAMETER, line)).toContain(text);
		expect(inTerminal(PARAMETER, line)).not.toContain('En attente');
	});
	it('C4-L1 — il manque une valeur', () => {
		const missingA = 'REFUS: Il manque la valeur de a : .évaluer f en x=1 ; a=3, par exemple.';
		expect(inAtelier(PARAMETER, '.évaluer f en x=1')).toBe(missingA);
		expect(inRegistry(PARAMETER, '.évaluer f en x=1')).toBe(missingA);
		expect(inAtelier(PARAMETER, '.évaluer k en x=1 ; a=2')).toBe(
			'REFUS: Il manque la valeur de b : .évaluer k en x=1 ; a=2 ; b=3, par exemple.'
		);
	});
});

describe('C4-E1 — une commande dont la réponse dépend du paramètre', () => {
	it.each(['.résoudre f(x) = 4', '.variations f', '.limite f en +inf', '.domaine f'])(
		'%s',
		(line) => {
			expect(inAtelier(PARAMETER, line)).toBe(`REFUS: ${DEPENDS_ON_A}`);
			expect(inTerminal(PARAMETER, line)).toBe(DEPENDS_ON_A);
			expect(inRegistry(PARAMETER, line)).toBe(`REFUS: ${DEPENDS_ON_A}`);
		}
	);
});

describe('C4-E2 — objet en erreur cité', () => {
	const setup = ['f(x) = f(x) + 1', 'g(x) = f(x) + 2', 'm(x) = x^2'];
	const BROKEN = "« f » est mal définie (sa ligne est en erreur) : corrige sa définition d'abord.";
	const DEPENDS = 'g : Dépend de « f », qui est en erreur.';
	it.each([
		['.dériver f', BROKEN],
		['.résoudre f(x) = 0', BROKEN],
		['.simplifier f(2) + m(2)', BROKEN],
		['.latex f', BROKEN],
		['f(2)', BROKEN],
		['.dériver g', DEPENDS],
		['.variations g', DEPENDS],
		['g(2) + 1', DEPENDS]
	])('%s', (line, message) => {
		expect(inAtelier(setup, line)).toBe(`REFUS: ${message}`);
		expect(inTerminal(setup, line)).toBe(message);
		expect(inRegistry(setup, line)).toBe(`REFUS: ${message}`);
	});
	it('un objet sain à côté répond', () => {
		expect(inTerminal(setup, '.dériver m')).toContain("m'(x) = 2x");
	});
});

describe('C4-E3, Q-C4-2 — la lettre nommée vaut déjà quelque chose', () => {
	const setup = ['a = 2'];
	it('.évaluer 2a en a=1', () => {
		const message = 'a vaut déjà 2 : retire « a=1 », ou efface a avant.';
		expect(inAtelier(setup, '.évaluer 2a en a=1')).toBe(`REFUS: ${message}`);
		expect(inTerminal(setup, '.évaluer 2a en a=1')).toBe(message);
	});
	it('.dériver a^2 pour a', () => {
		const message = 'a vaut déjà 2 : efface a avant.';
		expect(inAtelier(setup, '.dériver a^2 pour a')).toBe(`REFUS: ${message}`);
		expect(inTerminal(setup, '.dériver a^2 pour a')).toBe(message);
		expect(inRegistry(setup, '.dériver a^2 pour a')).toBe(`REFUS: ${message}`);
	});
	it('sans valeur posée, la lettre se dérive', () => {
		expect(inTerminal([], '.dériver a^2 pour a')).toContain('2a');
	});
});

describe('C4-E4, Q-C4-1 — fonction en attente d’une fonction : refus partout', () => {
	const setup = ['p(x) = q(x) + 1'];
	const AWAITS = "En attente de « q », qui n'est pas encore défini.";
	it.each([
		'p(2)',
		'p',
		'.dériver p',
		'.simplifier p(2)',
		'.résoudre p(x) = 0',
		'.évaluer p en x=2 ; q=3',
		'.latex p'
	])('%s', (line) => {
		expect(inAtelier(setup, line)).toBe(`REFUS: ${AWAITS}`);
		expect(inTerminal(setup, line)).toContain(AWAITS);
		expect(inRegistry(setup, line)).toBe(`REFUS: ${AWAITS}`);
	});
	it.each(['derive', 'solve', 'variations'])('bouton %s', (action) => {
		expect(button(setup, action, 'p')).toBe(`REFUS: ${AWAITS}`);
	});
	it('un produit par un paramètre reste une fonction à paramètre', () => {
		expect(inAtelier(['f(x) = a(x+1)'], 'f(2)')).toBe('3 a');
	});
	it('q posée ensuite : p répond', () => {
		expect(inAtelier([...setup, 'q(x) = 2x'], 'p(2)')).toBe('5');
	});
});

describe('C4-E5, Q-C4-3 — une suite ne se dérive pas', () => {
	const NO_DERIVATIVE = "« u » est une suite : elle n'a pas de dérivée.";
	it.each([READY, PARAMETER])('.dériver u', (...setup) => {
		expect(inAtelier(setup, '.dériver u')).toBe(`REFUS: ${NO_DERIVATIVE}`);
		expect(inTerminal(setup, '.dériver u')).toBe(NO_DERIVATIVE);
	});
	it('un terme reste un nombre', () => {
		expect(inAtelier(READY, '.dériver u_3 x^2')).toBe('14 x');
	});
});

describe('C4-L3, Q-C4-4 — commande d’écriture : la formule, sans parenthèses en trop', () => {
	it.each([
		['.latex f', 'x^2'],
		['.latex f(x) + a', 'x^2 + 2'],
		['.texte f', 'x^2']
	])('%s → %s', (line, expected) => {
		expect(inAtelier(READY, line)).toBe(expected);
		expect(inTerminal(READY, line)).toBe(expected);
	});
});

describe('C4-L4, Q-C4-5 — valeur ou suite en attente d’une valeur dans une commande', () => {
	it.each([
		['.simplifier c + 1', 'b + 2', 'b+2'],
		['.simplifier u(3)', '3 a', '3a'],
		['.évaluer c en b=2', '3', '3'],
		['.dériver c^2 pour b', '2 \\left( b + 1 \\right)', '2(b+1)']
	])('%s', (line, latex, text) => {
		expect(inAtelier(PARAMETER, line)).toBe(latex);
		expect(inTerminal(PARAMETER, line)).toContain(text);
	});
	it.each(['.résoudre u_n = 11', '.résoudre u(n) = 11', '.variations u', '.limite u en +inf'])(
		'%s → dépend de a',
		(line) => {
			expect(inAtelier(PARAMETER, line)).toBe(`REFUS: ${DEPENDS_ON_A}`);
			expect(inTerminal(PARAMETER, line)).toBe(DEPENDS_ON_A);
		}
	);
	it('.résoudre g(x) = c → dépend de b', () => {
		expect(inAtelier(PARAMETER, '.résoudre g(x) = c')).toContain('Le résultat dépend de b');
	});
});

describe('C4-E6 — une comparaison sous un « et » logique', () => {
	it('f(2) > 1 && 2 > 1 à paramètre', () => {
		expect(inAtelier(PARAMETER, 'f(2) > 1 && 2 > 1')).toBe(`REFUS: ${DEPENDS_ON_A}`);
		expect(inTerminal(PARAMETER, 'f(2) > 1 && 2 > 1')).toBe(DEPENDS_ON_A);
	});
});

describe('C4-N5 — le bouton répond comme la commande', () => {
	it('Dériver, dans la lettre de la fonction', () => {
		expect(button(READY, 'derive', 'g')).toBe("g'(t) = 3 t^2");
		expect(button(READY, 'derive', 'f')).toBe("f'(x) = 2 x");
		expect(button(PARAMETER, 'derive', 'f')).toBe("f'(x) = a");
	});
	it('Résoudre f(x) = 0', () => {
		expect(button(READY, 'solve', 'g')).toBe('S = \\left\\{ 0 \\right\\}');
		expect(button(PARAMETER, 'solve', 'f')).toBe(`REFUS: ${DEPENDS_ON_A}`);
	});
	it('Variations, dans la lettre de la fonction', () => {
		expect(button(READY, 'variations', 'g')).toContain("g'(t) = 3 t^2");
		expect(button(PARAMETER, 'variations', 'f')).toBe(`REFUS: ${DEPENDS_ON_A}`);
	});
});

describe('revue Opus de C4', () => {
	it('.réciproque refuse aussi dans pnpm math (objet en attente, en erreur)', () => {
		expect(inTerminal(['f(x) = a x'], '.réciproque f')).toBe(DEPENDS_ON_A);
		expect(inTerminal(['p(x) = q(x) + 1'], '.réciproque p')).toContain('En attente de « q »');
		expect(inTerminal(['f(x) = f(x) + 1'], '.réciproque f')).toContain('mal définie');
	});
	it('.réciproque d’une valeur en attente : le refus de nature, pas « dépend de b »', () => {
		expect(inAtelier(['c = b + 1'], '.réciproque c')).toContain('Seule une fonction');
	});
	it('`dans` un intervalle qui cite une valeur', () => {
		const setup = ['a = 2', 'f(x) = x^2', 'b = 3'];
		expect(inAtelier(setup, '.résoudre x^2 = 9 dans [a ; +\\infty[')).toBe(
			'S = \\left\\{ 3 \\right\\}'
		);
		expect(inAtelier(setup, '.résoudre x^2 > 1 dans ]-a ; a[')).toContain(']1 ; 2[');
		expect(inAtelier(setup, '.variations x^2 dans [0 ; a]')).toContain('2 x');
		expect(inAtelier(setup, '.variations f dans [-b ; b]')).toContain('2 x');
		expect(inTerminal(setup, '.résoudre x^2 = 9 dans [a ; +inf[')).toContain('S = {3}');
	});
	it('Q-C4-1 dans l’écriture du champ (MathLive)', () => {
		const setup = ['p\\left(x\\right)=q\\left(x\\right)+1'];
		const AWAITS = "REFUS: En attente de « q », qui n'est pas encore défini.";
		expect(inAtelier(setup, 'p\\left(2\\right)')).toBe(AWAITS);
		expect(inAtelier(setup, '.dériver p')).toBe(AWAITS);
		expect(inAtelier(setup, '.résoudre p(x) = 0')).toBe(AWAITS);
	});
	it('.équivalent X === Y qui cite un nom', () => {
		const setup = ['a = 2', 'f(x) = x^2'];
		expect(inAtelier(setup, '.équivalent f(x+a) === x^2+4x+4')).toContain('Equivalent: true');
		expect(inTerminal(setup, '.équivalent f(x+a) === x^2+4x+4')).toContain('Equivalent: true');
	});
	it('.limite en un point qui cite une fonction, dans pnpm math', () => {
		expect(inTerminal(['a = 2', 'f(x) = x+1'], '.limite 1/x en f(a)')).toContain('= 1/3');
		expect(inTerminal(['a = 2', 'k(x) = 1/x'], '.limite k en a à droite')).toContain('1/2');
	});
	it('un terme indicé dans une commande, dans pnpm math', () => {
		expect(inTerminal(['u(n) = a n'], '.simplifier u_3')).toContain('3a');
		expect(inTerminal(['f(x) = a x'], '.simplifier f_2')).toContain('2a');
		expect(inTerminal(['u(n) = 2n+1'], '.simplifier u_3')).toContain('7');
	});
});

describe('garde — le remplacement des commandes a quitté calcul.ts et pnpm math', () => {
	const calcul = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');
	const session = readFileSync(new URL('../../math-terminal/session.ts', import.meta.url), 'utf8');
	it.each([
		'function substituteNames',
		'function replaceCalls',
		'function substituteArguments',
		'function pendingCall',
		'function expandedCalls',
		'function functionLetterOf',
		'function brokenObjectRefusal',
		'function pendingFunctionRefusal'
	])('plus de %s dans calcul.ts', (name) => {
		expect(calcul).not.toContain(name);
	});
	it('plus de unreadyCitedIn dans session.ts', () => {
		expect(session).not.toContain('unreadyCitedIn');
	});
});
