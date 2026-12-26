/**
 * La famille « suites » au registre (chantier `registre-reference`, phase 0
 * du 2026-11-30, validée par David le 2026-12-01) : `u(n+1) = …` définit une
 * récurrence au registre comme dans l'Atelier, son premier terme s'écrit
 * (`avec u(0) = 3`, ou `u(0) = 3` tapé ensuite — la calculatrice n'a pas de
 * carte), `u_5` répond le terme, `u_n` se lit `u(n)` dans les commandes, et
 * l'écriture du cours `u_n = …` définit, au registre ET dans l'Atelier.
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from '#lib/mathAST/cli/web/__tests__/console-session.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { resolveCommand } from '../commands';
import { isSequence } from '../types';

// =============================================================================
// Décor
// =============================================================================

interface Read {
	readonly refus?: string;
	readonly reponse?: string;
}

/** La réponse du registre à la ligne, après les lignes de mise en place. */
function registre(line: string, setup: readonly string[] = []): Read {
	const session = consoleSession();
	for (const s of setup) {
		const defined = session.runTyped(resolveCommand(s));
		if (!defined.success) throw new Error(`mise en place refusée : ${s} — ${defined.output}`);
	}
	const result = session.runTyped(resolveCommand(line));
	if (!result.success) return { refus: result.error?.message ?? result.output };
	return result.answer === undefined ? {} : { reponse: result.answer };
}

interface AtelierRead {
	readonly atelier: Atelier;
	readonly result: CalcResult;
}

/** La ligne dans l'Atelier, après les lignes de mise en place. */
function atelier(line: string, setup: readonly string[] = []): AtelierRead {
	const session = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const s of setup) runInput(session, s);
	return { atelier: session.atelier, result: runInput(session, line) };
}

/** Le refus de l'Atelier à la ligne, écrit comme celui du registre. */
function atelierRefus(line: string, setup: readonly string[] = []): Read {
	const { result } = atelier(line, setup);
	if (result.kind !== 'refus') throw new Error(`l'Atelier ne refuse pas ${line} : ${result.kind}`);
	return { refus: result.message };
}

/** L'état de l'objet rangé par la ligne, dans une console sur la mémoire des objets (PR C9b). */
function statusOf(line: string, setup: readonly string[] = [], name = 'u'): string | undefined {
	const session = consoleSession(...setup);
	session.runTyped(resolveCommand(line));
	return session.memory.get(name)?.status;
}

/** L'état du même objet dans l'Atelier. */
function atelierStatusOf(
	line: string,
	setup: readonly string[] = [],
	name = 'u'
): string | undefined {
	return atelier(line, setup).atelier.get(name)?.status;
}

function latexOf(read: AtelierRead): string | undefined {
	const { result } = read;
	if (result.kind !== 'calcul' && result.kind !== 'commande') {
		throw new Error(`ligne ${result.kind} : ${JSON.stringify(result).slice(0, 200)}`);
	}
	return result.latex;
}

function sequenceOf(read: AtelierRead, name = 'u') {
	const object = read.atelier.get(name);
	if (!object || !isSequence(object)) throw new Error(`${name} n'est pas une suite`);
	return object;
}

const EXPLICIT = ['u(n) = 2n+1'];
const DOUBLING = ['u(n+1) = 2u(n)', 'u(0) = 3'];

// =============================================================================
// Le registre
// =============================================================================

describe('`u(n+1) = …` définit une récurrence au registre (N1)', () => {
	it('la ligne est acceptée', () => {
		expect(registre('u(n+1) = 0,5u(n)+3').refus).toBeUndefined();
	});

	it.each([
		['u(5)', '5{,}8125'],
		['u_5', '5{,}8125'],
		['u(0)', '0']
	])('sans premier terme écrit, u₀ = 0 : %s → %s', (line, expected) => {
		expect(registre(line, ['u(n+1) = 0,5u(n)+3'])).toEqual({ reponse: expected });
	});

	it('`u(n+1) = u(n)+n` lit aussi le rang', () => {
		expect(registre('u(4)', ['u(n+1) = u(n)+n'])).toEqual({ reponse: '6' });
	});

	it('retaper `u(n) = 2n+1` remet la suite en explicite', () => {
		expect(registre('u(3)', ['u(n+1) = 2u(n)', 'u(n) = 2n+1'])).toEqual({ reponse: '7' });
	});
});

