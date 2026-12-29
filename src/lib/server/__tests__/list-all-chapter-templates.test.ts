/**
 * Tous les modèles du professeur, au-delà d'une page
 * ==================================================
 *
 * Le dialogue « Créer depuis un modèle » lisait une page de 100 modèles : à
 * partir du 101e, des modèles n'étaient plus proposés, sans rien dire.
 */

import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { listAllChapterTemplates } from '../chapter-templates';

/** Client factice : `chapter_templates` se lit par `range`, le reste est vide. */
function clientAvec(total: number, pageEnPanne?: number) {
	const lignes = Array.from({ length: total }, (_, i) => ({
		id: `modele-${i}`,
		title: `Chapitre ${i}`,
		grades: ['6'],
		status: 'published',
		created_by: 'prof',
		profiles: null
	}));
	const from = (table: string) => {
		let bornes: [number, number] = [0, 0];
		const requete = {
			select: () => requete,
			eq: () => requete,
			in: () => requete,
			is: () => requete,
			order: () => requete,
			range: (debut: number, fin: number) => {
				bornes = [debut, fin];
				return requete;
			},
			then: (resoudre: (r: unknown) => unknown) => {
				if (table !== 'chapter_templates') return resoudre({ data: [], error: null });
				if (pageEnPanne !== undefined && bornes[0] === pageEnPanne * 100) {
					return resoudre({ data: null, error: { message: 'panne' }, count: null });
				}
				return resoudre({
					data: lignes.slice(bornes[0], bornes[1] + 1),
					error: null,
					count: total
				});
			}
		};
		return requete;
	};
	return { from } as unknown as SupabaseClient<Database>;
}

describe('listAllChapterTemplates', () => {
	it.each([0, 100, 112, 230])('%i modèles : tous rendus, une fois chacun', async (total) => {
		const { data, error } = await listAllChapterTemplates('prof', clientAvec(total));
		expect(error).toBeNull();
		expect(new Set(data.map((m) => m.id)).size).toBe(total);
		expect(data).toHaveLength(total);
	});

	it('une page en panne : une erreur, jamais une liste amputée', async () => {
		const { data, error } = await listAllChapterTemplates('prof', clientAvec(112, 1));
		expect(error).not.toBeNull();
		expect(data).toEqual([]);
	});
});
