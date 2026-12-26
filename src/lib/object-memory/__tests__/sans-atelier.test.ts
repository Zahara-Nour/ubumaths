/**
 * La mémoire des objets vit sans l'Atelier (ADR 0048, fin de l'étape A, PR A6) :
 * les calculateurs voisins la lisent, elle, et plus l'outil qui la porte. Une
 * mémoire créée seule, sans rangement prêté, juge donc de vrais objets.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { expressionOf, termsOf } from '#lib/atelier/engine.ts';
import { reciprocalName } from '#lib/atelier/names.ts';
import { ObjectMemory, type ObjectStore } from '../object-memory';
import { plainStore } from './rangement';

/** a = 2, f(x) = a x + 3, u(n) = 2n + a : trois genres qui se citent. */
function linked(store?: ObjectStore): ObjectMemory {
	const memory = new ObjectMemory({ store });
	memory.create({ kind: 'value', name: 'a', definition: '2' }, 'text');
	memory.create({ kind: 'function', name: 'f', definition: 'a x + 3' }, 'text');
	memory.create({ kind: 'sequence', name: 'u', definition: '2n+a' }, 'text');
	return memory;
}

describe('une mémoire seule, sans rangement prêté', () => {
	it('range dans son propre tableau et juge des objets qui se citent', () => {
		const memory = linked();
		expect(memory.objects.map((o) => [o.name, o.status])).toEqual([
			['a', 'ok'],
			['f', 'ok'],
			['u', 'ok']
		]);
		expect(expressionOf(memory, 'f')).toEqual({ ok: true, expression: '2x+3' });
		const terms = termsOf(memory, 'u', 2);
		expect(terms.ok && terms.terms).toEqual([
			{ n: 0, value: 2 },
			{ n: 1, value: 4 },
			{ n: 2, value: 6 }
		]);
	});

	it('deux mémoires ne partagent rien', () => {
		const first = linked();
		const second = new ObjectMemory();
		second.create({ kind: 'value', name: 'a', definition: '10' }, 'text');
		second.create({ kind: 'function', name: 'f', definition: 'a x' }, 'text');
		expect(expressionOf(first, 'f')).toEqual({ ok: true, expression: '2x+3' });
		expect(expressionOf(second, 'f')).toEqual({ ok: true, expression: '10x' });
	});

	it('une valeur redéfinie fait suivre ce qui la cite', () => {
		const memory = linked();
		memory.update('a', '5', 'text');
		expect(expressionOf(memory, 'f')).toEqual({ ok: true, expression: '5x+3' });
	});
});

describe('la réciproque', () => {
	it('se calcule à la volée, sans carte', () => {
		const outcome = linked().reciprocalOutcome('f');
		expect(outcome.ok && outcome.text).toBe('f⁻¹(x) = (x-3)/a, ℝ → ℝ');
	});

	it('la carte f⁻¹ suit l’intervalle rangé, puis son retrait', () => {
		const memory = linked();
		const name = reciprocalName('f');
		memory.create({ kind: 'function', name }, 'text');
		expect(memory.get(name)).toMatchObject({ status: 'ok', definition: '{x-3}/a' });
		memory.setReciprocalOn(name, '[0;1]');
		expect(memory.get(name)).toMatchObject({ reciprocalOn: '[0;1]', interval: '[3 ; 5]' });
		const outcome = memory.reciprocalOutcome('f');
		expect(outcome.ok && outcome.interval).toBe('[3 ; 5]');
		memory.setReciprocalOn(name, undefined);
		const back = memory.get(name);
		expect(back).toMatchObject({ status: 'ok', definition: '{x-3}/a' });
		expect(back !== undefined && 'reciprocalOn' in back).toBe(false);
		expect(back !== undefined && 'interval' in back).toBe(false);
	});

	it('ranger un intervalle sur autre chose qu’une fonction ne fait rien', () => {
		const store = plainStore();
		const memory = linked(store);
		const before = store.revision;
		memory.setReciprocalOn('a', '[0;1]');
		memory.setReciprocalOn('absent', '[0;1]');
		expect(store.revision).toBe(before);
		expect(memory.get('a')).not.toHaveProperty('reciprocalOn');
	});
});

describe('l’unité d’angle est un réglage de la mémoire', () => {
	function withAngle(memory: ObjectMemory): ObjectMemory {
		for (const [name, definition] of [
			['A', '(0;0)'],
			['B', '(4;0)'],
			['C', '(4;3)']
		]) {
			memory.create({ kind: 'point', name, definition }, 'text');
		}
		memory.create({ kind: 'value', name: 'T', definition: 'angle(B, A, C)' }, 'text');
		return memory;
	}

	it('degrés au départ ; la changer recalcule une mesure d’angle', () => {
		const store = plainStore();
		const memory = withAngle(new ObjectMemory({ store }));
		expect(memory.angleUnit).toBe('deg');
		expect(memory.measuredOf(memory.get('T')!)).toMatchObject({
			ok: true,
			text: '((36.86989764584401)[°])'
		});
		const before = store.revision;
		memory.setAngleUnit('rad');
		expect(memory.angleUnit).toBe('rad');
		expect(store.revision).toBeGreaterThan(before);
		expect(memory.measuredOf(memory.get('T')!)).toMatchObject({
			ok: true,
			text: '((0.6435011087932841)[rad])'
		});
	});

	it('la même unité ne recalcule rien', () => {
		const store = plainStore();
		const memory = withAngle(new ObjectMemory({ store }));
		const before = store.revision;
		memory.setAngleUnit('deg');
		expect(store.revision).toBe(before);
	});

	it('elle se range dans le rangement prêté, que l’outil suit', () => {
		const store = plainStore();
		const memory = withAngle(new ObjectMemory({ store }));
		memory.setAngleUnit('rad');
		expect(store.angleUnit).toBe('rad');
	});
});

