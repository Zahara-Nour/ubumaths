/**
 * Sauvegarde de la banque de modèles de questions — base locale requise
 * ============================================================================
 *
 * Validé par David le 2026-12-30 :
 *   - la sauvegarde emporte tous les modèles, brouillons compris, avec leur nœud de rangement et
 *     leurs points du programme ;
 *   - une restauration ne supprime jamais un modèle ; « garder » ne touche pas un modèle présent ;
 *     « remplacer » remet contenu et rangement comme dans le fichier ;
 *   - un modèle supprimé revient avec le même identifiant ;
 *   - un point ou un nœud disparu : le modèle revient sans lui, et le bilan le dit ;
 *   - relancer le même fichier ne crée aucun doublon ;
 *   - une image absente est remise, une image présente n'est pas touchée.
 *
 * Client service, comme les routes (`requireBackupAdmin`). Les règles de rangement de la base
 * (`question_template_points_check_rules`, `question_templates_guard_point_tags`) jouent pour de
 * vrai : c'est ce que ce fichier prouve.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterAll } from 'vitest';

import {
	exportQuestionPage,
	getQuestionBackupStats,
	previewQuestionRestore,
	restoreQuestionBatch
} from '#lib/server/admin/question-backup.ts';
import {
	IMAGE_BANK_BUCKETS,
	downloadBankImage,
	listBankImages,
	restoreBankImage
} from '#lib/server/admin/backup-images.ts';
import {
	QUESTION_BACKUP_FORMAT,
	QUESTION_BACKUP_VERSION,
	type QuestionTemplateBackupRecord
} from '#lib/utils/question-backup-format.ts';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();
const UNKNOWN_ID = '00000000-0000-4000-8000-00000000dead';
const TAG = `sauvegarde-modeles-${crypto.randomUUID().slice(0, 8)}`;
const IMAGE_FOLDER = `test-${TAG}`;
const PNG = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 1, 2, 3, 4]);
const OTHER_PNG = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 9, 9, 9, 9, 9]);

// ============================================================================
// VARIABLES
// ============================================================================

let teacherId: string;
let studentId: string;
/** Deux notions actives, chacune avec un point posé sur elle */
let spots: { node: string; point: string; grade: string }[];
let archivedNode: string;
let branchId: string;
let rangedId: string;
let draftId: string;
/** Les deux modèles du décor, tels que la sauvegarde les lit */
let saved: Map<string, QuestionTemplateBackupRecord>;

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

/** Le modèle tel qu'il est en base, rangement compris ; `null` s'il n'y est pas */
async function inBase(id: string) {
	const pg = await getPostgresClient();
	const { rows } = await pg.query(
		`select q.title, q.status, q.created_by, q.classification_node_id as node,
			(select coalesce(json_agg(p.point_id order by p.point_id), '[]'::json)
				from public.question_template_points p where p.template_id = q.id) as points
		   from public.question_templates q where q.id = $1`,
		[id]
	);
	return rows[0] ?? null;
}

function batchOf(...records: QuestionTemplateBackupRecord[]) {
	return {
		format: QUESTION_BACKUP_FORMAT,
		version: QUESTION_BACKUP_VERSION,
		data: { question_templates: records }
	};
}

function restore(
	records: QuestionTemplateBackupRecord[],
	conflict_strategy: 'skip' | 'replace' = 'skip'
) {
	return restoreQuestionBatch(service, batchOf(...records), { conflict_strategy });
}

function savedRecord(id: string): QuestionTemplateBackupRecord {
	const record = saved.get(id);
	if (!record) throw new Error(`modèle ${id} absent de la sauvegarde`);
	return structuredClone(record);
}

/** Toute la banque, lue par petites pages comme le fait la page admin */
async function readWholeBank(limit: number) {
	const records: QuestionTemplateBackupRecord[] = [];
	let after: string | null = null;
	for (let i = 0; i < 10_000; i++) {
		const page = await exportQuestionPage(service, after, limit);
		records.push(...page.records);
		if (page.next === null) return records;
		after = page.next;
	}
	throw new Error('lecture sans fin');
}

async function deleteTemplates() {
	const pg = await getPostgresClient();
	await pg.query('delete from public.question_templates where title like $1', [`${TAG}%`]);
}

