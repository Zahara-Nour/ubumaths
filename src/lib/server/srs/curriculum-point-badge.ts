/**
 * Calcul du badge FSRS agrégé pour un point du programme.
 *
 * Le badge dérive des états FSRS (`srs_card_stats`) des templates tagués sur
 * un `curriculum_point`. Règle d'agrégation par priorité décroissante :
 *
 *   1. 🆘 a_remedier        — ≥ 1 template due ET state = 'relearning' (échec)
 *   2. 🔁 a_renforcer       — ≥ 1 template due ET state ∈ {learning, review}
 *   3. ⏳ en_apprentissage  — ≥ 1 template avec state = 'new' OU (pas due
 *                              ET state ∈ {learning, relearning})
 *   4. ✅ acquise_en_memoire — ≥ 1 template pas due ET state = 'review'
 *   5. ◯ non_commencee      — aucun template avec srs_card_stats
 *
 * Cas particulier `state='new'` : un template jamais reviewed est classé
 * `en_apprentissage` quel que soit `nextReview` (le `state='new'` arrive
 * avant la 1ère review, sa date next_review n'a pas de sens). Cf. `templateToBadge`.
 *
 * Cf. `docs/archive/wip/srs-fsrs-spec-tdd.md` §5 + `docs/systeme/srs.md` §5.1.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { fetchInChunks } from '#lib/server/utils/chunked-in.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/srs/curriculum-point-badge');

type SB = SupabaseClient<Database>;

/** Points par appel de `my_point_badges` : sous le plafond `max_rows` de PostgREST. */
export const RPC_MAX_POINTS = 1000;

export type CurriculumPointBadge =
	'a_remedier' | 'a_renforcer' | 'acquise_en_memoire' | 'en_apprentissage' | 'non_commencee';

type CardState = 'new' | 'learning' | 'review' | 'relearning';

interface FsrsStateRow {
	card_reference_id: string;
	state: CardState;
	next_review: string;
}

/**
 * Badges FSRS de l'élève CONNECTÉ pour une liste de point_ids.
 *
 * Retourne une Map point_id → badge. Les points sans aucun template tagué
 * (ou sans carte de l'élève sur leurs templates) reçoivent `non_commencee`.
 *
 * Une seule demande à la base : `my_point_badges` (chantier `badges-legers`, Q2)
 * applique la règle de `templateToBadge` + `worstBadge` aux cartes de
 * `auth.uid()`, avec les droits de l'élève. Elle tourne à chaque retour à
 * l'accueil (tuile « Ma progression ») et dans la Chatterie : avant elle, 10 à
 * 30 paquets par appel faisaient tomber la base quand une classe revenait d'une
 * course. Copie SQL de la règle prouvée identique par
 * `tests/integration/badges-en-une-demande.test.ts`.
 *
 * Pas d'identifiant d'élève : la fonction ne lit que les cartes de l'élève
 * connecté au client `supabase` (la vue du prof, pour un autre élève, ne passe
 * pas ici).
 *
 * Lecture en échec : par défaut, `non_commencee` partout (la page reste
 * affichée). `onError: 'throw'` lève à la place : la Chatterie l'exige, une
 * panne y effacerait toutes les siestes en silence.
 */
export async function computePointBadges(
	supabase: SB,
	pointIds: string[],
	options: { onError?: 'neutral' | 'throw' } = {}
): Promise<Map<string, CurriculumPointBadge>> {
	const result = new Map<string, CurriculumPointBadge>();
	if (pointIds.length === 0) return result;

	// Au plus une ligne par point demandé : des paquets de RPC_MAX_POINTS points ne
	// sont jamais tronqués par PostgREST (`max_rows` = 1 000, en silence). Un seul
	// paquet dans les cas réels (300 points pour la tuile d'une 2de).
	const batches: string[][] = [];
	for (let i = 0; i < pointIds.length; i += RPC_MAX_POINTS) {
		batches.push(pointIds.slice(i, i + RPC_MAX_POINTS));
	}
	const results = await Promise.all(
		batches.map((batch) => supabase.rpc('my_point_badges', { p_point_ids: batch }))
	);
	const error = results.find((r) => r.error)?.error;

	if (error) {
		if (options.onError === 'throw') throw new Error(`Badges illisibles : ${error.message}`);
		logger.error('[curriculum-point-badge] badges illisibles :', error);
		for (const id of pointIds) result.set(id, 'non_commencee');
		return result;
	}

	for (const id of pointIds) result.set(id, 'non_commencee');
	for (const row of results.flatMap((r) => r.data ?? [])) {
		if (isBadge(row.badge)) result.set(row.point_id, row.badge);
	}
	return result;
}

