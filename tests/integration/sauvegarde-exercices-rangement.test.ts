/**
 * Sauvegarde des exercices : le rangement (écart L244) — base locale requise
 * ============================================================================
 *
 * Notions, thèmes, points du programme, sujet d'examen et type de source partent dans le fichier
 * (JSON et SQL) et reviennent. Décidé par David le 2026-12-23 : « remplacer » remet le rangement
 * exactement comme dans le fichier, ce qui a été ajouté depuis est retiré.
 *
 * Client service, comme la route (accès : `sauvegarde-exercices-admin.test.ts`).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterAll, afterEach } from 'vitest';

import {
	exportBackupJSON,
	exportBackupSQL,
	restoreFromBackup
} from '#lib/server/admin/exercise-backup.ts';
import type { ExerciseBackup } from '#lib/server/validation/backup.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// TYPES
// ============================================================================

type BackupRecord = ExerciseBackup['data']['exercises'][number];

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();
const ADMIN_EMAIL = 'admin-sauvegarde@example.test';
const UNKNOWN_ID = '00000000-0000-4000-8000-00000000dead';

/** Lu en base par `placementOf` et par la relecture SQL, dans la même forme */
const PLACEMENT_SQL = `
	select e.exam_paper_id, e.exam_exercise_number, e.source_type_id,
		(select json_agg(json_build_object('node_id', c.node_id, 'position', c.position) order by c.position)
			from public.exercise_classifications c where c.exercise_id = e.id) as notions,
		(select json_agg(t.theme_id order by t.theme_id)
			from public.exercise_theme_links t where t.exercise_id = e.id) as themes,
		(select json_agg(p.point_id order by p.point_id)
			from public.exercise_curriculum_points p where p.exercise_id = e.id) as points
	from public.exercises e where e.id = $1`;

// ============================================================================
// VARIABLES
// ============================================================================

let teacherId: string;
let exerciseId: string;
let otherId: string;
let paperId: string;
let sourceTypeId: string;
let archivedThemeId: string;
/** Trois notions, chacune avec un point posé sur elle */
let spots: { node: string; point: string }[];
let themes: string[];
let branchId: string;
/** Notion du test, sans enfant ni point : la seule que l'on archive */
let archivableNode: string;
let backup: ExerciseBackup;

// ============================================================================
// FONCTIONS
// ============================================================================

async function must<T>(
	query: PromiseLike<{ data: T; error: { message: string } | null }>
): Promise<NonNullable<T>> {
	const { data, error } = await query;
	if (error) throw new Error(error.message);
	return data as NonNullable<T>;
}

async function placementOf(id: string) {
	const pg = await getPostgresClient();
	const { rows } = await pg.query(PLACEMENT_SQL, [id]);
	return rows[0];
}

/** Le rangement du décor, tel que `placementOf` le rend */
function initialPlacement() {
	return {
		exam_paper_id: paperId,
		exam_exercise_number: 2,
		source_type_id: sourceTypeId,
		notions: [
			{ node_id: spots[0].node, position: 0 },
			{ node_id: spots[1].node, position: 1 }
		],
		themes: themes.slice(0, 2).sort(),
		points: [spots[0].point, spots[1].point].sort()
	};
}

function recordOf(id: string): BackupRecord {
	const record = backup.data.exercises.find((e) => e.id === id);
	if (!record) throw new Error(`exercice ${id} absent de la sauvegarde`);
	return record;
}

function restore(record: BackupRecord, conflict_strategy: 'skip' | 'replace') {
	const only: ExerciseBackup = {
		...backup,
		data: {
			exercises: [record],
			exercise_templates: [],
			exercise_favorites: [],
			exercise_share_tokens: []
		}
	};
	return restoreFromBackup(service, only, { conflict_strategy });
}

/** L'exercice rangé autrement depuis la sauvegarde : la 2e notion remplacée par la 3e, un thème de plus */
async function rearrange() {
	await must(
		service
			.from('exercise_curriculum_points')
			.delete()
			.eq('exercise_id', exerciseId)
			.eq('point_id', spots[1].point)
	);
	await must(
		service
			.from('exercise_classifications')
			.delete()
			.eq('exercise_id', exerciseId)
			.eq('node_id', spots[1].node)
	);
	await must(
		service
			.from('exercise_classifications')
			.insert({ exercise_id: exerciseId, node_id: spots[2].node, position: 5 })
	);
	await must(
		service
			.from('exercise_curriculum_points')
			.insert({ exercise_id: exerciseId, point_id: spots[2].point })
	);
	await must(
		service.from('exercise_theme_links').insert({ exercise_id: exerciseId, theme_id: themes[2] })
	);
	await must(
		service
			.from('exercises')
			.update({ exam_paper_id: null, exam_exercise_number: null, source_type_id: null })
			.eq('id', exerciseId)
	);
}

