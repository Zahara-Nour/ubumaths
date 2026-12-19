/**
 * SRS Review API - Due Cards
 *
 * GET /api/srs/review/due?deck_id=X[&states=relearning][&all=true][&mode=qcm]
 *
 * `mode=qcm` (chantier `revision-qcm`) : chaque question tirée en QCM quand elle
 * le peut (`generateSRSInstance`, `asChoice`), sinon en saisie.
 *
 * Refonte 2026-06-10 (Phase 3) : ajout du filtre `states` pour permettre
 * aux sections du deck Programme de lancer une session ciblée
 * (À remédier = states=relearning ; À renforcer = states=learning,review).
 */

import type { RequestHandler } from './$types';
import type { CardState, DueCardsResponse, DueReviewCard } from '#lib/srs/types.ts';
import { generateSRSInstance } from '#lib/srs/generator.ts';
import { dueCardsQuerySchema } from '#lib/server/validation/srs.ts';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { asCardState } from '#lib/srs/types.ts';
import { templateMarkdown } from '#lib/ubumark/types/template.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/srs/review/due/+server');

/**
 * GET /api/srs/review/due?deck_id=X
 *
 * Get cards due for review in a specific deck.
 * For template cards, generates a new instance with random seed.
 * For custom cards, returns stored content.
 *
 * Query params:
 * - deck_id (required): Deck ID
 *
 * @returns `DueCardsResponse` (cartes plates `DueReviewCard`)
 */