describe('le premier terme d’une récurrence (question 1)', () => {
	it('`avec u(0) = 3` sur la même ligne', () => {
		expect(registre('u(3)', ['u(n+1) = 2u(n)+1 avec u(0) = 3'])).toEqual({ reponse: '31' });
	});

	it('`u(0) = 3` tapé ensuite pose le premier terme', () => {
		const read = registre('u(0) = 3', ['u(n+1) = 2u(n)']);
		expect(read.refus).toBeUndefined();
		expect(read.reponse).not.toBe('\\text{faux}');
		expect(registre('u(3)', DOUBLING)).toEqual({ reponse: '24' });
	});

	it('`u_0 = 3` aussi', () => {
		expect(registre('u_3', ['u(n+1) = 2u(n)', 'u_0 = 3'])).toEqual({ reponse: '24' });
	});

	it('`u(1) = 5` fait commencer la suite au rang 1', () => {
		const setup = ['u(n+1) = 2u(n)', 'u(1) = 5'];
		expect(registre('u(3)', setup)).toEqual({ reponse: '20' });
		expect(registre('u(0)', setup).refus).toBe("u(0) n'existe pas : la suite commence au rang 1.");
	});

	it.each([
		['u(3) = 24', '\\text{vrai}'],
		['u(3) = 25', '\\text{faux}']
	])('un autre rang reste un test : %s → %s', (line, expected) => {
		expect(registre(line, DOUBLING)).toEqual({ reponse: expected });
	});

	it('`u(0) = 3` sur une suite explicite reste un test', () => {
		expect(registre('u(0) = 3', EXPLICIT)).toEqual({ reponse: '\\text{faux}' });
		expect(registre('u(5) = 11', EXPLICIT)).toEqual({ reponse: '\\text{vrai}' });
	});
});

describe('l’écriture du cours `u_n = …` définit (question 2)', () => {
	it('`u_n = 2n+1` définit une suite explicite', () => {
		expect(registre('u_n = 2n+1').refus).toBeUndefined();
		expect(registre('u(5)', ['u_n = 2n+1'])).toEqual({ reponse: '11' });
	});

	it('`u_{n+1} = 2u_n avec u_0 = 3` définit une récurrence', () => {
		expect(registre('u_3', ['u_{n+1} = 2u_n avec u_0 = 3'])).toEqual({ reponse: '24' });
	});

	// Avant C9b, le sac en faisait un test ; la mémoire des objets refuse le nom, comme l'Atelier
	it('`u_5 = 11` : u_5 désigne un terme, le nom est refusé comme dans l’Atelier', () => {
		expect(registre('u_5 = 11', EXPLICIT)).toEqual(atelierRefus('u_5 = 11', EXPLICIT));
	});
});

describe('les termes (N2, L1)', () => {
	it.each([
		['u_5', '11'],
		['u_{12}', '25'],
		['u_3 + 1', '8'],
		['2u_3', '14']
	])('%s → %s', (line, expected) => {
		expect(registre(line, EXPLICIT)).toEqual({ reponse: expected });
	});

	it('un rang non entier est refusé, comme dans l’Atelier', () => {
		expect(registre('u(2,5)', EXPLICIT).refus).toBe(
			'Le rang de u doit être un entier positif : u(5), pas u(2,5).'
		);
	});

	it('une fonction de x garde ses valeurs non entières', () => {
		expect(registre('f(2,5)', ['f(x) = 2x+1'])).toEqual({ reponse: '6' });
	});

	it('un rang trop lointain d’une récurrence dit la limite (E2)', () => {
		expect(registre('u(100000)', DOUBLING).refus).toBe(
			'u(100000) : le calcul est limité aux 1000 premiers termes.'
		);
	});
});

