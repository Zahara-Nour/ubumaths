/**
 * Mathemo Game - Server Load
 * ===========================
 * Loads the user's game stats, VIP cards, and gidouilles from the database.
 * Determines if the user can earn rewards (must be a student).
 * Les mots à deviner viennent du dictionnaire en base (ADR 0022).
 */

import type { PageServerLoad } from './$types';
import type { StudentVipCards } from '#lib/types/vip-card.ts';
import { countAvailableConsumableUses } from '#lib/utils/vip-cards.ts';
import { error } from '@sveltejs/kit';
import { isDictionaryEditor, loadDictionary } from '#lib/server/dictionary/load.ts';
import { playableTerms } from './dictionary-words';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(public)/games/mathemo/+page.server');

const LETTER_CARD_IDS = ['mathemo-letter'];
const UNDO_CARD_IDS = ['mathemo-undo'];
const VOWELS_CARD_IDS = ['mathemo-vowels'];
const MULTIPLIER_CARD_IDS = ['mathemo-multiplier'];

export const load: PageServerLoad = async ({ locals }) => {
	const { user, profile, supabase } = locals;

	let words;
	try {
		words = playableTerms(await loadDictionary(supabase, { fresh: isDictionaryEditor(locals) }));
	} catch (cause) {
		logger.error('[mathémo] dictionnaire illisible', cause);
		throw error(503, 'Mathémo est momentanément indisponible.');
	}

	const defaults = {
		words,
		canSaveScore: false,
		gamesPlayed: 0,
		gamesWon: 0,
		vipCards: null as StudentVipCards | null,
		letterCardsAvailable: 0,
		undoCardsAvailable: 0,
		vowelsCardsAvailable: 0,
		multiplierCardsAvailable: 0,
		gidouilles: 0
	};

	if (!user || !profile) return defaults;

	const canSaveScore = profile.role === 'student';
	if (!canSaveScore) return defaults;

	const [scoreResult, profileResult] = await Promise.all([
		supabase
			.from('mathemo_scores')
			.select('games_played, games_won')
			.eq('user_id', user.id)
			.maybeSingle(),
		supabase.from('profiles').select('vip_cards, gidouilles').eq('id', user.id).single()
	]);

	const vipCards = (profileResult.data?.vip_cards as StudentVipCards | undefined) ?? {};
	const gidouilles = (profileResult.data?.gidouilles as number) ?? 0;

	return {
		words,
		canSaveScore,
		gamesPlayed: scoreResult.data?.games_played ?? 0,
		gamesWon: scoreResult.data?.games_won ?? 0,
		vipCards,
		letterCardsAvailable: countAvailableConsumableUses(vipCards, LETTER_CARD_IDS),
		undoCardsAvailable: countAvailableConsumableUses(vipCards, UNDO_CARD_IDS),
		vowelsCardsAvailable: countAvailableConsumableUses(vipCards, VOWELS_CARD_IDS),
		multiplierCardsAvailable: countAvailableConsumableUses(vipCards, MULTIPLIER_CARD_IDS),
		gidouilles
	};
};
