/**
 * Question d'un signalement, jointe au moment où l'admin le lit
 * ============================================================
 *
 * En contrôle, en Grand Prix et contre le Czar, le serveur cache à l'élève le modèle, la graine, ou
 * les deux. Le signalement ne porte alors qu'un repère (`source` : la partie et le rang de la
 * question). Le modèle est retrouvé ICI, pour l'admin seul, et n'est jamais écrit dans le
 * signalement, que son auteur peut relire.
 *
 * ⚠️ À n'appeler qu'après `requireAdmin` : ces tables ne sont lisibles que par le service.
 * ⚠️ Le repère vient du navigateur : il ne vaut que si l'auteur était dans cette partie.
 *
 * Partie purgée, lecture en échec : le signalement reste lisible, sans le modèle.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Json } from '#lib/types/database.ts';
import type { QuestionSource, WorkInProgress } from '#lib/types/bug-reports.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { toOriginalChoiceValues } from '#lib/questions/choice-case.ts';
import { asChoiceInstance } from '#lib/questions/choice-from-errors.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { storedInstanceWithoutSeed } from '#lib/server/class-game/questions.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { workListSchema } from '#lib/server/validation/bug-reports.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('lib/server/bug-report-work');

// Types
type Db = SupabaseClient<Database>;

interface ReportLike {
	user_id: string;
	session_context: Json | null;
}

/** Question telle que le serveur l'a gardée */
interface StoredQuestion {
	templateId: string;
	seed: number;
	instance: QuestionInstance | null;
}

export type Replay =
	| {
			ok: true;
			instance: QuestionInstance;
			/** Réponse de l'élève, au format des cartes ; absente s'il n'avait rien répondu */
			values: string[] | null;
			/** Le tirage affiché peut différer de celui de l'élève */
			warning: string | null;
	  }
	| { ok: false; message: string };

// Functions
function contextOf(report: ReportLike): Record<string, unknown> {
	const ctx = report.session_context;
	return ctx && typeof ctx === 'object' && !Array.isArray(ctx) ? { ...ctx } : {};
}

/** L'auteur était-il dans cette partie ? Sinon son repère ne vaut rien. */
async function tookPart(service: Db, source: QuestionSource, userId: string): Promise<boolean> {
	const query =
		source.kind === 'assessment'
			? service.from('test_sessions').select('id').eq('id', source.id).eq('user_id', userId)
			: source.kind === 'grand-prix'
				? service
						.from('grand_prix_riders')
						.select('race_id')
						.eq('race_id', source.id)
						.eq('student_id', userId)
				: service
						.from('czar_fighters')
						.select('battle_id')
						.eq('battle_id', source.id)
						.eq('student_id', userId);
	const { data, error } = await query.maybeSingle();
	if (error) logger.error('Participation illisible :', error);
	return !error && data !== null;
}

async function readStored(
	service: Db,
	source: QuestionSource,
	userId: string
): Promise<StoredQuestion | null> {
	if (!(await tookPart(service, source, userId))) return null;
	const columns = 'template_id, seed, instance' as const;
	const query =
		source.kind === 'assessment'
			? service
					.from('evaluation_attempt_questions')
					.select(columns)
					.eq('test_session_id', source.id)
					.eq('position', source.position)
			: source.kind === 'grand-prix'
				? service
						.from('grand_prix_questions')
						.select(columns)
						.eq('race_id', source.id)
						.eq('position', source.position)
				: service
						.from('czar_questions')
						.select(columns)
						.eq('battle_id', source.id)
						.eq('position', source.position);
	const { data, error } = await query.maybeSingle();
	if (error) logger.error('Question gardée illisible :', error);
	if (error || !data) return null;
	return {
		templateId: data.template_id,
		seed: data.seed,
		instance: storedInstanceWithoutSeed(data.instance)
	};
}

function withStored(work: WorkInProgress, stored: StoredQuestion | null): WorkInProgress {
	if (!stored) return work;
	const variation = stored.instance?.selectedVariationIndex;
	const title = stored.instance?.title;
	return {
		...work,
		id: stored.templateId,
		seed: stored.seed,
		...(variation !== undefined && { variation }),
		...(title && { title })
	};
}