/** Remet le décor : l'exercice rangé, l'autre sans sujet */
async function resetPlacement() {
	await must(service.from('exercises').delete().eq('created_by', teacherId));
	const row = { created_by: teacherId, category: 'application', title: 'Rangé' };
	await must(
		service.from('exercises').insert([
			{
				...row,
				id: exerciseId,
				exam_paper_id: paperId,
				exam_exercise_number: 2,
				source_type_id: sourceTypeId
			},
			{ ...row, id: otherId, title: 'Autre', exam_paper_id: null }
		])
	);
	await must(
		service.from('exercise_classifications').insert([
			{ exercise_id: exerciseId, node_id: spots[0].node, position: 0 },
			{ exercise_id: exerciseId, node_id: spots[1].node, position: 1 }
		])
	);
	await must(
		service
			.from('exercise_theme_links')
			.insert(themes.slice(0, 2).map((theme_id) => ({ exercise_id: exerciseId, theme_id })))
	);
	await must(
		service
			.from('exercise_curriculum_points')
			.insert(spots.slice(0, 2).map(({ point }) => ({ exercise_id: exerciseId, point_id: point })))
	);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	teacherId = (await TestData.profile().withRole('teacher').create()).id;
	exerciseId = crypto.randomUUID();
	otherId = crypto.randomUUID();

	const pg = await getPostgresClient();
	const { rows } = await pg.query(
		`select distinct on (n.id) n.id as node, p.id as point
		   from public.classification_nodes n join public.curriculum_points p on p.node_id = n.id
		  where n.kind = 'notion' and n.archived_at is null order by n.id, p.id limit 3`
	);
	spots = rows;
	const nodes = await must(
		service.from('classification_nodes').select('id').eq('kind', 'branch').limit(1)
	);
	branchId = nodes[0].id;
	archivableNode = (
		await must(
			service
				.from('classification_nodes')
				.insert({ kind: 'notion', parent_id: branchId, name: `Notion ${crypto.randomUUID()}` })
				.select('id')
				.single()
		)
	).id;
	const activeThemes = await must(
		service.from('exercise_themes').select('id, group_id').is('archived_at', null).limit(3)
	);
	themes = activeThemes.map((t) => t.id);
	archivedThemeId = (
		await must(
			service
				.from('exercise_themes')
				.insert({
					key: `archive-${crypto.randomUUID()}`,
					name: `Thème retiré ${crypto.randomUUID()}`,
					group_id: activeThemes[0].group_id,
					position: 999,
					archived_at: new Date().toISOString()
				})
				.select('id')
				.single()
		)
	).id;
	sourceTypeId = (await must(service.from('source_types').select('id').limit(1)))[0].id;
	paperId = (
		await must(
			service
				.from('exam_papers')
				.insert({
					source_type_id: sourceTypeId,
					year: 2098,
					month: 6,
					centre: `Centre ${crypto.randomUUID().slice(0, 8)}`
				})
				.select('id')
				.single()
		)
	).id;
	expect(spots).toHaveLength(3);
	expect(themes).toHaveLength(3);
	await resetPlacement();
	backup = await exportBackupJSON(service, ADMIN_EMAIL);
});

beforeEach(resetPlacement);

