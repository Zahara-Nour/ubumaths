/**
 * Maîtrise des séries du bloc « Je vérifie que j'ai compris » (bilan-chapitre, PR 3)
 * ==================================================================================
 *
 * Règle validée par David (2026-12-01) : pour un modèle, on garde la DERNIÈRE
 * réponse de chaque jour (heure de Paris) ; réussi si elle était juste sur les
 * DEUX DERNIERS jours où l'élève y a répondu.
 */

import { describe, it, expect } from 'vitest';
import {
	readClassMastery,
	readStudentMastery,
	seriesMastery,
	templateMastery,
	type MasteryTrace
} from '../series-mastery';

// Données fictives
const T1 = '11111111-1111-4111-8111-111111111111';
const T2 = '22222222-2222-4222-8222-222222222222';
const T3 = '33333333-3333-4333-8333-333333333333';

function trace(templateId: string, createdAt: string, success: boolean): MasteryTrace {
	return { templateId, createdAt, success };
}

describe('templateMastery — règle des deux derniers jours', () => {
	it('juste deux jours différents → réussi', () => {
		const m = templateMastery([
			trace(T1, '2026-11-28T09:00:00Z', true),
			trace(T1, '2026-11-30T09:00:00Z', true)
		]);
		expect(m.mastered.has(T1)).toBe(true);
		expect(m.answered.has(T1)).toBe(true);
	});

	it('juste deux fois le même jour → pas encore réussi', () => {
		const m = templateMastery([
			trace(T1, '2026-11-30T08:00:00Z', true),
			trace(T1, '2026-11-30T15:00:00Z', true)
		]);
		expect(m.mastered.has(T1)).toBe(false);
		expect(m.answered.has(T1)).toBe(true);
	});

	it('la dernière réponse du jour fait foi (faux puis juste = juste)', () => {
		const m = templateMastery([
			trace(T1, '2026-11-29T08:00:00Z', false),
			trace(T1, '2026-11-29T09:00:00Z', true),
			trace(T1, '2026-11-30T09:00:00Z', true)
		]);
		expect(m.mastered.has(T1)).toBe(true);
	});

	it('juste puis faux le même jour = faux ce jour-là', () => {
		const m = templateMastery([
			trace(T1, '2026-11-29T09:00:00Z', true),
			trace(T1, '2026-11-30T08:00:00Z', true),
			trace(T1, '2026-11-30T09:00:00Z', false)
		]);
		expect(m.mastered.has(T1)).toBe(false);
	});

	it('seuls les deux DERNIERS jours comptent', () => {
		const repris = templateMastery([
			trace(T1, '2026-11-20T09:00:00Z', false),
			trace(T1, '2026-11-25T09:00:00Z', true),
			trace(T1, '2026-11-27T09:00:00Z', true)
		]);
		expect(repris.mastered.has(T1)).toBe(true);
		const perdu = templateMastery([
			trace(T1, '2026-11-20T09:00:00Z', true),
			trace(T1, '2026-11-25T09:00:00Z', true),
			trace(T1, '2026-11-27T09:00:00Z', false)
		]);
		expect(perdu.mastered.has(T1)).toBe(false);
	});

	it("le jour est celui de Paris, pas d'UTC", () => {
		// 23 h 30 à Paris le 30, puis 0 h 30 à Paris le 1er : deux jours
		const deuxJours = templateMastery([
			trace(T1, '2026-11-30T22:30:00Z', true),
			trace(T1, '2026-11-30T23:30:00Z', true)
		]);
		expect(deuxJours.mastered.has(T1)).toBe(true);
		// 0 h 30 et 11 h à Paris le 1er : un seul jour (deux jours d'UTC)
		const unJour = templateMastery([
			trace(T1, '2026-11-30T23:30:00Z', true),
			trace(T1, '2026-12-01T10:00:00Z', true)
		]);
		expect(unJour.mastered.has(T1)).toBe(false);
	});

	it("l'ordre d'arrivée des traces ne change rien", () => {
		const m = templateMastery([
			trace(T1, '2026-11-30T09:00:00Z', true),
			trace(T1, '2026-11-29T09:00:00Z', true),
			trace(T1, '2026-11-30T08:00:00Z', false)
		]);
		expect(m.mastered.has(T1)).toBe(true);
	});

	it('chaque modèle est jugé à part', () => {
		const m = templateMastery([
			trace(T1, '2026-11-29T09:00:00Z', true),
			trace(T1, '2026-11-30T09:00:00Z', true),
			trace(T2, '2026-11-30T09:00:00Z', true)
		]);
		expect([...m.mastered]).toEqual([T1]);
		expect([...m.answered].sort()).toEqual([T1, T2]);
	});
});

