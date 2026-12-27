/**
 * Anti-fraud SRS runner — orchestrateur du job de détection.
 *
 * Cf. spec TDD : docs/archive/wip/srs-anti-fraud-spec-tdd.md §B7..B8
 *
 * Flux :
 *   1. Vérifie app_config.anti_fraud_enabled. Exit early si false.
 *   2. Liste les (élève × point du programme) avec ≥ N reviews SRS sur 7j.
 *   3. Pour chaque paire :
 *      - Load reviews depuis srs_card_stats.review_history.
 *      - Load skill_attempts (srs vs auto) pour srs_vs_quiz_gap.
 *      - Applique 5 détecteurs + composite.
 *      - Skip si flag identique non-résolu < 7j (dédoublonnage).
 *      - INSERT flag(s).
 *
 * ⚠️ EN ATTENTE — NE PAS RALLUMER SANS CORRIGER (état au 2026-09-05)
 * ------------------------------------------------------------------
 * `app_config.anti_fraud_enabled` vaut `false` en production, et ce module ne
 * fonctionnerait PAS s'il était réactivé tel quel : `loadPairs()` interroge
 * `question_template_points.skill_id` et un embed `skills(family)`, or la
 * colonne a été renommée `point_id` et la table `skills` supprimée par la
 * migration `20260829100000_refonte_referentiel_fusion.sql`.
 *
 * Ce que la correction demande, le jour où on le rallume :
 *
 *   1. `select('template_id, point_id')` — sans embed.
 *   2. SUPPRIMER le filtre `family === 'knowledge'`. Il servait à choisir entre
 *      les DEUX arbres d'alors (famille A « savoirs » via
 *      `question_template_skills`, famille B « observables »). La fusion a
 *      supprimé cette dualité : `question_template_skills` n'existe plus, il ne
 *      reste qu'une seule table de tagging. Le filtre est donc sans objet, et
 *      le retirer est la traduction fidèle de la fusion — pas une perte de
 *      précision. Ne PAS le remplacer par `regime_acquisition` : ce champ
 *      répond à « comment on mesure la maîtrise », pas à « de quel arbre vient
 *      ce point » (cf. docs/archive/wip/refonte-referentiel-progress.md §5a).
 *   3. Le regroupement devient (élève × point de programme).
 *
 * Pourquoi ce n'est pas fait tout de suite : `detectSrsVsQuizGap` exige ≥ 10
 * tentatives SRS ET ≥ 10 tentatives quiz par paire sur 7 jours. La banque de
 * questions compte 2 templates, tous deux en brouillon — la condition ne peut
 * pas être remplie. Réparer maintenant produirait du code juste qui ne
 * détecterait jamais rien. À reprendre quand l'usage réel existe.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ReviewEntry, AttemptEntry, JobReport, SignalResult } from './types';
import {
	composeSignals,
	detectBurst,
	detectFastTimeSpent,
	detectHighEasyRatio,
	detectNoAgain,
	detectSrsVsQuizGap
} from './detectors';
import type { RunJobOptions } from '#lib/server/validation/anti-fraud.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/anti-fraud/runner');

const DEFAULT_WINDOW_DAYS = 7;
const DEDUPE_WINDOW_DAYS = 7;

type SBClient = SupabaseClient<Database>;

/**
 * Lit le feature flag `anti_fraud_enabled` via `app_config`.
 * Retourne false si table/row absente (fail-safe).
 */
async function isAntiFraudEnabled(supabase: SBClient): Promise<boolean> {
	const { data, error } = await supabase
		.from('app_config')
		.select('value')
		.eq('key', 'anti_fraud_enabled')
		.maybeSingle();

	if (error || !data) return false;
	return data.value?.toLowerCase() === 'true';
}

/**
 * Liste les paires (student_id, capacity_point_id) ayant des reviews SRS sur la fenêtre.
 * Implémentation : lecture batchée des `srs_card_stats` + tagging templates.
 */
