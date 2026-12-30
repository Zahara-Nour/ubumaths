/**
 * Sauvegarde et restauration de la banque de modèles de questions (admin).
 *
 * Lecture par pages (la banque pèse ~45 Mo de texte, l'hébergeur plafonne une réponse d'un bloc),
 * restauration par lots envoyés par la page. Client service, rendu par `requireBackupAdmin`.
 *
 * Une restauration ne supprime jamais un modèle. « Garder » ne touche pas un modèle présent ;
 * « remplacer » remet son contenu ET son rangement (nœud, points du programme) comme dans le
 * fichier : un point ajouté depuis est retiré. Un nœud ou un point qui ne peut pas revenir
 * (disparu, archivé, refusé par les règles de la base) est signalé, et le modèle revient sans lui.
 *
 * Ordre d'écriture imposé par la base (`question_template_points_check_rules`,
 * `question_templates_guard_point_tags`) : un point ne se pose que sur un modèle rangé dans son
 * nœud ou sa notion ; un modèle ne change pas de nœud tant qu'un point incompatible y est posé.
 * D'où : retirer les points en trop, puis écrire le modèle, puis poser les points qui manquent.
 *
 * @module server/admin/question-backup
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import { fetchAllPages } from '#lib/server/admin/backup-pages.ts';
import { createQuestionTemplateSchema } from '#lib/server/validation/questions.ts';
import {
	EXPORT_PAGE_SIZE,
	QUESTION_BACKUP_FORMAT,
	QUESTION_BACKUP_VERSION,
	emptyQuestionRestoreResult,
	questionBackupSchema,
	questionRestoreOptionsSchema,
	type QuestionBackupStats,
	type QuestionRestorePreview,
	type QuestionRestoreResult,
	type QuestionTemplateBackupRecord
} from '#lib/utils/question-backup-format.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type TemplateRow = Database['public']['Tables']['question_templates']['Row'];
type TemplateInsert = Database['public']['Tables']['question_templates']['Insert'];

export interface QuestionBackupPage {
	format: typeof QUESTION_BACKUP_FORMAT;
	version: typeof QUESTION_BACKUP_VERSION;
	records: QuestionTemplateBackupRecord[];
	/** Curseur de la page suivante ; `null` à la dernière */
	next: string | null;
}