describe('`u_n` se lit `u(n)` dans les commandes (N3)', () => {
	it.each([
		['.simplifier u_{n+1}-u_n', '2'],
		['.simplifier u(n+1)-u(n)', '2'],
		['.résoudre u_n = 11', 'S = \\left\\{ 5 \\right\\}'],
		['.limite u_n en +∞', '+\\infty']
	])('%s → %s', (line, expected) => {
		expect(registre(line, EXPLICIT)).toEqual({ reponse: expected });
	});

	it('`.limite u` sans point : la limite en +∞ (question 5)', () => {
		expect(registre('.limite u', ['u(n) = (2n+1)/(n+3)'])).toEqual({ reponse: '2' });
		expect(registre('.limite u_n', ['u(n) = (2n+1)/(n+3)'])).toEqual({ reponse: '2' });
	});

	it('`.limite f` sans point reste refusée pour une fonction', () => {
		expect(registre('.limite f', ['f(x) = 1/x']).refus).toContain('Il manque le point');
	});
});

describe('une récurrence dans une commande est refusée (E1)', () => {
	it.each([
		['.résoudre u(n) = 5'],
		['.variations u'],
		['.limite u en +∞'],
		['.dériver u'],
		['.simplifier u_{n+1}-u_n']
	])('%s : le refus de l’Atelier', (line) => {
		expect(registre(line, DOUBLING)).toEqual(atelierRefus(line, DOUBLING));
	});
});

describe('ce que le registre ne sait pas définir (E2)', () => {
	it.each([['u(n+2) = u(n+1)+u(n)'], ['u_{n+2} = u_{n+1}+u_n']])(
		'%s : refus qui montre la forme lue',
		(line) => {
			const read = registre(line);
			expect(read.reponse).toBeUndefined();
			expect(read.refus).toContain('u(n+1) =');
		}
	);

	// Avant C9b, le sac refusait ces lignes ; la mémoire des objets les range comme l'Atelier
	it.each([['u(n) = u(n-1)+2'], ['u(n+1) = 2u(n)+'], ["u(n+1) = u'(n)+1"]])(
		'%s : rangée comme dans l’Atelier',
		(line) => {
			expect(statusOf(line)).toEqual(atelierStatusOf(line));
		}
	);
});

// =============================================================================
// L'Atelier
// =============================================================================

describe('dans l’Atelier, l’écriture du cours définit aussi (question 2)', () => {
	it('`u_n = 2n+1` crée une suite explicite', () => {
		const read = atelier('u_n = 2n+1');
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ mode: 'explicit', status: 'ok' });
		expect(latexOf(atelier('u(5)', ['u_n = 2n+1']))).toBe('11');
	});

	it('`u_{n+1} = 0,5u_n+3` crée une récurrence', () => {
		const read = atelier('u_{n+1} = 0,5u_n+3');
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ mode: 'recurrence', status: 'ok' });
	});

	it('`u_0 = 3` sans suite u reste une valeur', () => {
		expect(atelier('u_0 = 3').atelier.get('u_0')?.kind).toBe('value');
	});
});

describe('dans l’Atelier, le premier terme s’écrit aussi (question 1)', () => {
	it.each([['u(0) = 3'], ['u_0 = 3']])('`%s` après la récurrence', (line) => {
		const read = atelier(line, ['u(n+1) = 2u(n)']);
		expect(read.result.kind).toBe('definition');
		expect(sequenceOf(read)).toMatchObject({ firstIndex: 0, firstTerm: '3' });
	});

	it('`avec u(0) = 3` sur la même ligne', () => {
		const read = atelier('u(n+1) = 2u(n)+1 avec u(0) = 3');
		expect(sequenceOf(read)).toMatchObject({ mode: 'recurrence', firstIndex: 0, firstTerm: '3' });
		expect(latexOf(atelier('u(3)', ['u(n+1) = 2u(n)+1 avec u(0) = 3']))).toBe('31');
	});

	it('`u(1) = 5` fait commencer la suite au rang 1', () => {
		const read = atelier('u(1) = 5', ['u(n+1) = 2u(n)']);
		expect(sequenceOf(read)).toMatchObject({ firstIndex: 1, firstTerm: '5' });
	});

	it('un autre rang reste un test', () => {
		expect(latexOf(atelier('u(3) = 24', DOUBLING))).toBe('\\text{vrai}');
	});

	it('`u(0) = 3` sur une suite explicite reste un test', () => {
		expect(latexOf(atelier('u(0) = 3', EXPLICIT))).toBe('\\text{faux}');
	});
});

