/**
 * Le Polonais masqué : l'ordinateur adversaire (D2 du journal docs/archive/wip/qui-est-ce-progress.md).
 *
 * Il répond toujours juste et ne passe à la trappe que les cartes devenues impossibles. Deux
 * niveaux (D11) : le Galopin pose une question au hasard parmi celles qui coupent quelque chose ;
 * le Czar pose celle qui coupe ses cartes possibles au plus près de la moitié (au hasard entre
 * les meilleures). Quand il ne lui reste qu'une carte, il devine.
 */

import { answerQuestion, questionsOf, type Question } from './questions.ts';
import { candidates, type GameState, type PlayerIndex } from './referee.ts';

// ============================================================================
// Types
// ============================================================================

export type ComputerLevel = 'galopin' | 'czar';
export type ComputerMove = { type: 'ask'; question: Question } | { type: 'guess'; card: number };

// ============================================================================
// Fonctions
// ============================================================================

/** La réponse, toujours juste, de `me` à la question en attente sur son Polonais. */
export function computerAnswer(state: GameState, me: PlayerIndex): boolean {
	if (state.pendingQuestion === null) throw new Error('Aucune question en attente.');
	return answerQuestion(state.secrets[me], state.pendingQuestion);
}

/** Aucune question ne sépare plus les cartes possibles : en désigner une au hasard. */
function guessAmong(possible: readonly number[], rng: () => number): ComputerMove {
	return { type: 'guess', card: possible[Math.floor(rng() * possible.length)] };
}

export function computerMove(
	state: GameState,
	me: PlayerIndex,
	rng: () => number,
	level: ComputerLevel = 'czar'
): ComputerMove {
	const possible = candidates(state, me);
	const questions = questionsOf(state.pack);
	if (possible.length === 1) return { type: 'guess', card: possible[0] };

	if (level === 'galopin') {
		const cutting = questions.filter((question) => {
			const yes = possible.filter((n) => answerQuestion(n, question)).length;
			return yes > 0 && yes < possible.length;
		});
		if (cutting.length === 0) return guessAmong(possible, rng);
		return { type: 'ask', question: cutting[Math.floor(rng() * cutting.length)] };
	}

	let best: Question[] = [];
	let bestGap = Infinity;
	for (const question of questions) {
		const yes = possible.filter((n) => answerQuestion(n, question)).length;
		if (yes === 0 || yes === possible.length) continue; // ne coupe rien
		const gap = Math.abs(2 * yes - possible.length);
		if (gap < bestGap) {
			best = [question];
			bestGap = gap;
		} else if (gap === bestGap) {
			best.push(question);
		}
	}
	// Dans la plage 2-99, deux nombres distincts diffèrent toujours par un chiffre, et le tirage des
	// fractions écarte les cartes inséparables ; hors de là (sauvegarde retouchée), aucune question
	// ne les sépare peut-être : on devine.
	if (best.length === 0) return guessAmong(possible, rng);
	return { type: 'ask', question: best[Math.floor(rng() * best.length)] };
}

/** Les cartes que `me` doit encore passer à la trappe : impossibles et pas encore dedans. */
export function computerTraps(state: GameState, me: PlayerIndex): number[] {
	const possible = new Set(candidates(state, me));
	const trapped = new Set(state.trap[me].map((m) => m.card));
	return state.grid.filter((card) => !possible.has(card) && !trapped.has(card));
}