/**
 * Badges FSRS d'un AUTRE élève que l'utilisateur connecté : la vue du professeur
 * (`readMathouCollection`). Pour l'élève connecté, `computePointBadges` (une
 * seule demande) ; ici, l'ancien calcul en paquets, sous la RLS du client passé
 * (le prof lit les cartes de ses élèves), inchangé (chantier `badges-legers`).
 *
 * Retourne une Map point_id → badge. Les points sans aucun template tagué
 * (ou sans srs_card_stats sur leurs templates) reçoivent `non_commencee`.
 *
 * Les deux listes `.in()` sont découpées en lots (cf. `IN_CHUNK_SIZE`) : cette
 * fonction tourne sur le tableau de bord depuis la fusion « Ma progression »,
 * donc sur la première page que voit chaque élève après connexion.
 *
 * Lecture en échec : par défaut, `non_commencee` partout (la page reste
 * affichée). `onError: 'throw'` lève à la place : la Chatterie l'exige, une
 * panne y effacerait toutes les siestes en silence.
 */
export async function computeStudentPointBadges(
	supabase: SB,
	studentId: string,
	pointIds: string[],
	options: { onError?: 'neutral' | 'throw' } = {}
): Promise<Map<string, CurriculumPointBadge>> {
	const result = new Map<string, CurriculumPointBadge>();
	if (pointIds.length === 0) return result;

	// 1. Mapping point → templates (M2M), par lots d'URL raisonnables. Modèles
	// publiés seulement : l'élève ne lit que leurs liens (`my_point_badges`, sous
	// sa RLS, 20261219060937) ; le prof, qui lit aussi ceux des brouillons, doit
	// voir le même badge que lui (lot rls-lecture, David le 2026-12-19).
	const { data: tagMappings, error: tagErr } = await fetchInChunks(pointIds, (batch) =>
		supabase
			.from('question_template_points')
			.select('point_id, template_id, question_templates!inner(status)')
			.eq('question_templates.status', 'published')
			.in('point_id', batch)
	);

	if (tagErr) {
		if (options.onError === 'throw') throw new Error(`Tags illisibles : ${tagErr.message}`);
		logger.error('[curriculum-point-badge] tag lookup failed:', tagErr);
		for (const id of pointIds) result.set(id, 'non_commencee');
		return result;
	}

	const tagsByPoint = new Map<string, string[]>();
	for (const row of tagMappings ?? []) {
		const list = tagsByPoint.get(row.point_id) ?? [];
		list.push(row.template_id);
		tagsByPoint.set(row.point_id, list);
	}

	// 2. États FSRS pour tous les templates concernés
	const allTemplateIds = [...new Set((tagMappings ?? []).map((r) => r.template_id))];

	if (allTemplateIds.length === 0) {
		for (const id of pointIds) result.set(id, 'non_commencee');
		return result;
	}

	// Même découpage ici : un point peut être tagué sur de nombreux templates,
	// donc cette liste a exactement le même défaut d'URL que la précédente.
	const { data: fsrsRows, error: fsrsErr } = await fetchInChunks(allTemplateIds, (batch) =>
		supabase
			.from('srs_card_stats')
			.select('card_reference_id, state, next_review')
			.eq('user_id', studentId)
			.eq('card_reference_type', 'template')
			.in('card_reference_id', batch)
	);

	if (fsrsErr) {
		if (options.onError === 'throw') {
			throw new Error(`Cartes de révision illisibles : ${fsrsErr.message}`);
		}
		logger.error('[curriculum-point-badge] fsrs lookup failed:', fsrsErr);
		for (const id of pointIds) result.set(id, 'non_commencee');
		return result;
	}

	const stateByTemplate = new Map<string, FsrsStateRow>();
	for (const row of (fsrsRows ?? []) as FsrsStateRow[]) {
		stateByTemplate.set(row.card_reference_id, row);
	}

	// 3. Agrégation par point
	const now = Date.now();
	for (const pointId of pointIds) {
		const templateIds = tagsByPoint.get(pointId) ?? [];
		const states = templateIds
			.map((tid) => stateByTemplate.get(tid))
			.filter((s): s is FsrsStateRow => Boolean(s));

		result.set(pointId, aggregateBadge(states, now));
	}

	return result;
}