describe('dans l’Atelier, les commandes lisent `u_n` (N3, question 5)', () => {
	it('`.simplifier u_{n+1}-u_n` → 2', () => {
		expect(latexOf(atelier('.simplifier u_{n+1}-u_n', EXPLICIT))).toBe('2');
	});

	it('`.limite u` sans point : la limite en +∞', () => {
		expect(latexOf(atelier('.limite u', ['u(n) = (2n+1)/(n+3)']))).toContain('= 2');
	});

	it('`.limite f` sans point reste refusée pour une fonction', () => {
		const { result } = atelier('.limite f', ['f(x) = 1/x']);
		expect(result.kind).toBe('refus');
	});
});

// =============================================================================
// Revue de la PR (correctifs)
// =============================================================================

/** Les réponses du registre à chaque ligne, dans une même session ; un refus ne l'arrête pas. */
function registreSuite(lines: readonly string[]): Read[] {
	const session = consoleSession();
	return lines.map((line) => {
		const result = session.runTyped(resolveCommand(line));
		if (!result.success) return { refus: result.error?.message ?? result.output };
		return result.answer === undefined ? {} : { reponse: result.answer };
	});
}

describe('revue', () => {
	const DOUBLING_INLINE = ['u(n+1) = 2u(n) avec u(0) = 3'];

	describe('1. une suite récurrente n’a ni dérivée ni réciproque', () => {
		it.each([["u'(3)"], ["u''(2)"], ["u'(3) = 24"]])('%s', (line) => {
			const read = registre(line, DOUBLING_INLINE);
			expect(read.reponse).toBeUndefined();
			expect(read).toEqual(atelierRefus(line, DOUBLING_INLINE));
		});

		it('u^{-1}(3)', () => {
			const read = registre('u^{-1}(3)', DOUBLING_INLINE);
			expect(read.reponse).toBeUndefined();
			expect(read.refus).toBe("« u » est une suite : elle n'a pas de réciproque.");
		});
	});

	// `.def` et `.undef` sont retirées du registre (PR C9b) : `u(n) = 2n+1` redéfinit u
	// (point 3), `.supprimer u` est un geste de l'Atelier
	describe('2. une suite qui cite une récurrence', () => {
		it('`v(n) = u(n)+1` : rangée comme dans l’Atelier', () => {
			expect(statusOf('v(n) = u(n)+1', DOUBLING, 'v')).toEqual(
				atelierStatusOf('v(n) = u(n)+1', DOUBLING, 'v')
			);
		});
	});

	describe('3. une fonction de x ne devient pas une suite en silence', () => {
		it.each([['f(n+1) = 2f(n)'], ['f_n = 3']])('%s', (line) => {
			expect(registre(line, ['f(x) = x^2']).refus).toBe(
				'« f » est déjà une fonction : supprime-la ou choisis un autre nom pour créer une suite.'
			);
			expect(registre('f(3)', ['f(x) = x^2'])).toEqual({ reponse: '9' });
		});

		it('une suite explicite devient récurrente, et inversement', () => {
			expect(registre('u(3)', ['u(n) = 2n+1', 'u(n+1) = 2u(n) avec u(0) = 3'])).toEqual({
				reponse: '24'
			});
			expect(registre('u(3)', [...DOUBLING, 'u_n = 2n+1'])).toEqual({ reponse: '7' });
		});
	});

	describe('4. un nom qui porte une valeur', () => {
		it.each([['a_n = 3'], ['a(n+1) = 2a(n)']])('`a = 2` puis %s', (line) => {
			expect(registre(line, ['a = 2']).refus).toBe(
				'« a » est déjà un nombre : supprime-le ou choisis un autre nom pour créer une suite.'
			);
		});

		it('`u_0 = 5` puis `u_{n+1} = 2u_n`', () => {
			expect(registre('u_{n+1} = 2u_n', ['u_0 = 5']).refus).toBe(
				'u_0 existe déjà : avec une suite u, u_0 désignerait son terme de rang 0. Renomme u_0, ou choisis un autre nom.'
			);
		});
	});

	describe('5. le premier terme a une valeur dès qu’on le pose', () => {
		it.each([['u(0) = x'], ['u(0) = n'], ['u(0) = u(1)'], ['u(0) = u(0)+1']])(
			'%s tapé seul est refusé, u₀ reste 3',
			(line) => {
				expect(registre(line, DOUBLING)).toEqual(atelierRefus(line, DOUBLING));
				expect(registreSuite([...DOUBLING, line, 'u(1)']).at(-1)).toEqual({ reponse: '6' });
			}
		);

		it('`avec u(0) = 3 et u(1) = 2` est refusée, rien n’est défini', () => {
			const read = registre('u(n+1) = 2u(n) avec u(0) = 3 et u(1) = 2');
			expect(read.reponse).toBeUndefined();
			expect(read.refus).toBeDefined();
			expect(registreSuite(['u(n+1) = 2u(n) avec u(0) = 3 et u(1) = 2', 'u_3']).at(-1)).toEqual({
				reponse: 'u_3'
			});
		});

		it('`u(0) = 1/3` est accepté', () => {
			expect(registre('u(1)', ['u(n+1) = 3u(n)', 'u(0) = 1/3'])).toEqual({ reponse: '1' });
		});
	});

	describe('6. Atelier : un premier terme refusé ne crée pas la carte', () => {
		// `1/3` est accepté depuis la PR C5 (Q-C5-1) : une lettre sans valeur reste refusée
		it('`u(n+1) = 2u(n) avec u(0) = z`', () => {
			const read = atelier('u(n+1) = 2u(n) avec u(0) = z');
			expect(read.result.kind).toBe('refus');
			expect(read.result.kind === 'refus' && read.result.message).toBe(
				"Le premier terme « z » n'a pas de valeur : il faut un nombre, ou un calcul qui en donne un (3/2, a + 1)."
			);
			expect(read.atelier.get('u')).toBeUndefined();
		});
		it('`u(n+1) = 2u(n) avec u(0) = 1/3` crée la carte', () => {
			const read = atelier('u(n+1) = 2u(n) avec u(0) = 1/3');
			expect(read.result.kind).toBe('definition');
			expect(read.atelier.get('u')).toMatchObject({ firstTerm: '1/3', status: 'ok' });
		});
	});

	describe('7. mineurs', () => {
		it('`.limite u` d’une récurrence : le refus de `.limite u en +∞`', () => {
			expect(registre('.limite u', DOUBLING).refus).toBe(
				registre('.limite u en +∞', DOUBLING).refus
			);
			const sans = atelier('.limite u', ['u(n+1) = 2u(n)']).result;
			const avec = atelier('.limite u en +∞', ['u(n+1) = 2u(n)']).result;
			expect(sans.kind).toBe('refus');
			expect(sans).toEqual(avec);
		});

		it('le rang refusé est cité tel que tapé', () => {
			expect(registre('u(5/1)', DOUBLING).refus).toBe(
				'Le rang de u doit être un entier positif : u(5), pas u(5/1).'
			);
		});

		it('`v_n` d’une suite explicite se lit `v(n)` dans le corps d’une récurrence', () => {
			expect(registre('u(2)', ['v(n) = 2n', 'u(n+1) = u(n) + v_n'])).toEqual({ reponse: '2' });
		});
	});
});

