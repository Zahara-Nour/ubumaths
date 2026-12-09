/**
 * Constructions classiques de la bibliothèque : arrivée puis publication
 * =======================================================================
 *
 * Décisions de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md) :
 * les constructions de `src/lib/constructions-library/classiques.ts` arrivent par une
 * migration en brouillon (§ 6), puis une seconde migration les publie d'un coup et dépublie
 * deux anciennes constructions converties (§ 2). Donc :
 * - après les migrations, chacune est en base, publiée, rangée (niveau, groupe, rang) ;
 * - un anon les voit toutes ;
 * - rejouer la migration d'arrivée n'ajoute rien et n'écrase pas une construction retouchée ;
 * - la migration de publication dépublie « Symétrie axiale au compas » et « Segment avec
 *   marque » (lignes de la prod, absentes de la pile de test : insérées le temps du test).
 *
 * @vitest-environment node
 */
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, it, expect } from 'vitest';
import { createClient } from '@supabase/supabase-js';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { CLASSIC_CONSTRUCTIONS } from '#lib/constructions-library/classiques.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const MIGRATIONS = join(process.cwd(), 'supabase/migrations');
const IDS = CLASSIC_CONSTRUCTIONS.map((c) => c.id);
const ARRIVAL = '_constructions_bibliotheque_classiques.sql';
const PUBLICATION = '_constructions_bibliotheque_publication.sql';
// Anciennes constructions converties de la prod, dépubliées par la migration de publication.
const RETIRED_IDS = [
	'89b21e2c-ed1b-4196-a0be-0ad35f84abf6',
	'b050247a-9257-4852-8fd8-b51a6c2a22f8'
];

interface Row {
	id: string;
	title: string;
	description: string | null;
	is_public: boolean | null;
	format: string;
	grade: string | null;
	group_label: string | null;
	rank: number | null;
	dsl_script: string | null;
}

// ============================================================================
// HELPERS
// ============================================================================

function migrationSql(suffix: string): string {
	const [file] = readdirSync(MIGRATIONS).filter((f) => f.endsWith(suffix));
	return readFileSync(join(MIGRATIONS, file), 'utf-8');
}

async function fetchRows(): Promise<Row[]> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<Row>(
		`select id, title, description, is_public, format, grade, group_label, rank, dsl_script
		 from constructions where id = any($1::uuid[]) order by rank`,
		[IDS]
	);
	return rows;
}

// ============================================================================
// TESTS
// ============================================================================

describe('constructions classiques : arrivée puis publication', () => {
	it('chacune est en base, publiée, rangée comme dans la source', async () => {
		const rows = await fetchRows();
		expect(rows).toHaveLength(CLASSIC_CONSTRUCTIONS.length);
		for (const c of CLASSIC_CONSTRUCTIONS) {
			const row = rows.find((x) => x.id === c.id);
			expect(row, c.title).toMatchObject({
				title: c.title,
				is_public: true,
				format: 'dsl',
				grade: c.grade,
				group_label: c.group,
				rank: c.rank,
				dsl_script: c.dsl,
				description: c.description
			});
		}
	});

	it('un anon les voit toutes', async () => {
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data, error } = await anon.rpc('get_public_constructions');
		expect(error).toBeNull();
		const visibleIds = (data ?? []).map((c) => c.id);
		expect(visibleIds.filter((id) => IDS.includes(id)).sort()).toEqual([...IDS].sort());
	});

	it('la migration d’arrivée, rejouée, n’ajoute rien et n’écrase pas une construction retouchée', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('update constructions set title = $2, is_public = true where id = $1', [
				IDS[0],
				'zz-retouchée par le prof'
			]);
			await pg.query(migrationSql(ARRIVAL));
			const { rows } = await pg.query<{ n: number; titre: string; publiee: boolean }>(
				`select (select count(*)::int from constructions where id = any($1::uuid[])) as n,
				        title as titre, is_public as publiee
				 from constructions where id = $2`,
				[IDS, IDS[0]]
			);
			expect(rows[0]).toEqual({
				n: CLASSIC_CONSTRUCTIONS.length,
				titre: 'zz-retouchée par le prof',
				publiee: true
			});
		} finally {
			await pg.query('rollback');
		}
	});

	it('la migration de publication dépublie les deux anciennes et publie les brouillons', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query(
				`insert into constructions (id, title, script, is_public)
				 select unnest($1::uuid[]), 'zz-ancienne', '{}'::jsonb, true`,
				[RETIRED_IDS]
			);
			await pg.query('update constructions set is_public = false where id = $1', [IDS[0]]);
			await pg.query(migrationSql(PUBLICATION));
			const { rows } = await pg.query<{ id: string; is_public: boolean }>(
				'select id, is_public from constructions where id = any($1::uuid[]) order by id',
				[[...RETIRED_IDS, IDS[0]]]
			);
			expect(rows).toEqual(
				[
					{ id: IDS[0], is_public: true },
					...RETIRED_IDS.map((id) => ({ id, is_public: false }))
				].sort((a, b) => a.id.localeCompare(b.id))
			);
		} finally {
			await pg.query('rollback');
		}
	});
});
