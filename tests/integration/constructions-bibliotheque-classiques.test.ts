/**
 * Constructions classiques de la bibliothèque : arrivée en brouillon
 * ==================================================================
 *
 * Décision de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md § 6) :
 * les constructions de `src/lib/constructions-library/classiques.ts` arrivent par une
 * migration, EN BROUILLON ; David les publie une par une. Donc :
 * - après les migrations, chacune est en base, non publiée, rangée (niveau, groupe, rang) ;
 * - un anon n'en voit aucune ;
 * - rejouer la migration n'ajoute rien et n'écrase pas une construction retouchée.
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

function migrationSql(): string {
	const [file] = readdirSync(MIGRATIONS).filter((f) =>
		f.endsWith('_constructions_bibliotheque_classiques.sql')
	);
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

describe('constructions classiques : arrivée en brouillon', () => {
	it('chacune est en base, non publiée, rangée comme dans la source', async () => {
		const rows = await fetchRows();
		expect(rows).toHaveLength(CLASSIC_CONSTRUCTIONS.length);
		for (const c of CLASSIC_CONSTRUCTIONS) {
			const row = rows.find((x) => x.id === c.id);
			expect(row, c.title).toMatchObject({
				title: c.title,
				is_public: false,
				format: 'dsl',
				grade: c.grade,
				group_label: c.group,
				rank: c.rank,
				dsl_script: c.dsl,
				description: c.description
			});
		}
	});

	it('un anon n’en voit aucune', async () => {
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data, error } = await anon.rpc('get_public_constructions');
		expect(error).toBeNull();
		const visibleIds = (data ?? []).map((c) => c.id);
		expect(visibleIds.filter((id) => IDS.includes(id))).toEqual([]);
	});

	it('rejouée, elle n’ajoute rien et n’écrase pas une construction retouchée', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('update constructions set title = $2, is_public = true where id = $1', [
				IDS[0],
				'zz-retouchée par le prof'
			]);
			await pg.query(migrationSql());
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
});
