/**
 * getProgrammeTree — ce que la lecture interroge.
 *
 * Comportement 6 validé par David (C5, étape 3) : un programme sans aucun tag
 * s'affiche normalement. L'arbre ne se lit que dans `curriculum_points` et
 * `classification_nodes` : aucune table de tags n'est consultée, donc leur
 * absence ne peut rien masquer.
 */

import { describe, it, expect } from 'vitest';
import { getAutomatismesTreeKeeping, getProgrammeTree } from '../programme-tree';
import { createFakeSupabase } from './helpers/fake-supabase';

type Row = Record<string, unknown>;

const NODES: Row[] = [
	{ id: 'b', kind: 'branch', name: 'Branche', parent_id: null, position: 0, archived_at: null },
	{ id: 'n', kind: 'notion', name: 'Notion', parent_id: 'b', position: 0, archived_at: null },
	{ id: 's', kind: 'subnotion', name: 'sous', parent_id: 'n', position: 0, archived_at: null }
];

const POINTS: Row[] = [
	{
		id: 'p1',
		code: '5-001',
		name: 'Point',
		display_order: 1,
		rubrique: null,
		archived_at: null,
		node_id: 's',
		grade: '5'
	}
];

type Result = { data: Row[]; error: null };
/** Une vraie promesse qui accepte encore des `.order()` enchaînés. */
type Ordered = Promise<Result> & { order: () => Ordered };

function ordered(result: Result): Ordered {
	const promise = Promise.resolve(result) as Ordered;
	promise.order = () => promise;
	return promise;
}

/**
 * Fausse base : rend les lignes de la table demandée et note les tables lues.
 * Points : `select → eq → not → is? → order → order` ; nœuds : `select → in`.
 */
function fakeSupabase(tablesRead: string[], points: Row[] = POINTS) {
	return {
		from(table: string) {
			tablesRead.push(table);
			const rows: Row[] = table === 'curriculum_points' ? points : NODES;
			const builder = {
				select: () => builder,
				eq: () => builder,
				not: () => builder,
				is: () => builder,
				order: () => ordered({ data: rows, error: null }),
				in: async (col: string, values: string[]): Promise<Result> => ({
					data: rows.filter((r) => values.includes(String(r[col]))),
					error: null
				})
			};
			return builder;
		}
	};
}

describe('getProgrammeTree', () => {
	it('se construit sans aucun tag : seuls les points et les nœuds sont lus', async () => {
		const tablesRead: string[] = [];
		const tree = await getProgrammeTree(fakeSupabase(tablesRead) as never, '5');

		expect(tree).toHaveLength(1);
		expect(tree[0].notions[0].points.map((p) => p.id)).toEqual(['p1']);
		expect(new Set(tablesRead)).toEqual(new Set(['curriculum_points', 'classification_nodes']));
	});

	it('niveau sans point : arbre vide, l’arbre des notions n’est pas lu', async () => {
		const tablesRead: string[] = [];
		expect(await getProgrammeTree(fakeSupabase(tablesRead, []) as never, '5')).toEqual([]);
		expect(tablesRead).toEqual(['curriculum_points']);
	});
});

describe('getAutomatismesTreeKeeping (outil 108)', () => {
	/** 250 points listés pour la 1re spé, tous posés sur la sous-notion `s`. */
	const LISTED = Array.from({ length: 250 }, (_, i) => ({
		id: `a${i}`,
		code: `2-${String(i).padStart(3, '0')}`,
		name: `Automatisme ${i}`,
		display_order: i,
		rubrique: null,
		archived_at: null,
		node_id: 's',
		grade: '2'
	}));

	function fake(listed: Row[] = LISTED) {
		return createFakeSupabase((table, calls) => {
			const ids = calls.find((c) => c.method === 'in')?.args[1] as string[] | undefined;
			if (table === 'curriculum_point_automatismes') {
				return { data: listed.map((p) => ({ point_id: p.id })) };
			}
			if (table === 'curriculum_points')
				return { data: listed.filter((p) => ids?.includes(String(p.id))) };
			return { data: NODES.filter((n) => ids?.includes(String(n.id))) };
		});
	}

	it('lit les points par lots de 200 identifiants et les range tous', async () => {
		const f = fake();
		const tree = await getAutomatismesTreeKeeping(f.client as never, '1_SPE', []);
		const sizes = f
			.on('curriculum_points')
			.map((q) => (q.calls.find((c) => c.method === 'in')?.args[1] as string[]).length);
		expect(sizes).toEqual([200, 50]);
		expect(tree[0].notions[0].points).toHaveLength(250);
	});

	it('liste vide : arbre vide, aucun point lu', async () => {
		const f = fake([]);
		expect(await getAutomatismesTreeKeeping(f.client as never, '1_SPE', [])).toEqual([]);
		expect(f.on('curriculum_points')).toHaveLength(0);
	});

	it('liste pleine (plafond de PostgREST atteint) : refus plutôt qu’une liste amputée', async () => {
		const many = Array.from({ length: 1000 }, (_, i) => ({ ...LISTED[0], id: `m${i}` }));
		await expect(
			getAutomatismesTreeKeeping(fake(many).client as never, '1_SPE', [])
		).rejects.toThrow(/plafond/);
	});
});
