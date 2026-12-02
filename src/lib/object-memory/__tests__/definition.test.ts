/**
 * Ranger ce qu'une ligne définit, en deux temps (registre-reference, PR C2) :
 * `planDefinition` dit ce que la ligne ferait — et l'objet qu'elle remplacerait —
 * sans rien écrire ; `storeDefinition` range.
 */

import { describe, it, expect } from 'vitest';
import { ObjectMemory } from '../object-memory';
import { planDefinition, storeDefinition, type DefinitionPlan } from '../definition';
import type { DefinitionLine } from '#lib/mathAST/cli/core/definition-line.ts';

function memoryWith(lines: readonly DefinitionLine[]): ObjectMemory {
	const memory = new ObjectMemory();
	for (const line of lines) {
		const planned = planDefinition(memory, line, 'text');
		if (!planned.ok) throw new Error(planned.message);
		storeDefinition(memory, planned.plan);
	}
	return memory;
}

function planOf(memory: ObjectMemory, line: DefinitionLine): DefinitionPlan {
	const planned = planDefinition(memory, line, 'text');
	if (!planned.ok) throw new Error(planned.message);
	return planned.plan;
}

function refusalOf(memory: ObjectMemory, line: DefinitionLine): string {
	const planned = planDefinition(memory, line, 'text');
	if (planned.ok) throw new Error('attendu un refus');
	return planned.message;
}

const F: DefinitionLine = { name: 'f', parameter: 'x', body: 'x^2' };
const A: DefinitionLine = { name: 'a', body: '2' };

describe('premier temps : lire sans ranger', () => {
	it('une création : pas d’objet existant, et la mémoire reste vide', () => {
		const memory = new ObjectMemory();
		const plan = planOf(memory, { name: 'g', parameter: 't', body: 't^2' });
		expect(plan).toMatchObject({ name: 'g', kind: 'function', definition: 'x^2', letter: 't' });
		expect(plan.existing).toBeUndefined();
		expect(memory.objects).toEqual([]);
	});

	it('une redéfinition : le plan nomme l’objet existant, qui n’a pas bougé (besoin de « calc »)', () => {
		const memory = memoryWith([F]);
		const plan = planOf(memory, { name: 'f', parameter: 'x', body: '0' });
		expect(plan.existing).toMatchObject({ name: 'f', kind: 'function', definition: 'x^2' });
		expect(plan.replacementNote).toBe(
			'f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0'
		);
		expect(memory.get('f')?.definition).toBe('x^2');
	});

	it('le genre annoncé : valeur, fonction sans parenthèses, suite', () => {
		const memory = new ObjectMemory();
		expect(planOf(memory, A).kind).toBe('value');
		expect(planOf(memory, { name: 'h', body: 'x^2' }).kind).toBe('function');
		expect(planOf(memory, { name: 'u', parameter: 'n', body: '2n+1' }).kind).toBe('sequence');
	});
});

describe('second temps : ranger', () => {
	it('crée, puis redéfinit avec la note', () => {
		const memory = new ObjectMemory();
		const created = storeDefinition(memory, planOf(memory, F));
		expect(created).toMatchObject({ ok: true, created: true, note: null });
		const replaced = storeDefinition(memory, planOf(memory, { ...F, body: '2x' }));
		expect(replaced).toMatchObject({ ok: true, created: false });
		expect(replaced.ok && replaced.note).toContain('f est remplacée (elle valait x^2)');
		expect(memory.get('f')?.definition).toBe('2x');
	});

	it('f = t + 1 redéfinit f(t) dans SA lettre', () => {
		const memory = memoryWith([{ name: 'f', parameter: 't', body: 't^2' }]);
		storeDefinition(memory, planOf(memory, { name: 'f', body: 't + 1' }));
		expect(memory.get('f')).toMatchObject({ definition: 'x + 1', letter: 't' });
	});
});

describe('refus, sans rien écrire', () => {
	it('le genre ne change pas', () => {
		const memory = memoryWith([A, F]);
		expect(refusalOf(memory, { name: 'a', parameter: 'n', body: '3' })).toBe(
			'« a » est déjà un nombre : supprime-le ou choisis un autre nom pour créer une suite.'
		);
		expect(refusalOf(memory, { name: 'f', parameter: 'n', body: '2n' })).toBe(
			'« f » est déjà une fonction : supprime-la ou choisis un autre nom pour créer une suite.'
		);
		expect(memory.get('a')?.definition).toBe('2');
	});

	it('un nom réservé, une lettre déjà prise, x dans une fonction de t', () => {
		const memory = memoryWith([A]);
		expect(refusalOf(memory, { name: 'x', body: '3' })).toContain('« x » est réservé');
		expect(refusalOf(memory, { name: 'f', parameter: 'a', body: '4' })).toContain(
			'il ne peut pas être la variable de f'
		);
		expect(refusalOf(memory, { name: 'f', parameter: 't', body: 't^2 + x' })).toContain(
			"x n'y a pas de sens"
		);
		expect(memory.names).toEqual(['a']);
	});
});