// =============================================================================
// V159 — les termes d'une récurrence, exacts tant que c'est possible
// =============================================================================

// V341 : l'Atelier groupe les chiffres, le registre non
const ungrouped = (s: string): string => s.replace(/(?<=\d)(?:\\,|\u202f)(?=\d)/g, '');

describe('V159 — termes d’une récurrence en valeur exacte', () => {
	const DOUBLE = ['u(n+1) = 2u(n) avec u(0) = 1'];
	const TIERS = ['u(n+1) = u(n)/3 avec u(0) = 1'];
	const DECIMALE = ['u(n+1) = 0,5u(n)+3 avec u(0) = 3'];
	const RACINE = ['u(n+1) = \\sqrt{u(n)+2} avec u(0) = 1'];
	const LOGISTIQUE = ['u(n+1) = 3,7u(n)(1-u(n)) avec u(0) = 0,5'];

	it('un grand entier garde tous ses chiffres', () => {
		expect(registre('u(60)', DOUBLE).reponse).toBe('1152921504606846976');
		expect(latexOf(atelier('u(60)', DOUBLE))).toBe('1\\,152\\,921\\,504\\,606\\,846\\,976');
	});

	it('une fraction reste une fraction', () => {
		expect(registre('u(2)', TIERS).reponse).toBe('\\dfrac{1}{9}');
		expect(latexOf(atelier('u(2)', TIERS))).toBe('\\dfrac{1}{9}');
		expect(registre('u(2)+1', TIERS).reponse).toBe('\\dfrac{10}{9}');
		expect(latexOf(atelier('u(2)+1', TIERS))).toBe('\\dfrac{10}{9}');
	});

	it('un premier terme en fraction (registre)', () => {
		expect(registre('u(2)', ['u(n+1) = 2u(n) avec u(0) = 1/3']).reponse).toBe('\\dfrac{4}{3}');
	});

	it('une suite écrite en décimaux répond un décimal exact, sans ≈', () => {
		expect(registre('u(5)', DECIMALE).reponse).toBe('5{,}90625');
		expect(latexOf(atelier('u(5)', DECIMALE))).toBe('5{,}906\\,25');
	});

	it('sans valeur exacte (racine), la réponse est dite ≈', () => {
		expect(registre('u(3)', RACINE).reponse).toBe('\\approx 1{,}98288972274762');
		const read = atelier('u(3)', RACINE);
		expect(latexOf(read)).toBe('\\approx 1{,}982\\,889\\,722\\,747\\,62');
		expect(read.result.kind === 'calcul' && read.result.alternative).toBeFalsy();
	});

	it('un terme approché mêlé à une fraction : le décimal, pas une fraction de flottants', () => {
		expect(registre('u(3)+1/3', RACINE).reponse).toBe('\\approx 2{,}3162');
		expect(latexOf(atelier('u(3)+1/3', RACINE))).toBe('\\approx 2{,}3162');
		expect(registre('u(3) > 1', RACINE).reponse).toBe('\\text{vrai}');
	});

	it('un calcul sur un terme approché ne montre pas plus de 15 chiffres', () => {
		expect(registre('u(1)^2', RACINE).reponse).toBe('\\approx 3{,}0000');
		expect(latexOf(atelier('u(1)^2', RACINE))).toBe('\\approx 3');
	});

	it('exact trop long (plus de 1 000 caractères) : valeur approchée, dite ≈', () => {
		expect(registre('u(20)', LOGISTIQUE).reponse).toMatch(/^\\approx 0{,}\d+$/);
		expect(ungrouped(latexOf(atelier('u(20)', LOGISTIQUE)) ?? '')).toMatch(/^\\approx 0{,}\d+$/);
	});

	it('un test d’égalité se décide sur la valeur exacte', () => {
		expect(registre('u(2) = 1/9', TIERS).reponse).toBe('\\text{vrai}');
	});
});