export const GET: RequestHandler = async ({ url, locals }) => {
	const { user } = await requireAuth(locals);
	const supabase = locals.supabase;

	// ✅ SECURITY: Validate query parameters with Zod (states inclus)
	const queryRaw = {
		deck_id: url.searchParams.get('deck_id'),
		states: url.searchParams.get('states') ?? undefined,
		all: url.searchParams.get('all') ?? undefined,
		mode: url.searchParams.get('mode') ?? undefined
	};
	const validation = dueCardsQuerySchema.safeParse(queryRaw);

	if (!validation.success) {
		return Response.json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	const { deck_id: deckId, states, all: revisionForcee, mode: asChoice } = validation.data;

	// `states` est déjà parsé+validé par Zod (undefined si pas de filtre valide)
	const allowedStates: Set<CardState> | null = states ? new Set(states as CardState[]) : null;

	try {
		// Verify user owns deck
		const { data: deck, error: deckError } = await supabase
			.from('srs_decks')
			.select('id')
			.eq('id', deckId)
			.eq('owner_id', user.id)
			.single();

		if (deckError || !deck) {
			return Response.json({ error: 'Deck introuvable ou accès refusé' }, { status: 404 });
		}

		// Get due cards using helper function
		logger.info(`[SRS] Fetching due cards for user ${user.id}, deck ${deckId}`);
		// `p_all` ignore l'échéance : la veille d'un contrôle, l'élève veut tout
		// repasser, pas seulement ce que l'algorithme juge dû. Le deck lui
		// appartient — vérifié juste au-dessus — donc ce drapeau n'ouvre l'accès
		// à rien de nouveau, il élargit seulement la sélection de SES cartes.
		const { data: dueCards, error: dueCardsError } = await supabase.rpc('get_due_cards_for_deck', {
			p_user_id: user.id,
			p_deck_id: deckId,
			p_all: revisionForcee
		});

		if (dueCardsError) {
			logger.error('Error fetching due cards:', dueCardsError);
			return Response.json(
				{ error: 'Impossible de charger les cartes à réviser' },
				{ status: 500 }
			);
		}

		logger.info(`[SRS] RPC returned ${dueCards?.length || 0} due cards`);

		if (!dueCards || dueCards.length === 0) {
			logger.info('[SRS] No due cards found - returning empty array');
			return Response.json({ cards: [] });
		}

		// `get_due_cards_for_deck` ne renvoie que
		// (card_id, template_id, card_type, difficulty, stability, state, next_review) :
		// ni `total_reviews`, ni `last_review`. Le code les lisait tout de même sur
		// la ligne du RPC, et l'élève voyait donc des statistiques `undefined`.
		//
		// Ces deux champs vivent dans `srs_card_stats`, indexée par utilisateur et
		// par carte. Une seule requête groupée suffit.
		const { data: statsCartes, error: statsCartesError } = await supabase
			.from('srs_card_stats')
			.select('card_reference_id, total_reviews, last_review')
			.eq('user_id', user.id)
			.in(
				'card_reference_id',
				dueCards.map((c) => c.card_id)
			);

		// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
		// laisse une trace.
		if (statsCartesError) {
			logger.error('Enrichissement illisible :', statsCartesError);
		}

		const statsByCard = new Map(
			(statsCartes ?? []).map((s) => [
				s.card_reference_id,
				{ totalReviews: s.total_reviews, lastReview: s.last_review }
			])
		);

		// Process each card to prepare DueReviewCard objects
		const reviewCards: DueReviewCard[] = [];
		// Cartes écartées de la session : tracées (log serveur détaillé + nombre
		// rendu au client), plus jamais en silence — l'élève doit savoir que sa
		// session est incomplète.
		const skipped: { cardId: string; templateId: string | null; reason: string }[] = [];

		logger.info('[SRS] Processing due cards...');
		for (const dueCard of dueCards) {
			// Filtre states optionnel (Phase 3 — sections deck Programme)
			if (allowedStates && !allowedStates.has(dueCard.state as CardState)) {
				continue;
			}
			try {
				logger.info(`[SRS] Processing card ${dueCard.card_id}, type: ${dueCard.card_type}`);
				if (dueCard.card_type === 'template') {
					// Fetch template and generate instance
					logger.info(`[SRS] Fetching template ${dueCard.template_id}`);
					const { data: template, error: templateError } = await supabase
						.from('question_templates')
						.select('*')
						.eq('id', dueCard.template_id)
						.single();

					if (templateError || !template) {
						logger.error(
							`[SRS] Template ${dueCard.template_id} not found for card ${dueCard.card_id}:`,
							templateError
						);
						skipped.push({
							cardId: dueCard.card_id,
							templateId: dueCard.template_id,
							reason: 'modèle introuvable'
						});
						continue;
					}

					logger.info(`[SRS] Generating instance for template ${dueCard.template_id}`);
					// Generate new instance with random seed (en QCM si la séance l'est)
					const result = generateSRSInstance(toQuestionTemplate(template), { asChoice });

					if (!result.success) {
						logger.error(
							`[SRS] Failed to generate instance for template ${dueCard.template_id}:`,
							result.errors // TypeScript now knows result.errors exists when success is false
						);
						skipped.push({
							cardId: dueCard.card_id,
							templateId: dueCard.template_id,
							reason: result.errors.join('; ')
						});
						continue;
					}

					reviewCards.push({
						cardId: dueCard.card_id,
						cardType: 'template',
						templateId: dueCard.template_id,
						instance: result.instance,
						notionId: template.classification_node_id,
						stats: {
							state: asCardState(dueCard.state),
							difficulty: dueCard.difficulty,
							stability: dueCard.stability,
							totalReviews: statsByCard.get(dueCard.card_id)?.totalReviews ?? 0,
							lastReview: statsByCard.get(dueCard.card_id)?.lastReview ?? null,
							nextReview: dueCard.next_review
						}
					});
					logger.info(`[SRS] ✓ Template card added to review session`);
				} else {
					// Custom card - fetch from srs_cards to get content
					const { data: customCard, error: customCardError } = await supabase
						.from('srs_cards')
						.select('front_content, back_content')
						.eq('id', dueCard.card_id)
						.single();

					if (customCardError || !customCard) {
						logger.error(`Custom card ${dueCard.card_id} not found`);
						continue;
					}

					// Custom card - use stored content
					reviewCards.push({
						cardId: dueCard.card_id,
						cardType: 'custom',
						// `front_content` / `back_content` sont nullables en base ; le type
						// métier est une chaîne marquée. Une carte sans contenu devient vide.
						frontContent: templateMarkdown(customCard.front_content ?? ''),
						backContent: templateMarkdown(customCard.back_content ?? ''),
						stats: {
							state: asCardState(dueCard.state),
							difficulty: dueCard.difficulty,
							stability: dueCard.stability,
							totalReviews: statsByCard.get(dueCard.card_id)?.totalReviews ?? 0,
							lastReview: statsByCard.get(dueCard.card_id)?.lastReview ?? null,
							nextReview: dueCard.next_review
						}
					});
				}
			} catch (error) {
				logger.error(`Error processing card ${dueCard.card_id}:`, error);
				// Carte écartée, tracée ; les autres continuent
				skipped.push({
					cardId: dueCard.card_id,
					templateId: dueCard.template_id ?? null,
					reason: error instanceof Error ? error.message : String(error)
				});
				continue;
			}
		}

		logger.info(`[SRS] Returning ${reviewCards.length} review cards to client`);
		if (skipped.length > 0) {
			logger.error(`[SRS] ${skipped.length} carte(s) écartée(s) de la session :`, skipped);
		}
		// Au client : le seul NOMBRE de cartes écartées (le détail reste dans les logs)
		return Response.json({
			cards: reviewCards,
			skipped: skipped.length
		} satisfies DueCardsResponse);
	} catch (error) {
		logger.error('Unexpected error in GET /api/srs/review/due:', error);
		return Response.json({ error: 'Une erreur inattendue s’est produite' }, { status: 500 });
	}
};
