/**
 * Le Polonais masqué, duel (lot 3c) : les textes que voit chaque joueur.
 * Décisions : docs/archive/wip/qui-est-ce-progress.md (D3, D12, D17, D21, D22).
 */
import { describe, expect, it } from 'vitest';
import type { DuelSummary, DuelView } from '#lib/server/polonais-masque/duel.ts';
import { figureLabel, figureQuestionFact } from './figures.ts';
import { answerQuestion } from './questions.ts';
import { fractionCard } from './fractions.ts';
import { drawGrid } from './grid.ts';
import {
	answerCorrection,
	askerCorrection,
	countdownText,
	endText,
	isMyMove,
	summaryText,
	wrongAnswersOf
} from './duel-display.ts';

const NOW = new Date('2026-12-19T15:00:00Z');

function view(overrides: Partial<DuelView> = {}): DuelView {
	return {
		kind: 'duel',
		duelId: '00000000-0000-4000-8000-000000000001',
		pack: 'entiers-2-99',
		status: 'playing',
		version: 3,
		grid: [3, 7, 10, 12],
		me: 0,
		opponentFirstName: 'Tom',
		turn: 0,
		phase: 'asking',
		pendingQuestion: null,
		exchanges: [],
		trap: [],
		mySecret: 7,
		expiresAt: null,
		deadline: null,
		end: null,
		...overrides
	};
}

function inSeconds(s: number): string {
	return new Date(NOW.getTime() + s * 1000).toISOString();
}

describe('isMyMove', () => {
	it('le questionneur joue, sauf pendant la réponse : c’est alors l’autre', () => {
		expect(isMyMove(view({ turn: 0, phase: 'asking' }))).toBe(true);
		expect(isMyMove(view({ turn: 0, phase: 'trapping' }))).toBe(true);
		expect(isMyMove(view({ turn: 0, phase: 'answering' }))).toBe(false);
		expect(isMyMove(view({ turn: 1, phase: 'answering' }))).toBe(true);
		expect(isMyMove(view({ turn: 1, phase: 'asking' }))).toBe(false);
	});

	it('jamais en attente ni en fin de partie', () => {
		expect(isMyMove(view({ status: 'waiting' }))).toBe(false);
		expect(isMyMove(view({ status: 'finished', phase: 'finished' }))).toBe(false);
	});
});

describe('countdownText (D21)', () => {
	it('rien avant la dernière minute', () => {
		expect(countdownText(view({ deadline: inSeconds(61) }), NOW)).toBeNull();
	});

	it('à moi de jouer : « Il te reste 0:45 pour jouer »', () => {
		expect(countdownText(view({ deadline: inSeconds(45) }), NOW)).toBe(
			'Il te reste 0:45 pour jouer.'
		);
	});

	it('à l’autre : « Tom a encore 0:05 pour jouer »', () => {
		expect(countdownText(view({ turn: 1, deadline: inSeconds(5) }), NOW)).toBe(
			'Tom a encore 0:05 pour jouer.'
		);
	});

	it('jamais moins de 0:00, et rien hors d’une partie en cours', () => {
		expect(countdownText(view({ deadline: inSeconds(-10) }), NOW)).toBe(
			'Il te reste 0:00 pour jouer.'
		);
		expect(countdownText(view({ status: 'finished', deadline: inSeconds(10) }), NOW)).toBeNull();
		expect(countdownText(view({ deadline: null }), NOW)).toBeNull();
	});
});