/** Ce qui existe en base au moment de la restauration */
interface References {
	/** Notions et sous-notions, avec leur archivage : une branche ne range rien */
	nodes: Map<string, { archived: boolean }>;
	points: Set<string>;
	/** Profs et admins : jamais un élève comme auteur */
	authors: Set<string>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Identifiants par filtre `in` : ils partent dans l'adresse, dont la taille est bornée */
const IN_BATCH = 50;

/** Modèles restaurés en même temps */
const CONCURRENCY = 6;

// ============================================================================
// FONCTIONS — outils
// ============================================================================

function toJson(value: unknown): Json | null {
	return (value ?? null) as Json | null;
}

function chunks<T>(items: T[], size: number): T[][] {
	const out: T[][] = [];
	for (let i = 0; i < items.length; i += size) out.push(items.slice(i, i + size));
	return out;
}

/** `work` sur chaque élément, au plus `CONCURRENCY` à la fois */
async function forEachLimited<T>(items: T[], work: (item: T) => Promise<void>): Promise<void> {
	let next = 0;
	const runners = Array.from({ length: Math.min(CONCURRENCY, items.length) }, async () => {
		while (next < items.length) {
			const item = items[next++];
			await work(item);
		}
	});
	await Promise.all(runners);
}

// ============================================================================
// FONCTIONS — compter, lire
// ============================================================================

export async function getQuestionBackupStats(supabase: Client): Promise<QuestionBackupStats> {
	const [all, published, points] = await Promise.all([
		supabase.from('question_templates').select('id', { count: 'exact', head: true }),
		supabase
			.from('question_templates')
			.select('id', { count: 'exact', head: true })
			.eq('status', 'published'),
		supabase.from('question_template_points').select('template_id', { count: 'exact', head: true })
	]);
	const failure = all.error ?? published.error ?? points.error;
	if (failure) throw new Error(`Modèles illisibles : ${failure.message}`);
	return {
		question_templates: all.count ?? 0,
		published: published.count ?? 0,
		question_template_points: points.count ?? 0
	};
}

/**
 * Une page de la banque, dans l'ordre des identifiants.
 *
 * @param after - dernier identifiant de la page précédente, `null` pour la première
 */
export async function exportQuestionPage(
	supabase: Client,
	after: string | null,
	limit = EXPORT_PAGE_SIZE
): Promise<QuestionBackupPage> {
	let query = supabase.from('question_templates').select('*').order('id').limit(limit);
	if (after) query = query.gt('id', after);
	const { data, error } = await query;
	if (error) throw new Error(`Modèles illisibles : ${error.message}`);
	const rows = data ?? [];

	const pointsByTemplate = new Map<string, string[]>();
	if (rows.length > 0) {
		// La page est une tranche d'identifiants : ses rattachements se lisent par bornes
		const first = rows[0].id;
		const last = rows[rows.length - 1].id;
		const links = await fetchAllPages('Rattachements illisibles', (from, to) =>
			supabase
				.from('question_template_points')
				.select('template_id, point_id')
				.gte('template_id', first)
				.lte('template_id', last)
				.order('template_id')
				.order('point_id')
				.range(from, to)
		);
		for (const link of links) {
			const list = pointsByTemplate.get(link.template_id) ?? [];
			list.push(link.point_id);
			pointsByTemplate.set(link.template_id, list);
		}
	}

	return {
		format: QUESTION_BACKUP_FORMAT,
		version: QUESTION_BACKUP_VERSION,
		records: rows.map((row) => toRecord(row, pointsByTemplate.get(row.id) ?? [])),
		next: rows.length === limit ? rows[rows.length - 1].id : null
	};
}

function toRecord(row: TemplateRow, pointIds: string[]): QuestionTemplateBackupRecord {
	return {
		id: row.id,
		type: row.type,
		title: row.title,
		description: row.description,
		status: row.status === 'published' ? 'published' : 'draft',
		grades: row.grades,
		level: row.level,
		delay: row.delay,
		exercise_instruction: row.exercise_instruction,
		variations: Array.isArray(row.variations) ? row.variations : [],
		options: row.options,
		precision: row.precision,
		shared: row.shared,
		default_display_options: row.default_display_options,
		test_specs: row.test_specs,
		created_by: row.created_by,
		created_at: row.created_at,
		updated_at: row.updated_at,
		classification_node_id: row.classification_node_id,
		point_ids: pointIds
	};
}

/** Ce qu'une restauration du fichier trouverait en base, sans rien écrire. */
export async function previewQuestionRestore(
	supabase: Client,
	ids: string[]
): Promise<QuestionRestorePreview> {
	const wanted = new Set(ids);
	const rows = await fetchAllPages('Modèles illisibles', (from, to) =>
		supabase.from('question_templates').select('id, status').order('id').range(from, to)
	);
	let present = 0;
	let presentPublished = 0;
	for (const row of rows) {
		if (!wanted.has(row.id)) continue;
		present += 1;
		if (row.status === 'published') presentPublished += 1;
	}
	return { present, present_published: presentPublished, absent: wanted.size - present };
}

// ============================================================================
// FONCTIONS — restaurer
// ============================================================================

async function loadReferences(supabase: Client): Promise<References> {
	const [nodes, points, authors] = await Promise.all([
		fetchAllPages('Arbre de rangement illisible', (from, to) =>
			supabase
				.from('classification_nodes')
				.select('id, archived_at')
				.in('kind', ['notion', 'subnotion'])
				.order('id')
				.range(from, to)
		),
		fetchAllPages('Points du programme illisibles', (from, to) =>
			supabase.from('curriculum_points').select('id').order('id').range(from, to)
		),
		fetchAllPages('Comptes illisibles', (from, to) =>
			supabase
				.from('profiles')
				.select('id')
				.in('role', ['teacher', 'admin'])
				.order('id')
				.range(from, to)
		)
	]);
	return {
		nodes: new Map(nodes.map((n) => [n.id, { archived: n.archived_at !== null }])),
		points: new Set(points.map((p) => p.id)),
		authors: new Set(authors.map((a) => a.id))
	};
}

/** Les modèles du lot déjà en base, avec leur nœud */
async function loadExisting(supabase: Client, ids: string[]): Promise<Map<string, string | null>> {
	const existing = new Map<string, string | null>();
	for (const batch of chunks(ids, IN_BATCH)) {
		const { data, error } = await supabase
			.from('question_templates')
			.select('id, classification_node_id')
			.in('id', batch);
		if (error) throw new Error(`Modèles illisibles : ${error.message}`);
		for (const row of data ?? []) existing.set(row.id, row.classification_node_id);
	}
	return existing;
}

/** Les colonnes de contenu, sans le rangement */
function contentColumns(
	record: QuestionTemplateBackupRecord
): Omit<TemplateInsert, 'classification_node_id' | 'created_by'> {
	return {
		id: record.id,
		type: record.type,
		title: record.title,
		description: record.description ?? null,
		status: record.status,
		grades: record.grades,
		level: record.level,
		delay: record.delay ?? null,
		exercise_instruction: record.exercise_instruction ?? null,
		variations: record.variations as NonNullable<Json>,
		options: toJson(record.options),
		precision: toJson(record.precision),
		shared: toJson(record.shared),
		default_display_options: toJson(record.default_display_options),
		test_specs: toJson(record.test_specs),
		...(record.created_at ? { created_at: record.created_at } : {}),
		...(record.updated_at ? { updated_at: record.updated_at } : {})
	};
}

/**
 * Le nœud du fichier peut-il être écrit ? Un nœud archivé reste valable là où il est déjà.
 *
 * @returns `null` si oui, sinon la raison
 */
function nodeRefusal(
	wanted: string | null,
	current: string | null | undefined,
	refs: References
): string | null {
	if (wanted === null) return null;
	const node = refs.nodes.get(wanted);
	if (!node) return 'son nœud de rangement n’existe plus (ou n’est plus une notion)';
	if (node.archived && wanted !== current) return 'son nœud de rangement est archivé';
	return null;
}

/**
 * La base a-t-elle REFUSÉ l'écriture (contrainte, clé, règle d'un déclencheur) ? Relancer ne
 * changerait rien. Tout le reste (panne, coupure) est passager : à relancer.
 */
function isRuleRefusal(error: { code?: string | null } | null): boolean {
	const code = error?.code ?? '';
	return code.startsWith('23') || code.startsWith('P0') || code === '42501';
}

/** Ce que l'éditeur de modèles dirait de cet enregistrement ; `null` s'il l'accepte */
function editorRefusal(record: QuestionTemplateBackupRecord): string | null {
	const parsed = createQuestionTemplateSchema.safeParse({
		type: record.type,
		title: record.title,
		description: record.description,
		variations: record.variations,
		exerciseInstruction: record.exercise_instruction,
		shared: record.shared,
		defaultDisplayOptions: record.default_display_options,
		options: record.options,
		grades: record.grades,
		classification_node_id: record.classification_node_id,
		level: record.level,
		status: record.status,
		delay: record.delay,
		testSpecs: record.test_specs
	});
	if (parsed.success) return null;
	const issue = parsed.error.issues[0];
	return `${issue.path.join('.') || 'modèle'} : ${issue.message}`;
}

/**
 * Une sauvegarde rend ce qu'elle a pris, même un modèle que l'éditeur refuserait aujourd'hui
 * (2 modèles sur 7 132 le 2026-12-30) : il revient, et le bilan le dit.
 */
function warnIfEditorWouldRefuse(
	record: QuestionTemplateBackupRecord,
	result: QuestionRestoreResult
): void {
	const refusal = editorRefusal(record);
	if (refusal === null) return;
	result.warnings.push({
		record_id: record.id,
		title: record.title,
		message: `Revenu tel que dans le fichier, mais l’éditeur le refuserait aujourd’hui : ${refusal}`
	});
}

/**
 * Pose des points sur un modèle : d'un bloc, puis un par un si le bloc est refusé, pour nommer
 * le point en cause.
 *
 * @returns `false` si une panne passagère a empêché une écriture (à relancer)
 */
async function addPoints(
	supabase: Client,
	record: QuestionTemplateBackupRecord,
	pointIds: string[],
	refs: References,
	result: QuestionRestoreResult
): Promise<boolean> {
	const known: string[] = [];
	for (const pointId of pointIds) {
		if (refs.points.has(pointId)) {
			known.push(pointId);
			continue;
		}
		result.stats.points.failed += 1;
		result.warnings.push({
			record_id: record.id,
			title: record.title,
			message: `Point du programme ${pointId.slice(0, 8)} disparu : rattachement non remis`
		});
	}
	if (known.length === 0) return true;

	const block = await supabase
		.from('question_template_points')
		.insert(known.map((point_id) => ({ template_id: record.id, point_id })))
		.select('point_id');
	if (!block.error && (block.data ?? []).length === known.length) {
		result.stats.points.restored += known.length;
		return true;
	}

	let complete = true;
	for (const pointId of known) {
		const { data, error } = await supabase
			.from('question_template_points')
			.insert({ template_id: record.id, point_id: pointId })
			.select('point_id');
		if (!error && (data ?? []).length === 1) {
			result.stats.points.restored += 1;
			continue;
		}
		result.stats.points.failed += 1;
		if (isRuleRefusal(error)) {
			result.warnings.push({
				record_id: record.id,
				title: record.title,
				message: `Rattachement au point ${pointId.slice(0, 8)} refusé : ${error?.message ?? 'règle de la base'}`
			});
		} else {
			complete = false;
		}
	}
	return complete;
}

async function insertTemplate(
	supabase: Client,
	record: QuestionTemplateBackupRecord,
	createdBy: string | null,
	refs: References,
	result: QuestionRestoreResult
): Promise<void> {
	const wantedNode = record.classification_node_id ?? null;
	const refusal = nodeRefusal(wantedNode, undefined, refs);
	const { data, error } = await supabase
		.from('question_templates')
		.insert({
			...contentColumns(record),
			created_by: createdBy,
			classification_node_id: refusal ? null : wantedNode
		})
		.select('id');
	if (error || (data ?? []).length !== 1) {
		result.stats.question_templates.failed += 1;
		result.errors.push({
			record_id: record.id,
			title: record.title,
			error: error?.message ?? 'Aucune ligne écrite'
		});
		return;
	}

	if (refusal) {
		result.stats.question_templates.imported += 1;
		result.stats.points.failed += record.point_ids.length;
		result.warnings.push({
			record_id: record.id,
			title: record.title,
			message: `Revenu sans rangement ni points du programme : ${refusal}`
		});
		warnIfEditorWouldRefuse(record, result);
		return;
	}

	const pointsBefore = { ...result.stats.points };
	const complete = await addPoints(supabase, record, record.point_ids, refs, result);
	if (complete) {
		result.stats.question_templates.imported += 1;
		warnIfEditorWouldRefuse(record, result);
		return;
	}

	// Panne au milieu des rattachements : le modèle qu'on vient d'écrire est retiré, pour qu'une
	// relance le reprenne en entier (présent, « garder » ne le compléterait pas)
	const undone = await supabase
		.from('question_templates')
		.delete()
		.eq('id', record.id)
		.select('id');
	result.stats.points = pointsBefore;
	result.stats.question_templates.failed += 1;
	result.errors.push({
		record_id: record.id,
		title: record.title,
		error:
			!undone.error && (undone.data ?? []).length === 1
				? 'Panne pendant les rattachements : modèle non restauré, relancer le fichier'
				: 'Panne pendant les rattachements : modèle revenu SANS tous ses points, relancer en « remplacer »'
	});
}

async function replaceTemplate(
	supabase: Client,
	record: QuestionTemplateBackupRecord,
	author: { created_by?: string | null },
	currentNode: string | null,
	refs: References,
	result: QuestionRestoreResult
): Promise<void> {
	const wantedNode = record.classification_node_id ?? null;
	const refusal = nodeRefusal(wantedNode, currentNode, refs);

	let missing: string[] = [];
	let removed: string[] = [];
	if (!refusal) {
		const { data: links, error: readError } = await supabase
			.from('question_template_points')
			.select('point_id')
			.eq('template_id', record.id);
		if (readError) {
			result.stats.question_templates.failed += 1;
			result.errors.push({ record_id: record.id, title: record.title, error: readError.message });
			return;
		}
		const current = new Set((links ?? []).map((l) => l.point_id));
		const wanted = new Set(record.point_ids);
		const extra = [...current].filter((id) => !wanted.has(id));
		missing = record.point_ids.filter((id) => !current.has(id));

		if (extra.length > 0) {
			const { data: gone, error: removeError } = await supabase
				.from('question_template_points')
				.delete()
				.eq('template_id', record.id)
				.in('point_id', extra)
				.select('point_id');
			removed = (gone ?? []).map((g) => g.point_id);
			if (removeError || removed.length !== extra.length) {
				await putBack(supabase, record.id, removed);
				result.stats.question_templates.failed += 1;
				result.errors.push({
					record_id: record.id,
					title: record.title,
					error: `Points en trop non retirés : ${removeError?.message ?? 'lignes manquantes'}`
				});
				return;
			}
		}
	}

	// Sans `id` : la clé ne se réécrit pas. `updated_at` est réécrit par la base (date du jour).
	const { id: _id, ...columns } = contentColumns(record);
	const content = { ...columns, ...author };
	const { data, error } = await supabase
		.from('question_templates')
		.update(refusal ? content : { ...content, classification_node_id: wantedNode })
		.eq('id', record.id)
		.select('id');
	if (error || (data ?? []).length !== 1) {
		// Le modèle n'a pas changé : les points retirés pour lui faire place sont remis
		const back = await putBack(supabase, record.id, removed);
		result.stats.question_templates.failed += 1;
		result.errors.push({
			record_id: record.id,
			title: record.title,
			error:
				(error?.message ?? 'Aucune ligne écrite') +
				(back ? '' : ' — et des points du programme retirés n’ont pas pu être remis')
		});
		return;
	}
	result.stats.question_templates.replaced += 1;
	result.stats.points.removed += removed.length;

	if (refusal) {
		result.warnings.push({
			record_id: record.id,
			title: record.title,
			message: `Contenu remplacé, rangement et points du programme laissés en place : ${refusal}`
		});
		warnIfEditorWouldRefuse(record, result);
		return;
	}
	const complete = await addPoints(supabase, record, missing, refs, result);
	if (!complete) {
		result.errors.push({
			record_id: record.id,
			title: record.title,
			error: 'Panne pendant les rattachements : relancer le fichier en « remplacer »'
		});
	}
	warnIfEditorWouldRefuse(record, result);
}

/** Remet des points retirés ; `true` si tous y sont de nouveau (ou s'il n'y avait rien à remettre) */
async function putBack(supabase: Client, templateId: string, pointIds: string[]): Promise<boolean> {
	if (pointIds.length === 0) return true;
	const { data, error } = await supabase
		.from('question_template_points')
		.insert(pointIds.map((point_id) => ({ template_id: templateId, point_id })))
		.select('point_id');
	return !error && (data ?? []).length === pointIds.length;
}

/**
 * Restaure un lot de modèles.
 *
 * @param supabase - client rendu par `requireBackupAdmin`
 * @param backupData - un lot au format du fichier (validé ici)
 * @param options - `conflict_strategy` : `skip` (défaut) ou `replace`
 */
export async function restoreQuestionBatch(
	supabase: Client,
	backupData: unknown,
	options: unknown
): Promise<QuestionRestoreResult> {
	const result = emptyQuestionRestoreResult();

	const backup = questionBackupSchema.safeParse(backupData);
	if (!backup.success) {
		const issue = backup.error.issues[0];
		result.success = false;
		result.errors.push({
			record_id: '',
			title: '',
			error: `Fichier refusé : ${issue.message} (${issue.path.join('.') || 'racine'})`
		});
		return result;
	}
	const opts = questionRestoreOptionsSchema.safeParse(options);
	if (!opts.success) {
		result.success = false;
		result.errors.push({ record_id: '', title: '', error: 'Options de restauration invalides' });
		return result;
	}

	// Un identifiant en double dans le lot s'écrirait deux fois en même temps
	const records = [...new Map(backup.data.data.question_templates.map((r) => [r.id, r])).values()];
	if (records.length === 0) return result;

	const [refs, existing] = await Promise.all([
		loadReferences(supabase),
		loadExisting(
			supabase,
			records.map((r) => r.id)
		)
	]);
	const replace = opts.data.conflict_strategy === 'replace';

	await forEachLimited(records, async (record) => {
		const present = existing.has(record.id);
		if (present && !replace) {
			result.stats.question_templates.skipped += 1;
			return;
		}

		// Auteur disparu : un modèle neuf revient sans auteur, un modèle présent garde le sien
		const wantedAuthor = record.created_by ?? null;
		const authorKnown = wantedAuthor === null || refs.authors.has(wantedAuthor);
		if (!authorKnown) {
			result.warnings.push({
				record_id: record.id,
				title: record.title,
				message: present
					? 'Auteur du fichier introuvable : l’auteur actuel est gardé'
					: 'Auteur introuvable : le modèle revient sans auteur'
			});
		}

		try {
			if (present) {
				await replaceTemplate(
					supabase,
					record,
					authorKnown ? { created_by: wantedAuthor } : {},
					existing.get(record.id) ?? null,
					refs,
					result
				);
			} else {
				await insertTemplate(supabase, record, authorKnown ? wantedAuthor : null, refs, result);
			}
		} catch (err) {
			result.stats.question_templates.failed += 1;
			result.errors.push({
				record_id: record.id,
				title: record.title,
				error: err instanceof Error ? err.message : 'Erreur inattendue'
			});
		}
	});

	result.success = result.errors.length === 0;
	return result;
}
