/**
 * Le Polonais masqué : sauvegarde de la partie solo dans le navigateur (D9 du journal
 * docs/archive/wip/qui-est-ce-progress.md). Rien n'est envoyé au serveur. Une sauvegarde illisible ou
 * incohérente (version ancienne, données retouchées) est ignorée : une partie neuve démarre.
 */

import { z } from 'zod';

import type { ComputerLevel } from './computer.ts';
import { DEFAULT_PACK, isPackCard, PACK_IDS } from './packs.ts';
import { answerQuestion, questionKey, questionsOf, type Question } from './questions.ts';
import type { GameState } from './referee.ts';

// ============================================================================
// Types
// ============================================================================

export interface SoloSave {
	version: 1;
	level: ComputerLevel;
	state: GameState;
}

// ============================================================================
// Constantes
// ============================================================================

export const SOLO_STORAGE_KEY = 'polonais-masque:solo';

const MAX_EXCHANGES = 200;

const playerSchema = z.union([z.literal(0), z.literal(1)]);
/** Un numéro de carte ; qu'il soit permis dans le pack se vérifie avec la cohérence. */
const cardSchema = z.number().int().min(0).max(999);

/** Une question est lue si elle est, telle quelle, dans la liste d'un pack (le sien : cohérence). */
function isListedQuestion(value: unknown): value is Question {
	const json = JSON.stringify(value);
	return PACK_IDS.some((pack) =>
		questionsOf(pack).some((question) => JSON.stringify(question) === json)
	);
}

const questionSchema = z.custom<Question>(isListedQuestion);

const trapMarkSchema = z.object({
	card: cardSchema,
	afterExchange: z.number().int().min(0).max(MAX_EXCHANGES).nullable()
});

const stateSchema = z.object({
	// une sauvegarde d'avant les packs est une partie des entiers de 2 à 99
	pack: z.enum(PACK_IDS).default(DEFAULT_PACK),
	grid: z.array(cardSchema).min(2).max(100),
	secrets: z.tuple([cardSchema, cardSchema]),
	turn: playerSchema,
	phase: z.enum(['asking', 'answering', 'trapping', 'finished']),
	pendingQuestion: questionSchema.nullable(),
	exchanges: z
		.array(
			z.object({
				asker: playerSchema,
				question: questionSchema,
				given: z.boolean(),
				truth: z.boolean()
			})
		)
		.max(MAX_EXCHANGES),
	trap: z.tuple([z.array(trapMarkSchema).max(100), z.array(trapMarkSchema).max(100)]),
	outcome: z.object({ winner: playerSchema, reason: z.enum(['found', 'wrong_guess']) }).nullable()
});

const saveSchema = z.object({
	version: z.literal(1),
	level: z.enum(['galopin', 'czar']),
	state: stateSchema
});

// ============================================================================
// Fonctions
// ============================================================================

/**
 * Une partie solo ne s'enregistre que dans certains états : l'ordinateur (joueur 1) répond et
 * passe ses cartes à la trappe sans attendre, donc l'élève (joueur 0) n'attend jamais de réponse,
 * et seul l'élève peut être en phase de trappe. Tout autre état laisserait l'écran sans action.
 */
function isSoloPhase(state: GameState): boolean {
	switch (state.phase) {
		case 'asking':
			return state.pendingQuestion === null && state.outcome === null;
		case 'answering':
			return state.turn === 1 && state.pendingQuestion !== null && state.outcome === null;
		case 'trapping':
			return (
				state.turn === 0 &&
				state.pendingQuestion === null &&
				state.outcome === null &&
				state.exchanges.at(-1)?.asker === 0
			);
		case 'finished':
			return state.pendingQuestion === null && state.outcome !== null;
	}
}

/** Les cartes et les questions sont celles du pack de la partie (D5, D29). */
function fitsPack(state: GameState): boolean {
	const keys = new Set(questionsOf(state.pack).map(questionKey));
	const questions = [
		...(state.pendingQuestion === null ? [] : [state.pendingQuestion]),
		...state.exchanges.map((e) => e.question)
	];
	const cards = [...state.grid, ...state.secrets, ...state.trap.flat().map((m) => m.card)];
	return (
		questions.every((q) => keys.has(questionKey(q))) &&
		cards.every((card) => isPackCard(state.pack, card))
	);
}

function isCoherent(state: GameState): boolean {
	if (!fitsPack(state)) return false;
	const grid = new Set(state.grid);
	const [a, b] = state.secrets;
	if (grid.size !== state.grid.length || !grid.has(a) || !grid.has(b) || a === b) return false;
	if (!isSoloPhase(state)) return false;
	// la vraie réponse est celle du Polonais de celui qui répond
	const truthful = state.exchanges.every(
		(e) => e.truth === answerQuestion(state.secrets[e.asker === 0 ? 1 : 0], e.question)
	);
	if (!truthful) return false;
	return state.trap.every(
		(marks) =>
			new Set(marks.map((m) => m.card)).size === marks.length &&
			marks.every(
				(m) =>
					grid.has(m.card) && (m.afterExchange === null || m.afterExchange < state.exchanges.length)
			)
	);
}

export function serializeSoloSave(save: SoloSave): string {
	return JSON.stringify(save);
}

export function parseSoloSave(raw: string | null): SoloSave | null {
	if (raw === null) return null;
	let json: unknown;
	try {
		json = JSON.parse(raw);
	} catch {
		return null;
	}
	const parsed = saveSchema.safeParse(json);
	if (!parsed.success || !isCoherent(parsed.data.state)) return null;
	return parsed.data;
}