describe('endText', () => {
	function finished(winner: 0 | 1, reason: 'found' | 'wrong_guess' | 'timeout' | 'resigned') {
		return view({
			status: 'finished',
			phase: 'finished',
			end: { winner, reason, opponentSecret: 42, wrongTraps: [], reward: null }
		});
	}

	it('gagné, pour chaque raison', () => {
		expect(endText(finished(0, 'found'))).toEqual({
			won: true,
			text: 'Tu as trouvé la carte cachée de Tom : c’était 42.'
		});
		expect(endText(finished(0, 'wrong_guess')).text).toBe(
			'Tom s’est trompé de carte : tu gagnes. La sienne était 42.'
		);
		expect(endText(finished(0, 'timeout')).text).toBe(
			'Tom n’a pas joué à temps : tu gagnes. Sa carte cachée était 42.'
		);
		expect(endText(finished(0, 'resigned')).text).toBe(
			'Tom a abandonné : tu gagnes. Sa carte cachée était 42.'
		);
	});

	it('perdu, pour chaque raison', () => {
		expect(endText(finished(1, 'found'))).toEqual({
			won: false,
			text: 'Tom a trouvé ta carte cachée, 7. La sienne était 42.'
		});
		expect(endText(finished(1, 'wrong_guess')).text).toBe(
			'Ce n’était pas le bon nombre : la carte cachée de Tom était 42.'
		);
		expect(endText(finished(1, 'timeout')).text).toBe(
			'Tu n’as pas joué à temps : Tom gagne. Sa carte cachée était 42.'
		);
		expect(endText(finished(1, 'resigned')).text).toBe(
			'Tu as abandonné. La carte cachée de Tom était 42.'
		);
	});
});

describe('corrections (D3)', () => {
	const wrongFromTom = {
		asker: 0 as const,
		question: { kind: 'even' as const },
		given: true,
		truth: false
	};
	const wrongFromMe = {
		asker: 1 as const,
		question: { kind: 'even' as const },
		given: true,
		truth: false
	};

	it('ma réponse fausse : corrigée par le fait sur MON Polonais, tant que c’est le dernier échange', () => {
		const v = view({ exchanges: [wrongFromMe], turn: 1, phase: 'trapping' });
		expect(answerCorrection(v)).toBe('Tu as répondu oui, mais 7 n’est pas pair. Tom rejoue.');
		expect(wrongAnswersOf(v)).toEqual([wrongFromMe]);
	});

	it('la réponse fausse de l’autre : la vraie réponse, sans son Polonais', () => {
		const v = view({ exchanges: [wrongFromTom], turn: 0, phase: 'trapping' });
		expect(askerCorrection(v)).toBe('Tom avait répondu oui : réponse corrigée. Tu rejoueras.');
		expect(answerCorrection(v)).toBe('');
		expect(wrongAnswersOf(v)).toEqual([]);
	});

	it('plus rien une fois la partie finie', () => {
		const v = view({ exchanges: [wrongFromMe], status: 'finished', phase: 'finished' });
		expect(answerCorrection(v)).toBe('');
	});
});

describe('summaryText (D20)', () => {
	function summary(overrides: Partial<DuelSummary>): DuelSummary {
		return {
			duelId: '00000000-0000-4000-8000-000000000002',
			pack: 'entiers-2-99',
			status: 'playing',
			opponentFirstName: 'Tom',
			myTurn: true,
			expiresAt: null,
			deadline: null,
			...overrides
		};
	}

	it('invitation ouverte : les minutes qui restent', () => {
		expect(
			summaryText(
				summary({
					status: 'waiting',
					opponentFirstName: null,
					myTurn: false,
					expiresAt: inSeconds(42 * 60 + 10)
				}),
				NOW
			)
		).toEqual({
			who: 'Invitation ouverte',
			state: 'encore 43 min',
			pack: 'Les nombres de 2 à 99'
		});
	});

	it('partie en cours : à qui de jouer', () => {
		expect(summaryText(summary({}), NOW)).toEqual({
			who: 'Contre Tom',
			state: 'À toi de jouer',
			pack: 'Les nombres de 2 à 99'
		});
		expect(summaryText(summary({ myTurn: false }), NOW)).toEqual({
			who: 'Contre Tom',
			state: 'Son tour',
			pack: 'Les nombres de 2 à 99'
		});
	});
});