describe('seriesMastery — une carte', () => {
	const m = templateMastery([
		trace(T1, '2026-11-29T09:00:00Z', true),
		trace(T1, '2026-11-30T09:00:00Z', true),
		trace(T2, '2026-11-30T09:00:00Z', false)
	]);

	it('compte les modèles réussis sur les modèles de la série (M3 : réussi ailleurs compte)', () => {
		expect(seriesMastery([T1, T2, T3], m)).toEqual({ mastered: 1, total: 3, started: true });
	});

	it('aucune réponse à ses modèles → pas commencée (M1)', () => {
		expect(seriesMastery([T3], m)).toEqual({ mastered: 0, total: 1, started: false });
	});

	it('tous réussis', () => {
		expect(seriesMastery([T1], m)).toEqual({ mastered: 1, total: 1, started: true });
	});

	it('un modèle répété ne compte qu’une fois (L2)', () => {
		expect(seriesMastery([T1, T1, T2], m)).toEqual({ mastered: 1, total: 2, started: true });
	});
});

describe('readStudentMastery — lecture', () => {
	/** Client minimal : `from().select().eq().in().not().order().range()`, paginé comme PostgREST */
	function client(result: { data: unknown[] | null; error: unknown }) {
		const calls: {
			table: string;
			eq: [string, string][];
			not: [string, string, unknown][];
			ranges: [number, number][];
		} = { table: '', eq: [], not: [], ranges: [] };
		const chain = {
			select: () => chain,
			eq: (col: string, val: string) => {
				calls.eq.push([col, val]);
				return chain;
			},
			in: () => chain,
			not: (col: string, op: string, val: unknown) => {
				calls.not.push([col, op, val]);
				return chain;
			},
			order: () => chain,
			range: (from: number, to: number) => {
				calls.ranges.push([from, to]);
				return Promise.resolve(
					result.data === null ? result : { ...result, data: result.data.slice(from, to + 1) }
				);
			}
		};
		return {
			calls,
			supabase: {
				from: (table: string) => {
					calls.table = table;
					return chain;
				}
			}
		};
	}

	it("lit les traces de l'élève et rend la maîtrise", async () => {
		const { supabase, calls } = client({
			data: [
				{ template_id: T1, created_at: '2026-11-29T09:00:00Z', success: true },
				{ template_id: T1, created_at: '2026-11-30T09:00:00Z', success: true }
			],
			error: null
		});
		// @ts-expect-error -- client réduit aux appels utilisés
		const m = await readStudentMastery(supabase, 'eleve-1', [T1, T2]);
		expect(calls.table).toBe('skill_attempts');
		expect(calls.eq).toContainEqual(['student_id', 'eleve-1']);
		expect(calls.not).toContainEqual(['success', 'is', null]);
		expect(m && [...m.mastered]).toEqual([T1]);
	});

	it('plus de 1000 réponses → lit toutes les pages', async () => {
		// 1000 réponses fausses anciennes, puis deux jours justes en page 2
		const data = [
			...Array.from({ length: 1000 }, () => ({
				template_id: T1,
				created_at: '2026-11-01T09:00:00Z',
				success: false
			})),
			{ template_id: T1, created_at: '2026-11-29T09:00:00Z', success: true },
			{ template_id: T1, created_at: '2026-11-30T09:00:00Z', success: true }
		];
		const { supabase, calls } = client({ data, error: null });
		// @ts-expect-error -- client réduit aux appels utilisés
		const m = await readStudentMastery(supabase, 'eleve-1', [T1]);
		expect(calls.ranges).toEqual([
			[0, 999],
			[1000, 1999]
		]);
		expect(m && [...m.mastered]).toEqual([T1]);
	});

	it('lecture en échec → null (« Progression indisponible », M5)', async () => {
		const { supabase } = client({ data: null, error: { message: 'boom' } });
		// @ts-expect-error -- client réduit aux appels utilisés
		expect(await readStudentMastery(supabase, 'eleve-1', [T1])).toBeNull();
	});

	it('aucun modèle → rien à lire', async () => {
		const { supabase, calls } = client({ data: [], error: null });
		// @ts-expect-error -- client réduit aux appels utilisés
		const m = await readStudentMastery(supabase, 'eleve-1', []);
		expect(calls.table).toBe('');
		expect(m?.answered.size).toBe(0);
	});
});

