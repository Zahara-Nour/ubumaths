/**
 * Suites : rang de départ, premier terme, termes d'une récurrence, `u_3`
 * (registre-reference, étape C, PR C5).
 *
 * Le registre calcule lui-même, d'après le contexte de calcul, ce que l'Atelier
 * faisait à la main : les termes d'une récurrence (`recurrenceTermsIn`), `u_3`
 * lu `u(3)` (`indexedTermsAsCalls`), le premier rang de la carte dans
 * `.variations` et `.résoudre` (`sequenceCommand`). Tranché par David le
 * 2026-12-02 : le premier terme est toute expression qui a une valeur (Q-C5-1) ;
 * `.évaluer u en n=3` d'une récurrence répond le terme (Q-C5-2).
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { calculationContextOf } from '../engine';
import { resolveCommand } from '../commands';

/** Une ligne tapée, ou un réglage fait sur la carte de la suite. */
type Step =
	string | { readonly name: string; readonly firstIndex?: number; readonly firstTerm?: string };

function atelier(setup: readonly Step[] = []): CalcSession {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const step of setup) {
		if (typeof step === 'string') {
			runInput(s, step);
			continue;
		}
		const { name, ...patch } = step;
		const set = s.atelier.setSequence(name, patch);
		if (!set.ok) throw new Error(set.message);
	}
	return s;
}

// V341 : l'Atelier groupe les chiffres, le registre non
const ungrouped = (s: string): string => s.replace(/(?<=\d)(?:\\,|\u202f)(?=\d)/g, '');

/** La réponse de l'Atelier : le texte d'un calcul ou d'une commande, ou « REFUS: … ». */
function inAtelier(setup: readonly Step[], line: string): string {
	const result = runInput(atelier(setup), line);
	if (result.kind === 'refus') return `REFUS: ${result.message}`;
	if (result.kind !== 'commande' && result.kind !== 'calcul')
		throw new Error(`reçu ${result.kind}`);
	return result.output;
}

/** Le registre seul, avec le contexte de l'Atelier : aucun remplacement de `calcul.ts`. */
function inRegistry(setup: readonly Step[], line: string): string {
	const s = atelier(setup);
	const result = s.engine.executeTyped(
		resolveCommand(line),
		calculationContextOf(s.atelier.memory)
	);
	return result.success ? result.output : `REFUS: ${result.error?.message ?? result.output}`;
}

/** L'objet rangé après la ligne. */
function defined(setup: readonly Step[], line: string, name = 'u') {
	const s = atelier(setup);
	const result = runInput(s, line);
	return { result, object: s.atelier.get(name) };
}

const RECURRENCE: readonly Step[] = ['a = 2', 'f(x) = x^2', 'u(n+1) = 2u(n) + 1', 'u(0) = 3'];
const EXPLICIT: readonly Step[] = ['a = 2', 'u(n) = 2n+1'];
const AT_RANK_5: readonly Step[] = [
	'u(n+1) = u(n) + 2',
	{ name: 'u', firstIndex: 5, firstTerm: '1' }
];
const RANK = (written: string) =>
	`REFUS: Le rang de u doit être un entier positif : u(5), pas u(${written}).`;
const IN_COMMAND =
	"REFUS: « u » est une suite récurrente : les commandes ne s'en servent pas. Ses termes se calculent un par un, comme u(5).";