/** Remet le décor : un modèle publié rangé avec un point, un brouillon sans rangement */
async function resetTemplates() {
	await deleteTemplates();
	const row = {
		type: 'fill_in_blanks',
		grades: [spots[0].grade],
		level: 1,
		variations: [{ statement: 'Combien font 2 + 2 ?' }],
		created_by: teacherId
	};
	await must(
		service.from('question_templates').insert([
			{
				...row,
				id: rangedId,
				title: `${TAG} rangé`,
				status: 'published',
				classification_node_id: spots[0].node,
				description: 'Décor du test'
			},
			{ ...row, id: draftId, title: `${TAG} brouillon`, status: 'draft' }
		])
	);
	await must(
		service
			.from('question_template_points')
			.insert({ template_id: rangedId, point_id: spots[0].point })
	);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	teacherId = (await TestData.profile().withRole('teacher').create()).id;
	studentId = (await TestData.profile().withRole('student').create()).id;
	rangedId = crypto.randomUUID();
	draftId = crypto.randomUUID();

	const pg = await getPostgresClient();
	// Deux notions DISTINCTES, de niveaux différents : un modèle porte au plus un point par
	// programme. Une même notion peut porter des points de deux niveaux, et les identifiants
	// changent à chaque base neuve : sans `spot.node <> f.node`, le test échouait par hasard.
	const { rows } = await pg.query(
		`with spot as (
			select n.id as node, p.id as point, p.grade
			  from public.classification_nodes n join public.curriculum_points p on p.node_id = n.id
			 where n.kind = 'notion' and n.archived_at is null
		), f as (select * from spot order by grade, node, point limit 1),
		s as (
			select spot.* from spot, f
			 where spot.node <> f.node and spot.grade <> f.grade
			 order by spot.grade, spot.node, spot.point limit 1
		)
		select * from f union all select * from s order by grade`
	);
	spots = rows;
	expect(spots, 'la base de test doit porter deux notions avec un point').toHaveLength(2);

	const branches = await must(
		service.from('classification_nodes').select('id').eq('kind', 'branch').limit(1)
	);
	branchId = branches[0].id;
	archivedNode = (
		await must(
			service
				.from('classification_nodes')
				.insert({
					kind: 'notion',
					parent_id: branchId,
					name: `${TAG} notion archivée`,
					archived_at: new Date().toISOString()
				})
				.select('id')
				.single()
		)
	).id;

	await resetTemplates();
	const bank = await readWholeBank(200);
	saved = new Map(bank.filter((r) => r.title.startsWith(TAG)).map((r) => [r.id, r]));
});

beforeEach(resetTemplates);