function isBadge(value: string): value is CurriculumPointBadge {
	return Object.hasOwn(BADGE_PRIORITY, value);
}

/**
 * Calcule le badge d'un SEUL template depuis son état FSRS.
 *
 * Source de vérité unique de la règle de mapping (state, nextReview) → badge,
 * utilisée à la fois par :
 *   - le calcul de section dans la page deck Programme (per-template)
 *   - l'agrégation montante par point du programme dans la page objectifs
 *
 * Convention `state='new'` : la carte n'a jamais été reviewed (cas exotique
 * où une carte a été créée mais aucun skill_attempt ne lui correspond encore).
 * On la classe en `en_apprentissage` quel que soit `nextReview` — "à remédier"
 * implique un échec, "non commencée" implique l'absence de carte.
 */
export function templateToBadge(
	state: CardState,
	nextReview: string | null,
	nowMs: number
): CurriculumPointBadge {
	if (state === 'new') return 'en_apprentissage';
	if (!nextReview) return 'en_apprentissage';

	const nextReviewMs = new Date(nextReview).getTime();
	const isDue = nextReviewMs <= nowMs;
	const isReviewState = state === 'review';

	// « À remédier » suppose un échec : seul `relearning` en vient ; `learning`
	// (réussie une fois) due se renforce (chantier `fsrs`, Q6)
	if (isDue && state === 'relearning') return 'a_remedier';
	if (isDue) return 'a_renforcer';
	if (!isDue && isReviewState) return 'acquise_en_memoire';
	return 'en_apprentissage';
}

/**
 * Ordre de priorité descendant des badges. Source unique de vérité utilisée
 * par `worstBadge()`, `aggregateBadge()` et les consumers UI qui veulent
 * trier ou comparer 2 badges.
 *
 * Plus la valeur est élevée, plus le badge est prioritaire dans l'agrégation
 * (un `a_remedier` parmi plusieurs templates l'emporte sur tout le reste).
 */
export const BADGE_PRIORITY: Record<CurriculumPointBadge, number> = {
	a_remedier: 5,
	a_renforcer: 4,
	en_apprentissage: 3,
	acquise_en_memoire: 2,
	non_commencee: 1
};

/**
 * Retourne le badge de priorité la plus élevée parmi une liste.
 * Exporté pour usage côté UI (agrégation par objectif/groupe).
 */
export function worstBadge(badges: CurriculumPointBadge[]): CurriculumPointBadge {
	if (badges.length === 0) return 'non_commencee';
	return badges.reduce((acc, b) => (BADGE_PRIORITY[b] > BADGE_PRIORITY[acc] ? b : acc));
}

/**
 * Agrège une liste d'états FSRS en badge unique selon les règles de priorité.
 *
 * Délègue à `templateToBadge` puis `worstBadge` — source unique de vérité.
 */
export function aggregateBadge(states: FsrsStateRow[], nowMs: number): CurriculumPointBadge {
	const badges = states.map((s) => templateToBadge(s.state, s.next_review, nowMs));
	return worstBadge(badges);
}

/**
 * Libellé court pour affichage UI.
 */
export const BADGE_LABEL: Record<CurriculumPointBadge, string> = {
	a_remedier: 'À remédier',
	a_renforcer: 'À renforcer',
	acquise_en_memoire: 'Acquise',
	en_apprentissage: 'En apprentissage',
	non_commencee: 'Non commencée'
};

/**
 * Visuel emoji court pour badge inline.
 */
export const BADGE_VISUAL: Record<CurriculumPointBadge, string> = {
	a_remedier: '🆘',
	a_renforcer: '🔁',
	acquise_en_memoire: '✅',
	en_apprentissage: '⏳',
	non_commencee: '◯'
};