describe('C5-N2 — les termes d’une récurrence, Atelier et registre avec contexte', () => {
	it.each([
		['u(3)', '31'],
		['u_3', '31'],
		['u_{12}', '16383'],
		['u(0)', '3'],
		['2u(3) + 1', '63'],
		['-u(3)', '-31'],
		['u(3)/u(2)', '31/15'],
		['u(3) + a', '33'],
		['u_3 > 5', 'true'],
		['u(3) == 7', 'false'],
		['u_3 + z', '31+z']
	])('%s → %s', (line, answer) => {
		expect(ungrouped(inAtelier(RECURRENCE, line))).toBe(answer);
		expect(inRegistry(RECURRENCE, line).replace(/\s+\(variables: .*$/, '')).toBe(answer);
	});
});

describe('C5-N4 — le premier rang de la carte', () => {
	const AT_3: readonly Step[] = [...EXPLICIT, { name: 'u', firstIndex: 3 }];
	it('.variations u : étudiée à partir du rang 3, partout', () => {
		expect(inAtelier(AT_3, '.variations u')).toContain('u est étudiée à partir du rang 3.');
		expect(inRegistry(AT_3, '.variations u')).toContain('u est étudiée à partir du rang 3.');
		expect(inRegistry(AT_3, '.variations u')).toContain('pour tout n ≥ 3');
	});
	it('.résoudre u(n) < 10 : les rangs partent de 3', () => {
		expect(inAtelier(AT_3, '.résoudre u(n) < 10')).toBe(inRegistry(AT_3, '.résoudre u(n) < 10'));
		expect(inRegistry(AT_3, '.résoudre u(n) < 10')).toContain('3');
		expect(inRegistry(EXPLICIT, '.résoudre u(n) < 10')).not.toBe(
			inRegistry(AT_3, '.résoudre u(n) < 10')
		);
	});
	it('récurrence au rang 5 : les termes partent de là', () => {
		expect(inAtelier(AT_RANK_5, 'u_{12}')).toBe('15');
		expect(inRegistry(AT_RANK_5, 'u_{12}')).toBe('15');
		expect(inRegistry(AT_RANK_5, 'u(1000)')).toBe('1991');
	});
});

describe('C5-N5 — le premier terme suit la valeur a', () => {
	const FOLLOWS: readonly Step[] = ['a = 2', 'u(n+1) = u(n) + 1', { name: 'u', firstTerm: 'a' }];
	it.each([
		['u(3)', '5'],
		['u(0)', '2']
	])('%s → %s', (line, answer) => {
		expect(inAtelier(FOLLOWS, line)).toBe(answer);
		expect(inRegistry(FOLLOWS, line)).toBe(answer);
	});
});

describe('C5-L1 — exact tant qu’il s’écrit', () => {
	it('fractions', () => {
		const thirds: readonly Step[] = [
			'u(n+1) = u(n)/3',
			{ name: 'u', firstIndex: 1, firstTerm: '1' }
		];
		expect(inAtelier(thirds, 'u(3)')).toBe('1/9');
		expect(inRegistry(thirds, 'u(3)')).toBe('1/9');
	});
	it('décimaux pour une suite écrite en décimaux', () => {
		const decimal: readonly Step[] = ['u(n+1) = 0,5u(n) + 3', 'u(0) = 3'];
		expect(inAtelier(decimal, 'u(3)')).toBe('5,625');
		expect(inRegistry(decimal, 'u(3)')).toBe(inAtelier(decimal, 'u(3)'));
	});
	it('au-delà du flottant : ≈ et écriture scientifique', () => {
		const squares: readonly Step[] = ['u(n+1) = u(n)^2', 'u(0) = 3'];
		expect(inAtelier(squares, 'u(12)')).toMatch(/^≈ .*10\^/);
		expect(inRegistry(squares, 'u(12)')).toBe(ungrouped(inAtelier(squares, 'u(12)')));
	});
});

describe('C5-L2 — un terme dans un terme', () => {
	it('u(u(1)) → 511 (répondait « Fonction inconnue : u »)', () => {
		expect(inAtelier(RECURRENCE, 'u(u(1))')).toBe('511');
		expect(inRegistry(RECURRENCE, 'u(u(1))')).toBe('511');
	});
});

describe('C5-L3 — ce qui ne change pas', () => {
	it('u_n seule reste écrite', () => {
		expect(inAtelier(RECURRENCE, 'u_n')).toBe('u_n');
		expect(inAtelier(EXPLICIT, 'u_n')).toBe('u_n');
	});
	it('u(2) = 5 reste un test', () => {
		expect(inAtelier(RECURRENCE, 'u(2) = 5')).toBe('false');
		expect(defined(RECURRENCE, 'u(2) = 5').object).toMatchObject({ firstIndex: 0, firstTerm: '3' });
	});
	it.each([
		['u(3)', '7'],
		['u_3', '7'],
		['u(a)', '5'],
		['u(u(1))', '7'],
		['u_3 + z', '7+z']
	])('suite explicite : %s → %s', (line, answer) => {
		expect(inAtelier(EXPLICIT, line)).toBe(answer);
		expect(inRegistry(EXPLICIT, line).replace(/\s+\(variables: .*$/, '')).toBe(answer);
	});
});

describe('C5-L4 — le premier terme est toute expression qui a une valeur (Q-C5-1)', () => {
	const RELATION: readonly Step[] = ['a = 2', 'u(n+1) = 2u(n)'];
	it.each([
		['u(0) = 3/2', 'u(2)', '6'],
		['u(0) = 1/3', 'u(1)', '2/3'],
		['u(0) = a + 1', 'u(1)', '6'],
		// Exact tant qu'il s'écrit en fraction ; une racine s'itère en valeur approchée
		['u(0) = sqrt(2)', 'u(1)', '≈ 2,82842712474619'],
		['u_1 = 3/2', 'u(2)', '3']
	])('%s puis %s → %s', (first, line, answer) => {
		const setup = [...RELATION, first];
		expect(atelier(setup).atelier.get('u')).toMatchObject({ status: 'ok' });
		expect(ungrouped(inAtelier(setup, line))).toBe(answer);
		expect(inRegistry(setup, line)).toBe(answer);
	});
	it('sur la ligne de la relation : avec u(0) = 3/2', () => {
		const { object } = defined(['a = 2'], 'u(n+1) = 2u(n) avec u(0) = 3/2');
		expect(object).toMatchObject({ mode: 'recurrence', firstIndex: 0, firstTerm: '3/2' });
	});
	it('a + 1 suit a', () => {
		const s = atelier([...RELATION, 'u(0) = a + 1']);
		runInput(s, 'a = 4');
		const result = runInput(s, 'u(0)');
		expect(result.kind === 'calcul' && result.output).toBe('5');
	});
	it('par la carte aussi', () => {
		expect(inAtelier([...RELATION, { name: 'u', firstTerm: '3/2' }], 'u(1)')).toBe('3');
	});
	it('renommer a : le premier terme suit', () => {
		const s = atelier([...RELATION, 'u(0) = a + 1']);
		expect(s.atelier.rename('a', 'k').ok).toBe(true);
		expect(s.atelier.get('u')).toMatchObject({ firstTerm: 'k + 1', status: 'ok' });
	});
	it('supprimer a : la suite attend, ses termes le disent', () => {
		const s = atelier([...RELATION, 'u(0) = a + 1']);
		s.atelier.remove('a');
		expect(s.atelier.get('u')?.status).toBe('pending');
		const result = runInput(s, 'u(1)');
		expect(result.kind === 'refus' && result.message).toContain('« a »');
	});
	it('la suite ne peut pas être son propre premier terme', () => {
		const s = atelier(RELATION);
		expect(s.atelier.setSequence('u', { firstTerm: 'u(1) + 1' }).ok).toBe(false);
	});
	it('une lettre sans valeur reste refusée, rien ne change', () => {
		const { result, object } = defined([...RELATION, 'u(0) = 5'], 'u(0) = z');
		expect(result.kind).toBe('refus');
		expect(object).toMatchObject({ firstTerm: '5' });
		expect(defined([...RELATION, 'u(0) = 5'], 'u(0) = z + 1').result.kind).toBe('refus');
		expect(defined([...RELATION, 'u(0) = 5'], 'u(0) = u(1)').result.kind).toBe('refus');
	});
});

describe('C5-E1 — les rangs refusés', () => {
	it.each([
		['u(2,5)', RANK('2,5')],
		['u(-1)', RANK('-1')],
		['u(n)', RANK('n')],
		['u(a)', RANK('a')],
		['u(1000)', 'REFUS: u(1000) : le calcul est limité aux 1000 premiers termes.']
	])('%s', (line, refusal) => {
		expect(inAtelier(RECURRENCE, line)).toBe(refusal);
		expect(inRegistry(RECURRENCE, line)).toBe(refusal);
	});
	it.each([
		['u(3)', "REFUS: u(3) n'existe pas : la suite commence au rang 5."],
		['2u(3) + 1', "REFUS: u(3) n'existe pas : la suite commence au rang 5."],
		['u_3', "REFUS: u_3 n'existe pas : la suite commence au rang 5."],
		['u_3 > 5', "REFUS: u_3 n'existe pas : la suite commence au rang 5."],
		['u(u(1))', "REFUS: u(1) n'existe pas : la suite commence au rang 5."]
	])('avant le premier rang : %s', (line, refusal) => {
		expect(inAtelier(AT_RANK_5, line)).toBe(refusal);
		expect(inRegistry(AT_RANK_5, line)).toBe(refusal);
	});
});

describe('C5-E2 — une récurrence dans une commande', () => {
	it.each([
		'.variations u',
		'.variations u_n',
		'.résoudre u_n = 11',
		'.résoudre u(n) > 10',
		'.simplifier u(3)',
		'.simplifier u_3 + 1',
		'.développer u(n+1)'
	])('%s : le refus des récurrences', (line) => {
		expect(inAtelier(RECURRENCE, line)).toBe(IN_COMMAND);
		expect(inRegistry(RECURRENCE, line)).toBe(IN_COMMAND);
	});
	it('.limite u et .dériver u gardent leur phrase', () => {
		expect(inAtelier(RECURRENCE, '.limite u')).toBe(
			'REFUS: u est une suite récurrente : .limite ne sait pas encore en calculer la limite.'
		);
		expect(inAtelier(RECURRENCE, '.dériver u')).toBe(
			"REFUS: « u » est une suite : elle n'a pas de dérivée."
		);
		expect(inAtelier(RECURRENCE, "u'(3)")).toBe(
			"REFUS: « u » est une suite : elle n'a pas de dérivée."
		);
	});
	it.each(['.évaluer u en n=3', '.évaluer u(n) en n=3', '.évaluer u_n en n=3'])(
		'%s répond le terme (Q-C5-2)',
		(line) => {
			expect(inAtelier(RECURRENCE, line)).toContain('31');
			expect(inAtelier(RECURRENCE, line)).not.toContain('REFUS');
			expect(inRegistry(RECURRENCE, line)).toContain('31');
		}
	);
	it('.évaluer u en n=2,5 : le refus du rang', () => {
		expect(inAtelier(RECURRENCE, '.évaluer u en n=2,5')).toBe(RANK('2,5'));
	});
});

describe('C5-E3 — une récurrence en attente d’une valeur', () => {
	const PENDING: readonly Step[] = ['u(n+1) = b u(n)', 'u(0) = 1'];
	const WAITING = "REFUS: En attente de « b », qui n'est pas encore défini.";
	it.each(['u(3)', 'u_3', '2u(3) + 1', 'u_3 > 5'])('%s', (line) => {
		expect(inAtelier(PENDING, line)).toBe(WAITING);
		expect(inRegistry(PENDING, line)).toBe(WAITING);
	});
	it('dans une commande : le refus des récurrences', () => {
		expect(inAtelier(PENDING, '.variations u')).toBe(IN_COMMAND);
		expect(inRegistry(PENDING, '.variations u')).toBe(IN_COMMAND);
	});
});

describe('C5-N3, C5-E4 — définir, comme avant', () => {
	it.each([
		['u(n+1) = 2u(n) + 1', { definition: '2u(n) + 1', firstIndex: 0, firstTerm: '0' }],
		['u_{n+1} = 2u_n + 1', { definition: '2u(n) + 1', firstIndex: 0, firstTerm: '0' }],
		['u(n+1) = 2u(n) + 1 avec u(0) = 3', { firstIndex: 0, firstTerm: '3' }],
		['u(n+1) = 2u(n) avec u_1 = 5', { firstIndex: 1, firstTerm: '5' }]
	])('%s', (line, expected) => {
		const { result, object } = defined(['a = 2'], line);
		expect(result.kind).toBe('definition');
		expect(object).toMatchObject({
			kind: 'sequence',
			mode: 'recurrence',
			status: 'ok',
			...expected
		});
	});
	it('la relation retapée garde le premier terme', () => {
		expect(defined(RECURRENCE, 'u(n+1) = 3u(n)').object).toMatchObject({
			definition: '3u(n)',
			firstTerm: '3'
		});
	});
	it('u(n) = 2n+1 sur une récurrence : la suite devient explicite', () => {
		expect(defined(RECURRENCE, 'u(n) = 2n+1').object).toMatchObject({ mode: 'explicit' });
		expect(inAtelier([...RECURRENCE, 'u(n) = 2n+1'], 'u(3)')).toBe('7');
	});
	it.each([
		['u(n+2) = u(n+1) + u(n)', "Je ne lis qu'une récurrence d'ordre 1"],
		['f(n+1) = 2f(n)', '« f » est déjà une fonction'],
		['a(n+1) = 2a(n)', '« a » est déjà un nombre'],
		['u(n+1) = 2u(n) avec u(2) = 3', 'Après « avec », écris le premier terme'],
		['u(n+1) = 2u(n) avec u(0) = z', 'Le premier terme']
	])('%s : refusé, rien n’est créé', (line, message) => {
		const s = atelier(['a = 2', 'f(x) = x^2']);
		const result = runInput(s, line);
		const text =
			result.kind === 'refus' ? result.message : result.kind === 'calcul' ? result.output : '';
		expect(text).toContain(message);
		expect(s.atelier.get('u')).toBeUndefined();
	});
});

describe('revue de la PR C5', () => {
	const ON_INTERVAL: readonly Step[] = ['f(x) = x^2 sur [0;2]', 'g(x) = x^2'];
	const OUTSIDE = "REFUS: 3 n'est pas dans l'ensemble de définition de f, [0 ; 2].";

	// B1 : la réécriture `f_3` → `f(3)` retirée, le refus « sur » ne voyait plus le terme indicé
	it.each(['f_3', 'f_{3}', 'f_3 + 1', '2f_3', 'f_3 > 1', 'f(3)'])(
		'%s hors de l’ensemble de f : refusé',
		(line) => {
			expect(inAtelier(ON_INTERVAL, line)).toBe(OUTSIDE);
		}
	);
	it('f_1, g_3 : dans l’ensemble, ou sans ensemble', () => {
		expect(inAtelier(ON_INTERVAL, 'f_1')).toBe('1');
		expect(inAtelier(ON_INTERVAL, 'g_3')).toBe('9');
	});

	// I1 : un premier terme sans valeur (f(3) hors de l'ensemble de f) était accepté
	it('u(0) = f(3) avec f sur [0;2] : refusé', () => {
		const { result, object } = defined(
			[...ON_INTERVAL, 'u(n+1) = 2u(n)', 'u(0) = 5'],
			'u(0) = f(3)'
		);
		expect(result.kind).toBe('refus');
		expect(object).toMatchObject({ firstTerm: '5' });
		expect(defined([...ON_INTERVAL, 'u(n+1) = 2u(n)'], 'u(0) = f(1)').object).toMatchObject({
			firstTerm: 'f(1)',
			status: 'ok'
		});
	});

	// I2 : le conseil « précise la variable … pour n » menait au refus des rangs
	it.each(['.résoudre u(n) > b', '.résoudre u(n) + b > 3', '.résoudre u(n) > b pour n'])(
		'%s : le refus des rangs, tout de suite',
		(line) => {
			const refusal =
				'REFUS: Je ne sais pas résoudre sur les rangs une ligne qui a une autre lettre que n.';
			expect(inAtelier(EXPLICIT, line)).toBe(refusal);
			expect(inRegistry(EXPLICIT, line)).toBe(refusal);
		}
	);

	// I3 : l'écho d'une récurrence lue par la porte du registre disait `u(n) = …`
	it('la porte du registre dit « u(n+1) = … » d’une récurrence', () => {
		expect(inRegistry(['a = 2'], 'u(n+1) = 2u(n) + 1')).toBe('u(n+1) = 2u(n) + 1');
	});

	// M2 : « pas u(…) » quand le rang tapé ne se retrouve pas dans la ligne
	it('u(u(1)) avec un rang non entier : pas de « … » dans le refus', () => {
		const thirds: readonly Step[] = ['u(n+1) = u(n)/3', 'u_1 = 3/2'];
		expect(inAtelier(thirds, 'u(u(1))')).toBe(
			'REFUS: Le rang de u doit être un entier positif : u(5), par exemple.'
		);
	});

	// M3 : `.évaluer u en n=3` est une commande, récurrence ou non
	it('.évaluer u en n=3 d’une récurrence rend une ligne de commande', () => {
		expect(runInput(atelier(RECURRENCE), '.évaluer u en n=3')).toMatchObject({
			kind: 'commande',
			input: '.évaluer u en n=3',
			output: '31'
		});
	});
});

describe('garde : ce qui a quitté l’Atelier', () => {
	const calcul = readFileSync(new URL('../../conduite/line.ts', import.meta.url), 'utf8');
	const argumentsFile = readFileSync(
		new URL('../../mathAST/cli/core/context-arguments.ts', import.meta.url),
		'utf8'
	);
	it.each([
		'recurrenceTermsIn',
		'indexedTermsAsCalls',
		'indexedTermsInArgument',
		'typedTermsIn',
		'termsOf',
		'sequenceVariations(',
		'rankSetting',
		'solveOnRanks',
		'startsAt'
	])('plus de %s dans calcul.ts', (name) => {
		expect(calcul).not.toContain(name);
	});
	it('plus de keepSequences', () => {
		expect(argumentsFile).not.toContain('keepSequences');
	});
});