afterAll(async () => {
	await deleteTemplates();
	const pg = await getPostgresClient();
	await pg.query('delete from public.classification_nodes where id = $1', [archivedNode]);
	const leftovers = (await listBankImages(service, 'questions')).filter((i) =>
		i.path.startsWith(`${IMAGE_FOLDER}/`)
	);
	if (leftovers.length > 0) {
		await service.storage.from(IMAGE_BANK_BUCKETS.questions).remove(leftovers.map((i) => i.path));
	}
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('sauvegarder la banque de modèles', () => {
	it('emporte le modèle publié avec son nœud, ses points et son contenu', () => {
		const record = savedRecord(rangedId);

		expect(record).toMatchObject({
			title: `${TAG} rangé`,
			status: 'published',
			type: 'fill_in_blanks',
			created_by: teacherId,
			classification_node_id: spots[0].node,
			point_ids: [spots[0].point],
			variations: [{ statement: 'Combien font 2 + 2 ?' }],
			description: 'Décor du test'
		});
	});

	it('emporte aussi le brouillon, sans rangement', () => {
		expect(savedRecord(draftId)).toMatchObject({
			status: 'draft',
			classification_node_id: null,
			point_ids: []
		});
	});

	it('lit toute la banque page par page, sans trou ni doublon', async () => {
		const stats = await getQuestionBackupStats(service);
		const bank = await readWholeBank(1);

		expect(bank.length).toBe(stats.question_templates);
		expect(new Set(bank.map((r) => r.id)).size).toBe(bank.length);
		expect(bank.filter((r) => r.title.startsWith(TAG))).toHaveLength(2);
		// Chaque rattachement de la base est dans une page, une seule fois
		expect(bank.reduce((n, r) => n + r.point_ids.length, 0)).toBe(stats.question_template_points);
	});

	it('compte les modèles publiés à part', async () => {
		const stats = await getQuestionBackupStats(service);
		const bank = await readWholeBank(200);

		expect(stats.published).toBe(bank.filter((r) => r.status === 'published').length);
	});
});

describe('aperçu avant restauration', () => {
	it('dit combien existent, combien sont publiés, combien reviendront', async () => {
		const preview = await previewQuestionRestore(service, [rangedId, draftId, UNKNOWN_ID]);

		expect(preview).toEqual({ present: 2, present_published: 1, absent: 1 });
	});
});

describe('restaurer : garder ce qui existe', () => {
	it('ne touche pas un modèle présent, même modifié depuis', async () => {
		await must(
			service
				.from('question_templates')
				.update({ title: `${TAG} retouché` })
				.eq('id', rangedId)
		);

		const result = await restore([savedRecord(rangedId)]);

		expect(result.success).toBe(true);
		expect(result.stats.question_templates).toMatchObject({ skipped: 1, imported: 0, replaced: 0 });
		expect((await inBase(rangedId)).title).toBe(`${TAG} retouché`);
	});

	it('fait revenir un modèle supprimé avec le même identifiant, son nœud et ses points', async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));
		expect(await inBase(rangedId)).toBeNull();

		const result = await restore([savedRecord(rangedId), savedRecord(draftId)]);

		expect(result.success).toBe(true);
		expect(result.warnings).toEqual([]);
		expect(result.stats.question_templates).toMatchObject({ imported: 1, skipped: 1 });
		expect(result.stats.points).toMatchObject({ restored: 1, failed: 0 });
		expect(await inBase(rangedId)).toMatchObject({
			title: `${TAG} rangé`,
			status: 'published',
			created_by: teacherId,
			node: spots[0].node,
			points: [spots[0].point]
		});
	});

	it('relancé, le même fichier ne crée aucun doublon', async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));
		await restore([savedRecord(rangedId)]);

		const again = await restore([savedRecord(rangedId)]);

		expect(again.stats.question_templates).toMatchObject({ skipped: 1, imported: 0 });
		expect((await inBase(rangedId)).points).toEqual([spots[0].point]);
	});

	it('ne supprime pas un modèle absent du fichier', async () => {
		await restore([savedRecord(rangedId)]);

		expect(await inBase(draftId)).not.toBeNull();
	});
});

describe('restaurer : remplacer par la sauvegarde', () => {
	it('remet le contenu et le rangement comme dans le fichier', async () => {
		// Depuis la sauvegarde : titre retouché, modèle déplacé, point changé
		await must(
			service
				.from('question_template_points')
				.delete()
				.eq('template_id', rangedId)
				.eq('point_id', spots[0].point)
		);
		await must(
			service
				.from('question_templates')
				.update({ title: `${TAG} retouché`, classification_node_id: spots[1].node })
				.eq('id', rangedId)
		);
		await must(
			service
				.from('question_template_points')
				.insert({ template_id: rangedId, point_id: spots[1].point })
		);

		const result = await restore([savedRecord(rangedId)], 'replace');

		expect(result.errors).toEqual([]);
		expect(result.stats.question_templates).toMatchObject({ replaced: 1, imported: 0 });
		expect(result.stats.points).toMatchObject({ removed: 1, restored: 1, failed: 0 });
		expect(await inBase(rangedId)).toMatchObject({
			title: `${TAG} rangé`,
			node: spots[0].node,
			points: [spots[0].point]
		});
	});

	it('retire le rangement d’un modèle qui n’en avait pas dans le fichier', async () => {
		await must(
			service
				.from('question_templates')
				.update({ classification_node_id: spots[0].node })
				.eq('id', draftId)
		);
		await must(
			service
				.from('question_template_points')
				.insert({ template_id: draftId, point_id: spots[0].point })
		);

		const result = await restore([savedRecord(draftId)], 'replace');

		expect(result.errors).toEqual([]);
		expect(await inBase(draftId)).toMatchObject({ node: null, points: [] });
	});

	it('garde l’auteur actuel quand celui du fichier n’existe plus', async () => {
		const record = { ...savedRecord(rangedId), created_by: UNKNOWN_ID };

		const result = await restore([record], 'replace');

		expect(result.stats.question_templates.replaced).toBe(1);
		expect(result.warnings.map((w) => w.message)).toEqual([
			'Auteur du fichier introuvable : l’auteur actuel est gardé'
		]);
		expect((await inBase(rangedId)).created_by).toBe(teacherId);
	});

	it('laisse le rangement en place quand le nœud du fichier a disparu', async () => {
		const record = {
			...savedRecord(rangedId),
			title: `${TAG} contenu du fichier`,
			classification_node_id: UNKNOWN_ID
		};

		const result = await restore([record], 'replace');

		expect(result.stats.question_templates.replaced).toBe(1);
		expect(result.warnings).toHaveLength(1);
		expect(result.warnings[0].message).toContain('laissés en place');
		expect(await inBase(rangedId)).toMatchObject({
			title: `${TAG} contenu du fichier`,
			node: spots[0].node,
			points: [spots[0].point]
		});
	});
});