afterAll(async () => {
	await must(service.from('exercises').delete().eq('created_by', teacherId));
	await must(service.from('exam_papers').delete().eq('id', paperId));
	await must(service.from('classification_nodes').delete().eq('id', archivableNode));
	await must(service.from('exercise_themes').delete().eq('id', archivedThemeId));
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('exercice supprimé puis restauré', () => {
	it('retrouve notions, thèmes, points, sujet d’examen et type de source', async () => {
		expect(await placementOf(exerciseId)).toEqual(initialPlacement());
		await must(service.from('exercises').delete().eq('id', exerciseId));

		const result = await restore(recordOf(exerciseId), 'skip');
		expect(result.errors).toEqual([]);
		expect(await placementOf(exerciseId)).toEqual(initialPlacement());
	});
});

describe('exercice encore en base', () => {
	it('« remplacer » : le rangement redevient celui du fichier, les ajouts sont retirés', async () => {
		await rearrange();
		const result = await restore(recordOf(exerciseId), 'replace');
		expect(result.errors).toEqual([]);
		expect(await placementOf(exerciseId)).toEqual(initialPlacement());
	});

	it('« remplacer » : un exercice sans rangement dans le fichier perd celui ajouté depuis', async () => {
		await must(
			service
				.from('exercise_classifications')
				.insert({ exercise_id: otherId, node_id: spots[2].node, position: 0 })
		);
		await must(
			service
				.from('exercise_curriculum_points')
				.insert({ exercise_id: otherId, point_id: spots[2].point })
		);
		expect((await restore(recordOf(otherId), 'replace')).errors).toEqual([]);
		expect(await placementOf(otherId)).toMatchObject({ notions: null, points: null });
	});

	it('« ignorer » : rien ne bouge', async () => {
		await rearrange();
		const before = await placementOf(exerciseId);
		expect((await restore(recordOf(exerciseId), 'skip')).errors).toEqual([]);
		expect(await placementOf(exerciseId)).toEqual(before);
	});

	it('fichier antérieur à L244, « remplacer » : le rangement en place reste', async () => {
		const {
			classifications: _c,
			theme_ids: _t,
			point_ids: _p,
			exam_paper_id: _e,
			exam_exercise_number: _n,
			source_type_id: _s,
			...legacy
		} = recordOf(exerciseId);
		expect((await restore(legacy, 'replace')).errors).toEqual([]);
		expect(await placementOf(exerciseId)).toEqual(initialPlacement());
	});
});

describe('élément qui ne peut pas revenir : signalé, le reste revient', () => {
	it('notion, thème, point, sujet et type de source disparus', async () => {
		const record = recordOf(exerciseId);
		await must(service.from('exercises').delete().eq('id', exerciseId));
		const result = await restore(
			{
				...record,
				exam_paper_id: UNKNOWN_ID,
				source_type_id: UNKNOWN_ID,
				classifications: [
					{ node_id: spots[0].node, position: 0 },
					{ node_id: UNKNOWN_ID, position: 1 },
					{ node_id: branchId, position: 2 }
				],
				theme_ids: [themes[0], UNKNOWN_ID, archivedThemeId],
				// Le 2e point n'est plus sur une notion de l'exercice : refusé par la base
				point_ids: [spots[0].point, spots[1].point, UNKNOWN_ID]
			},
			'skip'
		);
		expect(result.success).toBe(false);
		expect(result.stats.exercises.imported).toBe(1);
		expect(result.errors.map((e) => e.table).sort()).toEqual([
			'exam_papers',
			'exercise_classifications',
			'exercise_classifications',
			'exercise_curriculum_points',
			'exercise_curriculum_points',
			'exercise_theme_links',
			'exercise_theme_links',
			'source_types'
		]);
		expect(await placementOf(exerciseId)).toEqual({
			exam_paper_id: null,
			exam_exercise_number: null,
			source_type_id: null,
			notions: [{ node_id: spots[0].node, position: 0 }],
			themes: [themes[0]],
			points: [spots[0].point]
		});
	});

	describe('notion archivée depuis', () => {
		const archive = (archived_at: string | null) =>
			must(service.from('classification_nodes').update({ archived_at }).eq('id', archivableNode));
		/** L'exercice, sauvegardé avec la notion du décor propre à ce cas */
		const record = (): BackupRecord => ({
			...recordOf(exerciseId),
			classifications: [
				{ node_id: spots[0].node, position: 0 },
				{ node_id: archivableNode, position: 1 }
			],
			point_ids: [spots[0].point]
		});
		afterEach(() => archive(null));

		it('exercice supprimé : elle est signalée, l’autre notion et son point reviennent', async () => {
			await archive(new Date().toISOString());
			await must(service.from('exercises').delete().eq('id', exerciseId));
			const result = await restore(record(), 'skip');
			expect(result.errors.map((e) => e.table)).toEqual(['exercise_classifications']);
			expect(result.errors[0].error).toContain('archivée');
			expect(await placementOf(exerciseId)).toMatchObject({
				notions: [{ node_id: spots[0].node, position: 0 }],
				points: [spots[0].point]
			});
		});

		it('« remplacer » : déjà posée, elle reste et reprend sa place', async () => {
			expect((await restore(record(), 'replace')).errors).toEqual([]);
			await must(
				service
					.from('exercise_classifications')
					.update({ position: 9 })
					.eq('exercise_id', exerciseId)
					.eq('node_id', archivableNode)
			);
			await archive(new Date().toISOString());
			expect((await restore(record(), 'replace')).errors).toEqual([]);
			expect(await placementOf(exerciseId)).toMatchObject({ notions: record().classifications });
		});
	});

	it('numéro du sujet pris par un autre exercice', async () => {
		await must(service.from('exercises').delete().eq('id', exerciseId));
		await must(
			service
				.from('exercises')
				.update({ exam_paper_id: paperId, exam_exercise_number: 2 })
				.eq('id', otherId)
		);
		const result = await restore(recordOf(exerciseId), 'skip');
		expect(result.errors.map((e) => e.table)).toEqual(['exam_papers']);
		expect(await placementOf(exerciseId)).toEqual({
			...initialPlacement(),
			exam_paper_id: null,
			exam_exercise_number: null
		});
	});
});

describe('lecture du fichier', () => {
	it('ancien fichier (thème libre, niveaux cochés, notion principale) : accepté, champs ignorés', async () => {
		const record = recordOf(exerciseId);
		const former = {
			...record,
			topic: 'Algèbre',
			grades: ['2'],
			classifications: record.classifications?.map((c, i) => ({ ...c, is_primary: i === 1 }))
		};
		expect((await restore(former, 'replace')).errors).toEqual([]);
		expect(await placementOf(exerciseId)).toEqual(initialPlacement());
		const row = await must(
			service.from('exercises').select('topic, grades').eq('id', exerciseId).single()
		);
		expect(row).toEqual({ topic: null, grades: null });
	});

	it('même notion deux fois : fichier refusé, rien n’est écrit', async () => {
		const record = recordOf(exerciseId);
		const [first] = record.classifications ?? [];
		const result = await restore(
			{ ...record, title: 'Jamais écrit', classifications: [first, { ...first, position: 9 }] },
			'replace'
		);
		expect(result.success).toBe(false);
		const row = await must(service.from('exercises').select('title').eq('id', exerciseId).single());
		expect(row.title).toBe('Rangé');
	});
});

describe('fichier SQL', () => {
	/** Rejoue les instructions de l'exercice après `before`, dans une transaction annulée */
	async function replay(before: string[]) {
		const statements = (await exportBackupSQL(service, ADMIN_EMAIL))
			.split('\n\n')
			.filter((block) => block.includes(`'${exerciseId}'`));
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			for (const sql of [...before, ...statements]) await pg.query(sql);
			return await placementOf(exerciseId);
		} finally {
			await pg.query('rollback');
		}
	}

	it('exercice supprimé : le rangement revient', async () => {
		expect(await replay([`delete from public.exercises where id = '${exerciseId}'`])).toEqual(
			initialPlacement()
		);
	});

	it('exercice rangé autrement depuis : il redevient celui du fichier', async () => {
		expect(
			await replay([
				`delete from public.exercise_curriculum_points where exercise_id = '${exerciseId}'`,
				`delete from public.exercise_classifications where exercise_id = '${exerciseId}'`,
				`insert into public.exercise_classifications (exercise_id, node_id) values ('${exerciseId}', '${spots[2].node}')`,
				`insert into public.exercise_curriculum_points (exercise_id, point_id) values ('${exerciseId}', '${spots[2].point}')`,
				`insert into public.exercise_theme_links (exercise_id, theme_id) values ('${exerciseId}', '${themes[2]}')`
			])
		).toEqual(initialPlacement());
	});

	it('notion archivée : écartée d’un exercice supprimé, gardée sur un exercice en place', async () => {
		// Une notion sans enfant (une notion qui a un enfant actif ne s'archive pas)
		await must(
			service.from('exercise_classifications').insert({
				exercise_id: exerciseId,
				node_id: archivableNode,
				position: 2
			})
		);
		const saved = await placementOf(exerciseId);
		const archiveIt = `update public.classification_nodes set archived_at = now() where id = '${archivableNode}'`;
		expect(await replay([archiveIt])).toEqual(saved);
		expect(
			await replay([`delete from public.exercises where id = '${exerciseId}'`, archiveIt])
		).toEqual({
			...saved,
			notions: [
				{ node_id: spots[0].node, position: 0 },
				{ node_id: spots[1].node, position: 1 }
			]
		});
	});

	it('thème archivé et sujet pris entre-temps : le reste revient, le fichier passe', async () => {
		expect(
			await replay([
				`delete from public.exercises where id = '${exerciseId}'`,
				`update public.exercise_themes set archived_at = now() where id = '${themes[0]}'`,
				`update public.exercises set exam_paper_id = '${paperId}', exam_exercise_number = 2 where id = '${otherId}'`
			])
		).toEqual({
			...initialPlacement(),
			exam_paper_id: null,
			exam_exercise_number: null,
			themes: [themes[1]]
		});
	});
});