describe('relever', () => {
	it('pose chaque définition, lit, puis rend la liste telle qu’elle était', () => {
		const memory = linked();
		const before = JSON.stringify(memory.objects);
		const read = memory.sweep('a', ['5', '7'], () => {
			const f = expressionOf(memory, 'f');
			return f.ok ? f.expression : null;
		});
		expect(read).toEqual(['5x+3', '7x+3']);
		expect(JSON.stringify(memory.objects)).toBe(before);
		expect(expressionOf(memory, 'f')).toEqual({ ok: true, expression: '2x+3' });
	});

	it('un objet absent ne relève rien', () => {
		const store = plainStore();
		const memory = linked(store);
		const before = store.revision;
		expect(memory.sweep('absent', ['1'], () => 1)).toEqual([]);
		expect(store.revision).toBe(before);
	});
});

describe('garde : les calculateurs voisins ne connaissent plus l’Atelier', () => {
	const NEIGHBOURS = [
		'engine.ts',
		'construction.ts',
		'measures.ts',
		'reciprocal.ts',
		'formula.ts',
		'figure-sync.ts'
	];

	it.each(NEIGHBOURS)('%s ne cite pas le module de l’Atelier, même pour un type', (file) => {
		const source = readFileSync(new URL(`../../atelier/${file}`, import.meta.url), 'utf8');
		expect(source).toMatch(/object-memory\/object-memory/);
		expect(source).not.toMatch(/atelier\.svelte/);
	});

	it('la mémoire non plus', () => {
		const source = readFileSync(new URL('../object-memory.ts', import.meta.url), 'utf8');
		expect(source).not.toMatch(/atelier\.svelte/);
		expect(source).not.toMatch(/#host\b/);
	});
});

/**
 * Les écritures directes du rangement prêté que l'outil n'a pas le droit de faire.
 *
 * ⚠️ Une garde de texte : elle ne voit ni un alias (`const list = this.items;
 * list[0] = …`), ni l'écriture d'un champ d'objet (`this.items[i].x = …`), ni un
 * opérateur composé (`??=`). Les accesseurs du prêt (`= value;`) sont comptés
 * à part, un par champ.
 */
export function directStoreWrites(source: string): string[] {
	const code = source
		.split('\n')
		.filter((line) => !/^\s*(\*|\/\/|\/\*)/.test(line))
		.join('\n');
	const found = (pattern: RegExp) => [...code.matchAll(pattern)].map((match) => match[0]);
	const MUTATORS = 'push|pop|shift|unshift|splice|sort|reverse|fill|copyWithin';
	return [
		// une case de la liste, ou sa longueur
		...found(/\bitems\s*\[[^\]\n]*\]\s*=(?!=)/g),
		...found(/\bitems\.length\s*=(?!=)/g),
		...found(new RegExp(`\\bitems\\.(${MUTATORS})\\(`, 'g')),
		// la liste entière, hors du seul accesseur du prêt (`this.items = value`)
		...found(/\bthis\.items\s*=(?!=)(?!\s*value;)/g),
		// les cellules et les titres de la grille
		...found(/\bthis\.(cells|titles)\.(set|delete|clear)\(/g),
		// les valeurs des formules et l'unité d'angle, hors de leur accesseur du prêt
		...found(/\bthis\.#(values|angleUnit)\s*=(?!=)(?!\s*value;)/g)
	];
}

describe('garde de fin d’étape A : seule la mémoire écrit dans le rangement prêté', () => {
	const source = readFileSync(new URL('../../atelier/atelier.svelte.ts', import.meta.url), 'utf8');

	it('l’Atelier n’écrit ni la liste, ni la grille, ni l’unité d’angle à côté de sa mémoire', () => {
		expect(directStoreWrites(source)).toEqual([]);
	});

	it('il prête son tableau, ses valeurs et son unité d’angle, par un seul accesseur chacun', () => {
		expect(source.match(/\bthis\.items\s*=\s*value;/g)).toHaveLength(1);
		expect(source.match(/\bthis\.#angleUnit\s*=\s*value;/g)).toHaveLength(1);
		expect(source.match(/\bthis\.#values\s*=\s*value;/g)).toHaveLength(1);
		expect(source).toMatch(/new ObjectMemory\(\{\s*store: this\.#ownStore\(\)/);
	});

	it('la garde voit chaque forme d’écriture', () => {
		const seen = directStoreWrites(
			[
				'this.items[index] = next;',
				'items[0] = next;',
				'this.items = saved;',
				'this.items.push(next);',
				'this.items.length = 0;',
				'this.cells.set(address, text);',
				'this.titles.delete(column);',
				'this.#angleUnit = unit;',
				'this.#values = new Map();',
				// lectures et accesseurs du prêt : permis
				'// this.items[index] = next;',
				'const current = this.items[index];',
				'if (this.items[index] === next) return;',
				'this.items = value;',
				'this.#values = value;',
				'this.#angleUnit = value;'
			].join('\n')
		);
		expect(seen).toHaveLength(9);
	});
});