describe('restaurer : ce qui ne peut pas revenir est signalé', () => {
	beforeEach(async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));
	});

	it('point du programme disparu : le modèle revient sans ce rattachement', async () => {
		const record = savedRecord(rangedId);
		record.point_ids = [spots[0].point, UNKNOWN_ID];

		const result = await restore([record]);

		expect(result.success).toBe(true);
		expect(result.stats.question_templates.imported).toBe(1);
		expect(result.stats.points).toMatchObject({ restored: 1, failed: 1 });
		expect(result.warnings).toHaveLength(1);
		expect(result.warnings[0]).toMatchObject({ record_id: rangedId, title: `${TAG} rangé` });
		expect((await inBase(rangedId)).points).toEqual([spots[0].point]);
	});

	it('nœud disparu : le modèle revient sans rangement ni points', async () => {
		const record = { ...savedRecord(rangedId), classification_node_id: UNKNOWN_ID };

		const result = await restore([record]);

		expect(result.stats.question_templates.imported).toBe(1);
		expect(result.stats.points.failed).toBe(1);
		expect(result.warnings[0].message).toContain('n’existe plus');
		expect(await inBase(rangedId)).toMatchObject({ node: null, points: [] });
	});

	it('nœud archivé : le modèle revient sans rangement', async () => {
		const record = {
			...savedRecord(rangedId),
			classification_node_id: archivedNode,
			point_ids: []
		};

		const result = await restore([record]);

		expect(result.stats.question_templates.imported).toBe(1);
		expect(result.warnings[0].message).toContain('archivé');
		expect((await inBase(rangedId)).node).toBeNull();
	});

	it('point que la base refuse (autre notion) : signalé, le modèle revient', async () => {
		const record = savedRecord(rangedId);
		record.point_ids = [spots[1].point];

		const result = await restore([record]);

		expect(result.stats.question_templates.imported).toBe(1);
		expect(result.stats.points).toMatchObject({ restored: 0, failed: 1 });
		expect(result.warnings[0].message).toContain('refusé');
		expect((await inBase(rangedId)).points).toEqual([]);
	});

	it('auteur disparu ou élève : le modèle revient sans auteur', async () => {
		const gone = { ...savedRecord(rangedId), created_by: UNKNOWN_ID };
		const result = await restore([gone]);
		expect(result.warnings.map((w) => w.message)).toEqual([
			'Auteur introuvable : le modèle revient sans auteur'
		]);
		expect((await inBase(rangedId)).created_by).toBeNull();

		await must(service.from('question_templates').delete().eq('id', rangedId));
		await restore([{ ...savedRecord(rangedId), created_by: studentId }]);
		expect((await inBase(rangedId)).created_by).toBeNull();
	});

	it('modèle que la base refuse (type inconnu) : en échec, les autres reviennent', async () => {
		await must(service.from('question_templates').delete().eq('id', draftId));
		const broken = { ...savedRecord(rangedId), type: 'type_inconnu' };

		const result = await restore([broken, savedRecord(draftId)]);

		expect(result.success).toBe(false);
		expect(result.stats.question_templates).toMatchObject({ imported: 1, failed: 1 });
		expect(result.errors).toHaveLength(1);
		expect(result.errors[0]).toMatchObject({ record_id: rangedId });
		expect(await inBase(rangedId)).toBeNull();
		expect(await inBase(draftId)).not.toBeNull();
	});
});