async function listScanPairs(
	supabase: SBClient,
	windowStart: Date,
	studentFilter?: string
): Promise<Map<string, Map<string, ReviewEntry[]>>> {
	// 1. Tous les srs_card_stats avec review_history non-vide pour des templates tagués.
	let statsQuery = supabase
		.from('srs_card_stats')
		.select('user_id, card_reference_id, review_history')
		.eq('card_reference_type', 'template');

	if (studentFilter) {
		statsQuery = statsQuery.eq('user_id', studentFilter);
	}

	const { data: statsRows, error: statsErr } = await statsQuery;
	if (statsErr) throw new Error(`Failed to load srs_card_stats: ${statsErr.message}`);

	type StatRow = {
		user_id: string;
		card_reference_id: string;
		review_history: ReviewEntry[] | null;
	};

	// 2. Tous les tags template → point du programme.
	const templateIds = [
		...new Set(((statsRows ?? []) as unknown as StatRow[]).map((r) => r.card_reference_id))
	];
	if (templateIds.length === 0) return new Map();

	// ⚠️ Requête périmée — cf. l'avertissement en tête de module. `skill_id` est
	// devenu `point_id` et la table `skills` n'existe plus depuis la migration
	// 20260829100000. Laissée en l'état parce que le module est éteint et que le
	// réparer n'aurait aucun effet tant que la banque de questions est vide.
	const { data: tagRows, error: tagErr } = await supabase
		.from('question_template_points')
		.select('template_id, skill_id, skills!inner(family)')
		.in('template_id', templateIds);

	if (tagErr) throw new Error(`Failed to load question_template_points: ${tagErr.message}`);

	type TagRow = {
		template_id: string;
		skill_id: string;
		skills: { family: string } | null;
	};

	// Map template_id → liste de capacity_point_id (points du programme).
	const templateToSkills = new Map<string, string[]>();
	for (const tag of (tagRows ?? []) as unknown as TagRow[]) {
		if (tag.skills?.family !== 'knowledge') continue;
		const arr = templateToSkills.get(tag.template_id) ?? [];
		arr.push(tag.skill_id);
		templateToSkills.set(tag.template_id, arr);
	}

	// 3. Construction des paires : Map<student_id, Map<point_id, ReviewEntry[]>>.
	const pairs = new Map<string, Map<string, ReviewEntry[]>>();
	const cutoffMs = windowStart.getTime();

	for (const row of (statsRows ?? []) as unknown as StatRow[]) {
		const history = Array.isArray(row.review_history) ? row.review_history : [];
		const filtered = history.filter((h) => {
			if (!h?.date) return false;
			return new Date(h.date).getTime() >= cutoffMs;
		});
		if (filtered.length === 0) continue;

		const skills = templateToSkills.get(row.card_reference_id);
		if (!skills) continue;

		for (const skillId of skills) {
			let studentMap = pairs.get(row.user_id);
			if (!studentMap) {
				studentMap = new Map();
				pairs.set(row.user_id, studentMap);
			}
			const existing = studentMap.get(skillId) ?? [];
			studentMap.set(skillId, [...existing, ...filtered]);
		}
	}

	return pairs;
}

/**
 * Load skill_attempts SRS vs Monde 1 pour une paire (élève, point du programme).
 *
 * ⚠️ À la remise en service du module : exclure les cartes de cours
 * (`question_templates.type = 'course_card'`), ici ET dans `listScanPairs`
 * (leurs fiches FSRS portent des auto-évaluations). Décision A1 de David,
 * 2026-09-28 : une carte de cours ne compte dans aucun indicateur.
 */
async function loadAttempts(
	supabase: SBClient,
	studentId: string,
	pointId: string,
	windowStart: Date
): Promise<{ srs: AttemptEntry[]; quiz: AttemptEntry[] }> {
	// Templates tagués avec ce point du programme.
	const { data: tagRows, error: tagRowsError } = await supabase
		.from('question_template_points')
		.select('template_id')
		.eq('point_id', pointId);

	// Un détecteur qui ne voit rien conclut « rien à signaler ». Une panne de
	// lecture produisait exactement ce verdict, sans jamais le distinguer d'une
	// absence réelle de tentative suspecte.
	if (tagRowsError) {
		logger.error('[anti-fraude] Étiquetage illisible :', tagRowsError);
		throw new Error(tagRowsError.message);
	}

	const templateIds = [...new Set((tagRows ?? []).map((t) => t.template_id))];
	if (templateIds.length === 0) return { srs: [], quiz: [] };

	const { data: attempts, error: attemptsError } = await supabase
		.from('skill_attempts')
		.select('created_at, success, grade, source, place')
		.eq('student_id', studentId)
		.in('template_id', templateIds)
		.gte('created_at', windowStart.toISOString());

	if (attemptsError) {
		logger.error('[anti-fraude] Tentatives illisibles :', attemptsError);
		throw new Error(attemptsError.message);
	}

	const all = (attempts ?? []) as unknown as AttemptEntry[];
	return {
		// Révisions jugées par l'élève : `srs` avant l'ADR 0038, puis « déclaré » au lieu
		// `review` ; corrigées par l'application (saisie, QCM), elles sont `auto`
		srs: all.filter(
			(a) => a.source === 'srs' || (a.source === 'student_self' && a.place === 'review')
		),
		quiz: all.filter((a) => a.source === 'auto')
	};
}