describe('pack des fractions (lot 4c)', () => {
	const TROIS_QUARTS = fractionCard(3, 4);
	const CINQ_TIERS = fractionCard(5, 3);

	it('la fin écrit les Polonais en fractions, jamais par leur numéro de carte', () => {
		const fin = endText(
			view({
				pack: 'fractions',
				grid: [TROIS_QUARTS, CINQ_TIERS],
				mySecret: TROIS_QUARTS,
				status: 'finished',
				phase: 'finished',
				end: {
					winner: 1,
					reason: 'found',
					opponentSecret: CINQ_TIERS,
					wrongTraps: [],
					reward: null
				}
			})
		);
		expect(fin.text).toBe('Tom a trouvé ta carte cachée, 3/4. La sienne était 5/3.');
	});

	it('ma réponse fausse est corrigée par le fait sur MA fraction', () => {
		const text = answerCorrection(
			view({
				pack: 'fractions',
				mySecret: TROIS_QUARTS,
				turn: 1,
				phase: 'trapping',
				exchanges: [
					{
						asker: 1,
						question: { kind: 'frac_greater_than', threshold: '1' },
						given: true,
						truth: false
					}
				]
			})
		);
		expect(text).toContain('3/4');
		expect(text).not.toContain(String(TROIS_QUARTS));
	});

	it('la liste dit avec quelles cartes on joue', () => {
		const summary: DuelSummary = {
			duelId: '00000000-0000-4000-8000-000000000002',
			pack: 'fractions',
			status: 'playing',
			opponentFirstName: 'Tom',
			myTurn: true,
			expiresAt: null,
			deadline: null
		};
		expect(summaryText(summary, NOW).pack).toBe('Les fractions');
		expect(summaryText({ ...summary, pack: 'entiers-2-99' }, NOW).pack).toBe(
			'Les nombres de 2 à 99'
		);
	});
});

describe('pack des figures (lot 5c)', () => {
	const grid = drawGrid(() => 0.37, 'figures');
	// Mon Polonais : la figure A ; celui de Tom : la figure B
	const fin = (reason: 'found' | 'wrong_guess', winner: 0 | 1) =>
		endText(
			view({
				pack: 'figures',
				grid,
				mySecret: grid[0],
				status: 'finished',
				phase: 'finished',
				end: { winner, reason, opponentSecret: grid[1], wrongTraps: [], reward: null }
			})
		);

	it('la fin désigne les figures par leur lettre ET leur nom (D34)', () => {
		expect(fin('found', 1).text).toBe(
			`Tom a trouvé ta carte cachée, la figure A (${figureLabel(grid[0])}). La sienne était la figure B (${figureLabel(grid[1])}).`
		);
	});

	it('une devinette fausse : « la bonne figure », pas « le bon nombre »', () => {
		expect(fin('wrong_guess', 1).text).toBe(
			`Ce n’était pas la bonne figure : la carte cachée de Tom était la figure B (${figureLabel(grid[1])}).`
		);
	});

	it('les nombres gardent « le bon nombre »', () => {
		const text = endText(
			view({
				status: 'finished',
				phase: 'finished',
				end: { winner: 1, reason: 'wrong_guess', opponentSecret: 12, wrongTraps: [], reward: null }
			})
		).text;
		expect(text).toBe('Ce n’était pas le bon nombre : la carte cachée de Tom était 12.');
	});

	it('ma réponse fausse est corrigée par le fait sur MA figure, nommée (D34 : les corrections nomment)', () => {
		const question = { kind: 'fig_sides', sides: 3 } as const;
		const truth = answerQuestion(grid[0], question);
		const text = answerCorrection(
			view({
				pack: 'figures',
				grid,
				mySecret: grid[0],
				turn: 1,
				phase: 'trapping',
				exchanges: [{ asker: 1, question, given: !truth, truth }]
			})
		);
		expect(text).toBe(
			`Tu as répondu ${truth ? 'non' : 'oui'}, mais ${figureQuestionFact(grid[0], question)}. Tom rejoue.`
		);
	});
});