describe('readClassMastery — toute la classe en une lecture (PR 4)', () => {
	/** Client minimal, paginé comme PostgREST ; garde les filtres `in`. */
	function client(result: { data: unknown[] | null; error: unknown }) {
		const calls: { tables: string[]; inCols: string[]; eq: string[] } = {
			tables: [],
			inCols: [],
			eq: []
		};
		const chain = {
			select: () => chain,
			eq: (col: string) => {
				calls.eq.push(col);
				return chain;
			},
			in: (col: string) => {
				calls.inCols.push(col);
				return chain;
			},
			not: () => chain,
			order: () => chain,
			range: (from: number, to: number) =>
				Promise.resolve(
					result.data === null ? result : { ...result, data: result.data.slice(from, to + 1) }
				)
		};
		return {
			calls,
			supabase: {
				from: (table: string) => {
					calls.tables.push(table);
					return chain;
				}
			}
		};
	}

	it('range les réponses par élève ; un élève sans réponse a une entrée vide', async () => {
		const { supabase, calls } = client({
			data: [
				{ student_id: 'e-1', template_id: T1, created_at: '2026-11-29T09:00:00Z', success: true },
				{ student_id: 'e-1', template_id: T1, created_at: '2026-11-30T09:00:00Z', success: true },
				{ student_id: 'e-2', template_id: T1, created_at: '2026-11-30T09:00:00Z', success: false }
			],
			error: null
		});
		// @ts-expect-error -- client réduit aux appels utilisés
		const m = await readClassMastery(supabase, ['e-1', 'e-2', 'e-3'], [T1, T2]);
		expect(calls.tables).toEqual(['skill_attempts']);
		expect(calls.inCols).toContain('student_id');
		expect(calls.eq).toEqual([]);
		expect(m && [...m.get('e-1')!.mastered]).toEqual([T1]);
		expect(m && [...m.get('e-2')!.answered]).toEqual([T1]);
		expect(m && m.get('e-2')!.mastered.size).toBe(0);
		expect(m && m.get('e-3')!.answered.size).toBe(0);
	});

	it('lecture en échec → null (X1)', async () => {
		const { supabase } = client({ data: null, error: { message: 'boom' } });
		// @ts-expect-error -- client réduit aux appels utilisés
		expect(await readClassMastery(supabase, ['e-1'], [T1])).toBeNull();
	});

	it('aucun élève ou aucun modèle → rien à lire', async () => {
		const { supabase, calls } = client({ data: [], error: null });
		// @ts-expect-error -- client réduit aux appels utilisés
		const m = await readClassMastery(supabase, ['e-1'], []);
		expect(calls.tables).toEqual([]);
		expect(m?.get('e-1')?.answered.size).toBe(0);
	});
});
