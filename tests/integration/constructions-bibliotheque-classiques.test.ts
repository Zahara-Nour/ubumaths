/**
 * Constructions classiques de la bibliothèque : arrivée puis publication
 * =======================================================================
 *
 * Décisions de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md) :
 * les constructions de `src/lib/constructions-library/classiques*.ts` arrivent par une
 * migration en brouillon (§ 6), puis une seconde migration les publie d'un coup et dépublie
 * deux anciennes constructions converties (§ 2). Lot 2 (§ 8, § 11) : même arrivée et même
 * publication, plus une retouche des scripts de 5 constructions du lot 1. Donc :
 * - après les migrations, chacune est en base, publiée, rangée (niveau, groupe, rang) ;
 * - un anon les voit toutes ;
 * - rejouer la migration d'arrivée n'ajoute rien et n'écrase pas une construction retouchée ;
 * - la retouche ne change pas un script que le prof a modifié, et rejouée ne fait rien ;
 * - la publication du lot 2 publie ses 13 brouillons ;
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
import { LOT_2_CONSTRUCTIONS } from '#lib/constructions-library/classiques-lot2.ts';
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
const ARRIVAL_LOT_2 = '_constructions_bibliotheque_lot2.sql';
const RETOUCHES = '_constructions_bibliotheque_retouches.sql';
const PUBLICATION_LOT_2 = '_constructions_bibliotheque_publication_lot2.sql';
// Milieu à la règle graduée : une construction du lot 1 (arrivée et publication du lot 1).
const MIDPOINT_ID = '4bba7f7d-4686-4621-b46c-3564a6c5b531';
const LOT_2_IDS = LOT_2_CONSTRUCTIONS.map((c) => c.id);
// Carré de côté donné : une des 5 constructions du lot 1 dont la retouche change le script.
const SQUARE_ID = '6d07626f-67fa-4618-b8a2-f589a2084efd';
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
	const files = readdirSync(MIGRATIONS).filter((f) => f.endsWith(suffix));
	expect(files, suffix).toHaveLength(1);
	const [file] = files;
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
				MIDPOINT_ID,
				'zz-retouchée par le prof'
			]);
			await pg.query(migrationSql(ARRIVAL));
			const { rows } = await pg.query<{ n: number; titre: string; publiee: boolean }>(
				`select (select count(*)::int from constructions where id = any($1::uuid[])) as n,
				        title as titre, is_public as publiee
				 from constructions where id = $2`,
				[IDS, MIDPOINT_ID]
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
			await pg.query('update constructions set is_public = false where id = $1', [MIDPOINT_ID]);
			await pg.query(migrationSql(PUBLICATION));
			const { rows } = await pg.query<{ id: string; is_public: boolean }>(
				'select id, is_public from constructions where id = any($1::uuid[]) order by id',
				[[...RETIRED_IDS, MIDPOINT_ID]]
			);
			expect(rows).toEqual(
				[
					{ id: MIDPOINT_ID, is_public: true },
					...RETIRED_IDS.map((id) => ({ id, is_public: false }))
				].sort((a, b) => a.id.localeCompare(b.id))
			);
		} finally {
			await pg.query('rollback');
		}
	});
	it('les arrivées des lots 1 et 2, rejouées, n’ajoutent rien', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query(migrationSql(ARRIVAL));
			await pg.query(migrationSql(ARRIVAL_LOT_2));
			const { rows } = await pg.query<{ n: number }>(
				'select count(*)::int as n from constructions where id = any($1::uuid[])',
				[IDS]
			);
			expect(rows[0].n).toBe(CLASSIC_CONSTRUCTIONS.length);
		} finally {
			await pg.query('rollback');
		}
	});

	it('la retouche n’écrase pas un script modifié par le prof, et rejouée ne fait rien', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('update constructions set dsl_script = $2 where id = $1', [
				SQUARE_ID,
				'# zz-script du prof'
			]);
			await pg.query(migrationSql(RETOUCHES));
			await pg.query(migrationSql(RETOUCHES));
			const rows = await fetchRows();
			for (const c of CLASSIC_CONSTRUCTIONS) {
				const row = rows.find((x) => x.id === c.id);
				expect(row?.dsl_script, c.title).toBe(c.id === SQUARE_ID ? '# zz-script du prof' : c.dsl);
			}
		} finally {
			await pg.query('rollback');
		}
	});

	it('la publication du lot 2 publie ses 13 brouillons, et eux seuls', async () => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('update constructions set is_public = false where id = any($1::uuid[])', [
				IDS
			]);
			await pg.query(migrationSql(PUBLICATION_LOT_2));
			const { rows } = await pg.query<{ id: string }>(
				'select id from constructions where id = any($1::uuid[]) and is_public',
				[IDS]
			);
			expect(rows.map((r) => r.id).sort()).toEqual([...LOT_2_IDS].sort());
		} finally {
			await pg.query('rollback');
		}
	});
});
