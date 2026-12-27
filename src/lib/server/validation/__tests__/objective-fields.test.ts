/**
 * Groupe et listes de modèles d'un objectif (objectifs-chapitre, étape 3, PR 2)
 * ============================================================================
 * Mêmes bornes que la base (migration 20261227124450) : groupe rogné, 100
 * caractères ; listes de 50 modèles au plus, sans doublon.
 */

import { describe, it, expect } from 'vitest';
import {
	createChecklistItemSchema,
	objectiveFormFields,
	updateChecklistItemSchema
} from '../chapters';

const uuid = (n: number) => `11111111-1111-4111-8111-${String(n).padStart(12, '0')}`;

function form(fields: Record<string, string>): FormData {
	const data = new FormData();
	for (const [key, value] of Object.entries(fields)) data.set(key, value);
	return data;
}

function parse(fields: Record<string, string>) {
	return updateChecklistItemSchema.safeParse(objectiveFormFields(form(fields)));
}

describe('objectiveFormFields + updateChecklistItemSchema', () => {
	it('lit le groupe rogné et les deux listes, dans l’ordre', () => {
		const r = parse({
			content: 'Factoriser',
			groupName: '  Formes ',
			practiceTemplateIds: JSON.stringify([uuid(2), uuid(1)]),
			testTemplateIds: JSON.stringify([uuid(3)])
		});
		expect(r.data).toEqual({
			content: 'Factoriser',
			groupName: 'Formes',
			practiceTemplateIds: [uuid(2), uuid(1)],
			testTemplateIds: [uuid(3)]
		});
	});

	it('groupe vide ou blanc = sans groupe', () => {
		expect(parse({ groupName: '   ' }).data).toEqual({ groupName: null });
	});

	it('champ absent = inchangé (vieil onglet)', () => {
		expect(parse({ content: 'Factoriser' }).data).toEqual({ content: 'Factoriser' });
	});

	it('un doublon n’est gardé qu’une fois, à sa première place', () => {
		const r = parse({ testTemplateIds: JSON.stringify([uuid(1), uuid(2), uuid(1)]) });
		expect(r.data?.testTemplateIds).toEqual([uuid(1), uuid(2)]);
	});

	it('50 modèles passent, 51 sont refusés', () => {
		const ids = Array.from({ length: 51 }, (_, i) => uuid(i));
		expect(parse({ practiceTemplateIds: JSON.stringify(ids.slice(0, 50)) }).success).toBe(true);
		expect(parse({ practiceTemplateIds: JSON.stringify(ids) }).success).toBe(false);
	});

	it.each(['pas du json', '"texte"', '[1]', '["pas-un-uuid"]', '[null]', ''])(
		'liste illisible refusée, jamais lue comme vide : %s',
		(value) => {
			expect(parse({ testTemplateIds: value }).success).toBe(false);
		}
	);

	it('groupe de plus de 100 caractères refusé', () => {
		expect(parse({ groupName: 'a'.repeat(100) }).success).toBe(true);
		expect(parse({ groupName: 'a'.repeat(101) }).success).toBe(false);
	});

	it('la création prend les mêmes champs', () => {
		const r = createChecklistItemSchema.safeParse({
			chapterId: uuid(9),
			...objectiveFormFields(
				form({ content: 'Factoriser', groupName: 'Formes', testTemplateIds: `["${uuid(1)}"]` })
			)
		});
		expect(r.data).toMatchObject({ groupName: 'Formes', testTemplateIds: [uuid(1)] });
	});
});