// =============================================================================
// La note de redéfinition (décision de David, 2026-12-01)
// =============================================================================

describe('`f(x) = 0` quand f existe : f est remplacée, et la réponse le dit', () => {
	function note(line: string, setup: readonly string[]): string | undefined {
		const session = consoleSession();
		for (const s of setup) session.runTyped(resolveCommand(s));
		const result = session.runTyped(resolveCommand(line));
		expect(result.success).toBe(true);
		return result.note;
	}

	it('dit ce que f valait et comment résoudre (l’ancienne formule, f vaut déjà 0)', () => {
		expect(note('f(x) = 0', ['f(x) = x^2'])).toBe(
			'f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0'
		);
		expect(registre('.résoudre x^2 = 0', ['f(x) = x^2', 'f(x) = 0']).reponse).toContain('0');
	});

	it('la même fonction écrite avec une autre lettre : pas de note', () => {
		expect(note('f(t) = t^2', ['f(x) = x^2'])).toBeUndefined();
	});

	it('une suite : remplacée, sans « Pour résoudre »', () => {
		expect(note('u(n) = 0', ['u(n) = 2n'])).toBe('u est remplacée (elle valait 2n).');
	});

	it('f est bien remplacée : la ligne n’est pas lue comme une équation', () => {
		expect(registre('f(3)', ['f(x) = x^2', 'f(x) = 0']).reponse).toBe('0');
	});

	it('pas de note à la première définition, ni quand la même est retapée', () => {
		expect(note('f(x) = x^2', [])).toBeUndefined();
		expect(note('f(x) = x^2', ['f(x) = x^2'])).toBeUndefined();
	});
});