/**
 * Vérifie si un flag identique non-résolu existe déjà dans la fenêtre dédoublonnage.
 */
async function hasRecentFlag(
	supabase: SBClient,
	studentId: string,
	pointId: string | null,
	flagType: string,
	now: Date
): Promise<boolean> {
	const dedupeCutoff = new Date(now.getTime() - DEDUPE_WINDOW_DAYS * 24 * 3600 * 1000);
	let q = supabase
		.from('srs_anti_fraud_flags')
		.select('id')
		.eq('student_id', studentId)
		.eq('flag_type', flagType)
		.eq('resolved', false)
		.gte('created_at', dedupeCutoff.toISOString());

	if (pointId === null) {
		q = q.is('capacity_point_id', null);
	} else {
		q = q.eq('capacity_point_id', pointId);
	}

	const { data, error } = await q.limit(1);
	if (error) {
		// En cas d'erreur, on choisit de skip (pas de double insert) plutôt que d'insérer.
		return true;
	}
	return (data ?? []).length > 0;
}

/**
 * Insert d'un flag dans srs_anti_fraud_flags.
 */
async function insertFlag(
	supabase: SBClient,
	studentId: string,
	pointId: string | null,
	signal:
		| SignalResult
		| (typeof composeSignals extends (...args: never[]) => infer R ? Exclude<R, null> : never),
	windowStart: Date,
	windowEnd: Date
): Promise<boolean> {
	const { error } = await supabase.from('srs_anti_fraud_flags').insert({
		student_id: studentId,
		capacity_point_id: pointId,
		flag_type: signal.flag_type,
		severity: signal.severity,
		score: signal.score,
		sample_size: signal.sample_size,
		window_start: windowStart.toISOString(),
		window_end: windowEnd.toISOString(),
		details: signal.details as never
	});
	return !error;
}

/**
 * Point d'entrée du runner anti-fraud.
 */
export async function runAntiFraudJob(
	supabase: SBClient,
	opts: RunJobOptions = { dry_run: false }
): Promise<JobReport> {
	const startMs = performance.now();

	const enabled = await isAntiFraudEnabled(supabase);
	if (!enabled) {
		logger.info('[anti-fraud] disabled by config — skipping');
		return {
			flags_created: 0,
			scanned_pairs: 0,
			skipped_disabled: true,
			skipped_dedupe: 0,
			duration_ms: Math.round(performance.now() - startMs)
		};
	}

	const now = new Date();
	const windowStart = opts.since
		? new Date(opts.since)
		: new Date(now.getTime() - DEFAULT_WINDOW_DAYS * 24 * 3600 * 1000);

	const pairs = await listScanPairs(supabase, windowStart, opts.student_id);

	let flagsCreated = 0;
	let scannedPairs = 0;
	let skippedDedupe = 0;

	for (const [studentId, pointMap] of pairs) {
		for (const [pointId, reviews] of pointMap) {
			scannedPairs += 1;

			const signals: SignalResult[] = [];
			const high = detectHighEasyRatio(reviews);
			const noAg = detectNoAgain(reviews);
			const fast = detectFastTimeSpent(reviews);
			const burst = detectBurst(reviews);

			if (high) signals.push(high);
			if (noAg) signals.push(noAg);
			if (fast) signals.push(fast);
			if (burst) signals.push(burst);

			// srs_vs_quiz_gap nécessite un load skill_attempts séparé.
			const { srs, quiz } = await loadAttempts(supabase, studentId, pointId, windowStart);
			const gap = detectSrsVsQuizGap(srs, quiz);
			if (gap) signals.push(gap);

			const composite = composeSignals(signals);

			const toInsert: (SignalResult | NonNullable<ReturnType<typeof composeSignals>>)[] = [
				...signals
			];
			if (composite) toInsert.push(composite);

			for (const sig of toInsert) {
				if (opts.dry_run) {
					flagsCreated += 1;
					continue;
				}
				const recent = await hasRecentFlag(supabase, studentId, pointId, sig.flag_type, now);
				if (recent) {
					skippedDedupe += 1;
					continue;
				}
				const ok = await insertFlag(supabase, studentId, pointId, sig, windowStart, now);
				if (ok) flagsCreated += 1;
			}
		}
	}

	return {
		flags_created: flagsCreated,
		scanned_pairs: scannedPairs,
		skipped_disabled: false,
		skipped_dedupe: skippedDedupe,
		duration_ms: Math.round(performance.now() - startMs)
	};
}
