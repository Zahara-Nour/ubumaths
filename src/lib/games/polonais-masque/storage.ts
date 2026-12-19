/**
 * Le Polonais masqué : sauvegarde de la partie solo dans le navigateur (D9 du journal
 * docs/wip/qui-est-ce-progress.md). Rien n'est envoyé au serveur. Une sauvegarde illisible ou
 * incohérente (version ancienne, données retouchées) est ignorée : une partie neuve démarre.
 */

import { z } from 'zod';

import type { ComputerLevel } from './computer.ts';
import { QUESTIONS_2_99, type Question } from './questions.ts';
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
const cardSchema = z.number().int().min(0).max(1000);

/** Une question n'est lue que si elle est, telle quelle, dans la liste du pack (D5). */
function isListedQuestion(value: unknown): value is Question {
	const json = JSON.stringify(value);
	return QUESTIONS_2_99.some((question) => JSON.stringify(question) === json);
}

const questionSchema = z.custom<Question>(isListedQuestion);

const trapMarkSchema = z.object({
	card: cardSchema,
	afterExchange: z.number().int().min(0).max(MAX_EXCHANGES).nullable()
});

const stateSchema = z.object({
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

function isCoherent(state: GameState): boolean {
	const grid = new Set(state.grid);
	const [a, b] = state.secrets;
	if (grid.size !== state.grid.length || !grid.has(a) || !grid.has(b) || a === b) return false;
	if ((state.phase === 'answering') !== (state.pendingQuestion !== null)) return false;
	if ((state.phase === 'finished') !== (state.outcome !== null)) return false;
	return state.trap.every((marks) =>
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