/**
 * Relit la question de chaque signalement (mal formée : retirée) et y joint le modèle caché. Une
 * même question n'est lue qu'une fois. `service` : pour les tests.
 */
export async function attachReportWork(reports: ReportLike[], service?: Db): Promise<void> {
	const reads = new Map<string, Promise<StoredQuestion | null>>();
	const stored = (source: QuestionSource, userId: string) => {
		const key = [source.kind, source.id, source.position, userId].join(' ');
		const known = reads.get(key);
		if (known) return known;
		const read = (async () => readStored(service ?? createServiceRoleClient(), source, userId))();
		const safe = read.catch((err: unknown) => {
			logger.error('Modèle caché introuvable :', err);
			return null;
		});
		reads.set(key, safe);
		return safe;
	};

	await Promise.all(
		reports.map(async (report) => {
			const { work: raw, ...context } = contextOf(report);
			const work = workListSchema.safeParse(raw).data;
			const joined =
				work &&
				(await Promise.all(
					work.map(async (item) =>
						item.source ? withStored(item, await stored(item.source, report.user_id)) : item
					)
				));
			report.session_context = { ...context, ...(joined && { work: joined }) } as unknown as Json;
		})
	);
}

/** Même tirage, refait depuis le modèle ; `null` si le modèle ou la génération manque */
async function regenerate(
	adminClient: Db,
	question: { templateId: string; seed: number; asChoice?: boolean }
): Promise<{ instance: QuestionInstance; updatedAt: string | null } | null> {
	const { data, error } = await adminClient
		.from('question_templates')
		.select('*')
		.eq('id', question.templateId)
		.maybeSingle();
	if (error) logger.error('Modèle illisible :', error);
	if (error || !data) return null;
	const result = generateInstance(toQuestionTemplate(data as QuestionTemplateRow), question.seed);
	if (!result.success || !result.instance) return null;
	const instance =
		(question.asChoice && asChoiceInstance(result.instance, question.seed)) || result.instance;
	return { instance, updatedAt: data.updated_at };
}

/**
 * Question d'un signalement, prête à être rejouée avec la réponse de l'élève. ⚠️ Après
 * `requireAdmin` seulement. Contrôle et jeux : la question telle qu'elle a été posée ; ailleurs, le
 * tirage est refait, et un modèle modifié depuis est annoncé.
 */
export async function replayReportWork(
	adminClient: Db,
	report: { user_id: string; created_at: string },
	work: WorkInProgress,
	service?: Db
): Promise<Replay> {
	const { source } = work;
	const stored = source
		? await readStored(service ?? createServiceRoleClient(), source, report.user_id)
		: null;

	let instance = stored?.instance ?? null;
	let warning: string | null = null;
	if (!instance) {
		const templateId = stored?.templateId ?? work.id;
		const seed = stored?.seed ?? work.seed;
		if (!templateId || seed === undefined) {
			return {
				ok: false,
				message: source
					? 'La partie a été effacée : cette question ne peut plus être retrouvée.'
					: 'Le signalement ne donne pas le tirage de cette question.'
			};
		}
		const redone = await regenerate(adminClient, { templateId, seed, asChoice: work.asChoice });
		if (!redone) {
			return { ok: false, message: 'Le modèle a été supprimé, ou ne se génère plus.' };
		}
		instance = redone.instance;
		if (redone.updatedAt && Date.parse(redone.updatedAt) > Date.parse(report.created_at)) {
			warning = 'Le modèle a été modifié depuis ce signalement : la question peut être différente.';
		}
	}

	let values = work.values ?? work.answer ?? null;
	// Modèle caché, question en cours : les choix cochés sont des positions affichées
	if (values && source && !work.correction) {
		const converted = toOriginalChoiceValues(instance, values);
		values = 'error' in converted ? null : converted.values;
	}
	return { ok: true, instance, values, warning };
}