describe('restaurer : une panne au milieu ne laisse rien à moitié', () => {
	/** Le client service, sauf que poser un point échoue comme une coupure (erreur sans code) */
	function withBrokenPointInserts(): typeof service {
		return new Proxy(service, {
			get(target, property, receiver) {
				if (property !== 'from') return Reflect.get(target, property, receiver);
				return (table: string) => {
					const builder = target.from(table as 'question_template_points');
					if (table !== 'question_template_points') return builder;
					return new Proxy(builder, {
						get(inner, key, innerReceiver) {
							if (key !== 'insert') return Reflect.get(inner, key, innerReceiver);
							return () => ({
								select: async () => ({ data: null, error: { message: 'coupure réseau' } })
							});
						}
					});
				};
			}
		});
	}

	it('rattachements coupés : le modèle neuf n’est pas gardé à moitié, la relance le finit', async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));

		const cut = await restoreQuestionBatch(
			withBrokenPointInserts(),
			batchOf(savedRecord(rangedId)),
			{
				conflict_strategy: 'skip'
			}
		);

		expect(cut.success).toBe(false);
		expect(cut.stats.question_templates).toMatchObject({ imported: 0, failed: 1 });
		expect(cut.stats.points.restored).toBe(0);
		expect(cut.errors[0].error).toContain('relancer le fichier');
		expect(await inBase(rangedId)).toBeNull();

		// Relancé en « garder », le même fichier finit le travail
		const again = await restore([savedRecord(rangedId)]);
		expect(again.success).toBe(true);
		expect(await inBase(rangedId)).toMatchObject({ node: spots[0].node, points: [spots[0].point] });
	});

	it('remplacement refusé par la base : les points retirés pour lui sont remis', async () => {
		// Le modèle porte un point que le fichier n'a pas ; le fichier porte un type que la base refuse
		const record = { ...savedRecord(rangedId), type: 'type_inconnu', point_ids: [] };

		const result = await restore([record], 'replace');

		expect(result.success).toBe(false);
		expect(result.stats.question_templates).toMatchObject({ replaced: 0, failed: 1 });
		expect(result.stats.points.removed).toBe(0);
		expect(await inBase(rangedId)).toMatchObject({
			title: `${TAG} rangé`,
			node: spots[0].node,
			points: [spots[0].point]
		});
	});

	it('point en double dans le fichier : posé une fois, sans échec', async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));
		const record = savedRecord(rangedId);
		record.point_ids = [spots[0].point, spots[0].point];

		const result = await restore([record]);

		expect(result.stats.points).toMatchObject({ restored: 1, failed: 0 });
		expect(result.warnings).toEqual([]);
	});

	it('modèle que l’éditeur refuserait aujourd’hui : il revient, et le bilan le dit', async () => {
		await must(service.from('question_templates').delete().eq('id', draftId));
		const record = { ...savedRecord(draftId), variations: [{ ancien: 'format' }] };

		const result = await restore([record]);

		expect(result.stats.question_templates.imported).toBe(1);
		expect(result.warnings).toHaveLength(1);
		expect(result.warnings[0].message).toContain('l’éditeur le refuserait');
		expect(await inBase(draftId)).not.toBeNull();
	});
});

