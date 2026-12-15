/**
 * La lecture d'une ligne qui définit (registre-reference, PR C2) : la FORME du
 * membre de gauche décide, « == » demande toujours.
 */

import { describe, it, expect } from 'vitest';
import {
	NO_NAMES,
	readDefinitionLine,
	SEVERAL_VARIABLES_MESSAGE,
	type KnownKind,
	type KnownNames
} from '../definition-line';

const NONE = NO_NAMES;

/** Les objets de l'appelant ; `ready` : les valeurs prêtes (par défaut, toutes). */
function known(
	entries: Readonly<Record<string, KnownKind>>,
	ready: readonly string[] = Object.keys(entries).filter((name) => entries[name] === 'value')
): KnownNames {
	return {
		names: new Map(Object.entries(entries)),
		values: new Map(ready.map((name) => [name, null]))
	};
}

describe('une ligne qui définit', () => {
	it.each([
		['a = 2', { name: 'a', body: '2' }],
		['u_1 = 3', { name: 'u_1', body: '3' }],
		['f(x) = 2x+3', { name: 'f', parameter: 'x', body: '2x+3' }],
		['f (t)=t^2', { name: 'f', parameter: 't', body: 't^2' }],
		['u(n) = 2n+1', { name: 'u', parameter: 'n', body: '2n+1' }],
		['f\\left(x\\right)=2x+3', { name: 'f', parameter: 'x', body: '2x+3' }],
		['h = x^2', { name: 'h', body: 'x^2' }],
		['a = 2 = 2', { name: 'a', body: '2 = 2' }]
	])('%s', (line, expected) => {
		expect(readDefinitionLine(line, NONE)).toEqual({ reads: 'definition', line: expected });
	});

	it('redéfinit un objet qui existe : la lecture ne juge pas le contenu', () => {
		const names = known({ f: 'function', a: 'value' });
		expect(readDefinitionLine('f(x) = 0', names)?.reads).toBe('definition');
		expect(readDefinitionLine('a = 3', names)?.reads).toBe('definition');
		expect(readDefinitionLine('a(n) = 3', names)?.reads).toBe('definition');
	});
});

describe('une question, pas une définition', () => {
	it.each(['f(2) = 4', '2a = 4', 'a + 1 = 3', 'sin(x) = 2', 'ab = 3', '3 = a', 'u(0) = 3'])(
		'%s',
		(line) => {
			expect(readDefinitionLine(line, NONE)).toBeNull();
		}
	);

	it.each(['a == 2', 'f(x) == 4', 'a => 2'])('%s : « == » ne définit jamais', (line) => {
		expect(readDefinitionLine(line, known({ a: 'value', f: 'function' }))).toBeNull();
	});

	it('f(a) = 4 quand a est une valeur et f une fonction (ou une suite)', () => {
		expect(readDefinitionLine('f(a) = 4', known({ a: 'value', f: 'function' }))).toBeNull();
		expect(readDefinitionLine('u(a) = 4', known({ a: 'value', u: 'sequence' }))).toBeNull();
	});

	it('f(a) = 4 quand a est en attente reste une définition : le calcul lirait a comme une lettre', () => {
		const pending = known({ a: 'value', f: 'function' }, []);
		expect(readDefinitionLine('f(a) = 4', pending)?.reads).toBe('definition');
	});

	it('f(a) = 4 quand f n’existe pas reste une définition : le rangement refusera la lettre', () => {
		expect(readDefinitionLine('f(a) = 4', known({ a: 'value' }))?.reads).toBe('definition');
	});

	it('f(t) = t^2 quand f existe et t est libre : une redéfinition', () => {
		expect(readDefinitionLine('f(t) = t^2', known({ f: 'function' }))?.reads).toBe('definition');
	});
});

describe('plusieurs variables', () => {
	it.each(['f(x,y) = x+y', 'f(x, y, z) = x', 'g\\left(a,b\\right)=a b'])(
		'%s est refusée',
		(line) => {
			expect(readDefinitionLine(line, NONE)).toEqual({
				reads: 'refusal',
				message: SEVERAL_VARIABLES_MESSAGE
			});
		}
	);

	it('f(1,5) = 2,25 : une virgule décimale, une question', () => {
		expect(readDefinitionLine('f(1,5) = 2,25', NONE)).toBeNull();
	});
});

describe('une suite récurrente (PR C5)', () => {
	const RECURRENT: KnownNames = {
		...known({ u: 'sequence', a: 'value' }),
		recurrences: new Map([['u', null]])
	};

	it('u(n+1) = … définit une récurrence', () => {
		expect(readDefinitionLine('u(n+1) = 2u(n) + 1', NONE)).toEqual({
			reads: 'definition',
			line: { name: 'u', parameter: 'n', body: '2u(n) + 1', recurrence: {} }
		});
		expect(readDefinitionLine('u\\left(n+1\\right)=2u(n)', NONE)?.reads).toBe('definition');
	});

	it('avec u(0) = 3/2 : le premier terme, tel que tapé', () => {
		expect(readDefinitionLine('u(n+1) = 2u(n) avec u_1 = 3/2', NONE)).toEqual({
			reads: 'definition',
			line: {
				name: 'u',
				parameter: 'n',
				body: '2u(n)',
				recurrence: { first: { index: 1, term: '3/2' } }
			}
		});
	});

	it('après « avec », un autre rang ou une autre suite : refus', () => {
		for (const line of ['u(n+1) = 2u(n) avec u(2) = 3', 'u(n+1) = 2u(n) avec v(0) = 3']) {
			expect(readDefinitionLine(line, NONE)).toEqual({
				reads: 'refusal',
				message: 'Après « avec », écris le premier terme : u(0) = 3, par exemple.'
			});
		}
	});

	it('u(n+1) == 7 demande', () => {
		expect(readDefinitionLine('u(n+1) == 7', NONE)).toBeNull();
	});

	it.each([
		['u(0) = 3', 0, '3'],
		['u_0 = a + 1', 0, 'a + 1'],
		['u(1) = 3/2', 1, '3/2'],
		['u_{1} = 5', 1, '5']
	])('%s : le premier terme d’une récurrence qui existe', (line, index, term) => {
		expect(readDefinitionLine(line, RECURRENT)).toEqual({
			reads: 'first-term',
			name: 'u',
			index,
			term
		});
	});

	it('un autre rang, une suite explicite : pas un premier terme', () => {
		expect(readDefinitionLine('u(2) = 5', RECURRENT)).toBeNull();
		expect(readDefinitionLine('u(0) = 3', known({ u: 'sequence' }))).toBeNull();
		expect(readDefinitionLine('u(0) == 3', RECURRENT)).toBeNull();
	});
});