describe('restaurer : fichier refusé avant toute écriture', () => {
	it('fichier d’un autre format', async () => {
		await must(service.from('question_templates').delete().eq('id', rangedId));
		const other = { ...batchOf(savedRecord(rangedId)), format: 'chiphre-backup' };

		const result = await restoreQuestionBatch(service, other, { conflict_strategy: 'skip' });

		expect(result.success).toBe(false);
		expect(result.errors[0].error).toContain('n’est pas une sauvegarde de modèles');
		expect(await inBase(rangedId)).toBeNull();
	});

	it('modèle abîmé (sans variation) : tout le lot est refusé', async () => {
		await must(service.from('question_templates').delete().eq('id', draftId));
		const broken = { ...savedRecord(rangedId), variations: [] };

		const result = await restore([savedRecord(draftId), broken]);

		expect(result.success).toBe(false);
		expect(result.stats.question_templates.imported).toBe(0);
		expect(await inBase(draftId)).toBeNull();
	});

	it('stratégie inconnue', async () => {
		const result = await restoreQuestionBatch(service, batchOf(savedRecord(rangedId)), {
			conflict_strategy: 'effacer'
		});

		expect(result.success).toBe(false);
	});
});

describe('images de la banque', () => {
	const path = `${IMAGE_FOLDER}/figure.png`;

	it('remet une image absente, puis ne la touche plus', async () => {
		expect(await restoreBankImage(service, 'questions', path, PNG)).toBe('restored');

		// Même chemin, autre contenu : l'image en place est gardée
		expect(await restoreBankImage(service, 'questions', path, OTHER_PNG)).toBe('kept');

		const stored = await downloadBankImage(service, 'questions', path);
		expect(stored?.contentType).toBe('image/png');
		expect([...new Uint8Array(await stored!.blob.arrayBuffer())]).toEqual([...PNG]);
	});

	it('la liste du compartiment la contient, avec sa taille, dossiers parcourus', async () => {
		await restoreBankImage(service, 'questions', `${IMAGE_FOLDER}/sous/dossier/autre.png`, PNG);

		const mine = (await listBankImages(service, 'questions')).filter((i) =>
			i.path.startsWith(`${IMAGE_FOLDER}/`)
		);

		expect(mine).toEqual([
			{ path, size: PNG.length },
			{ path: `${IMAGE_FOLDER}/sous/dossier/autre.png`, size: PNG.length }
		]);
	});

	it('refuse un contenu qui n’est pas l’image annoncée, sans rien écrire', async () => {
		const fake = `${IMAGE_FOLDER}/page.png`;
		const html = new TextEncoder().encode('<html><script>alert(1)</script></html>');

		await expect(restoreBankImage(service, 'questions', fake, html)).rejects.toThrow(
			'ne correspond pas'
		);
		expect(await downloadBankImage(service, 'questions', fake)).toBeNull();
	});

	it('ignore le marqueur de dossier vide, et sauvegarde un fichier qui n’est pas une image', async () => {
		const bucket = service.storage.from(IMAGE_BANK_BUCKETS.questions);
		const notes = `${IMAGE_FOLDER}/vide/notes+v2.txt`;
		await bucket.upload(`${IMAGE_FOLDER}/vide/.emptyFolderPlaceholder`, new Uint8Array([0]));
		await bucket.upload(notes, new TextEncoder().encode('note'), { contentType: 'text/plain' });

		const mine = (await listBankImages(service, 'questions'))
			.map((i) => i.path)
			.filter((path) => path.startsWith(`${IMAGE_FOLDER}/vide/`));
		const read = await downloadBankImage(service, 'questions', notes);
		await bucket.remove([`${IMAGE_FOLDER}/vide/.emptyFolderPlaceholder`, notes]);

		expect(mine).toEqual([notes]);
		// Jamais servi comme une page : type neutre
		expect(read?.contentType).toBe('application/octet-stream');
		expect(await read?.blob.text()).toBe('note');
	});

	it('ne remet pas un SVG dans la banque de questions', async () => {
		const svg = new TextEncoder().encode('<svg xmlns="http://www.w3.org/2000/svg"></svg>');

		await expect(
			restoreBankImage(service, 'questions', `${IMAGE_FOLDER}/dessin.svg`, svg)
		).rejects.toThrow('SVG');
		expect(await downloadBankImage(service, 'questions', `${IMAGE_FOLDER}/dessin.svg`)).toBeNull();
	});

	it('rend null pour une image qui n’existe pas', async () => {
		expect(await downloadBankImage(service, 'questions', `${IMAGE_FOLDER}/absente.png`)).toBeNull();
	});
});
