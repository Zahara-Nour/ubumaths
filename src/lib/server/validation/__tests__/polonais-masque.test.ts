/**
 * Le Polonais masqué : entrées des routes du duel (Zod). Une question est une clé
 * de la liste du pack (D5) ; le joueur n'est jamais reçu ; la trappe est bornée.
 */
import { describe, expect, it } from 'vitest';
import {
	duelCreateSchema,
	duelMoveSchema,
	duelTrapSchema,
	soloWinSchema
} from '../polonais-masque.ts';
import { CURVE_CARDS, CURVE_QUESTIONS } from '#lib/games/polonais-masque/curves.ts';
import { FIGURE_CARDS, FIGURE_QUESTIONS } from '#lib/games/polonais-masque/figures.ts';
import { FRACTION_CARDS, FRACTION_QUESTIONS } from '#lib/games/polonais-masque/fractions.ts';
import { QUESTIONS_2_99, questionKey } from '#lib/games/polonais-masque/questions.ts';

describe('duelCreateSchema', () => {
	it('le pack choisi, les entiers par défaut (D29)', () => {
		expect(duelCreateSchema.parse({})).toEqual({ pack: 'entiers-2-99' });
		expect(duelCreateSchema.parse({ pack: 'fractions' })).toEqual({ pack: 'fractions' });
	});

	it('refuse un pack inconnu et tout champ en trop', () => {
		expect(duelCreateSchema.safeParse({ pack: 'geometrie' }).success).toBe(false);
		expect(duelCreateSchema.safeParse({ pack: 'fractions', grid: [1] }).success).toBe(false);
	});

	it('accepte le pack des figures (lot 5c)', () => {
		expect(duelCreateSchema.parse({ pack: 'figures' })).toEqual({ pack: 'figures' });
	});

	it('accepte le pack des courbes (lot 7c)', () => {
		expect(duelCreateSchema.parse({ pack: 'courbes' })).toEqual({ pack: 'courbes' });
	});
});

describe('duelMoveSchema', () => {
	it('accepte les questions du pack des figures (lot 5c), rendues en question', () => {
		for (const question of FIGURE_QUESTIONS) {
			const parsed = duelMoveSchema.safeParse({
				type: 'ask',
				question: questionKey(question),
				version: 3
			});
			expect(
				parsed.success && parsed.data.type === 'ask' && parsed.data.question,
				questionKey(question)
			).toEqual(question);
		}
	});

	it('accepte les questions du pack des courbes (lot 7c), rendues en question', () => {
		for (const question of CURVE_QUESTIONS) {
			const parsed = duelMoveSchema.safeParse({
				type: 'ask',
				question: questionKey(question),
				version: 3
			});
			expect(
				parsed.success && parsed.data.type === 'ask' && parsed.data.question,
				questionKey(question)
			).toEqual(question);
		}
	});

	it('accepte chacune des 35 questions de la liste, rendue en question', () => {
		expect(QUESTIONS_2_99).toHaveLength(35);
		for (const question of QUESTIONS_2_99) {
			const parsed = duelMoveSchema.safeParse({
				type: 'ask',
				question: questionKey(question),
				version: 3
			});
			expect(parsed.success && parsed.data.type === 'ask' && parsed.data.question).toEqual(
				question
			);
		}
	});

	it('accepte les questions du pack des fractions (le serveur vérifie le pack de la partie)', () => {
		for (const question of FRACTION_QUESTIONS) {
			const parsed = duelMoveSchema.safeParse({
				type: 'ask',
				question: questionKey(question),
				version: 0
			});
			expect(parsed.success && parsed.data.type === 'ask' && parsed.data.question).toEqual(
				question
			);
		}
	});

	it('refuse une question hors de la liste', () => {
		for (const question of [
			'prime',
			'multiple_of:2',
			'greater_than:55',
			'even ',
			'',
			'x'.repeat(30)
		]) {
			expect(duelMoveSchema.safeParse({ type: 'ask', question, version: 0 }).success).toBe(false);
		}
		// Une question en objet (texte libre déguisé) ne passe pas non plus
		expect(
			duelMoveSchema.safeParse({ type: 'ask', question: { kind: 'even' }, version: 0 }).success
		).toBe(false);
	});

	it('refuse un joueur envoyé par le client et tout champ en trop', () => {
		expect(duelMoveSchema.safeParse({ type: 'end_turn', version: 1, player: 1 }).success).toBe(
			false
		);
		expect(duelMoveSchema.safeParse({ type: 'resign', version: 1 }).success).toBe(true);
	});

	it('borne la version et la carte devinée (de la plus petite à la plus grande carte des packs)', () => {
		const derniere = FRACTION_CARDS.length - 1;
		expect(duelMoveSchema.safeParse({ type: 'end_turn', version: -1 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'end_turn', version: 1.5 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: -1, version: 0 }).success).toBe(false);
		expect(
			duelMoveSchema.safeParse({ type: 'guess', card: derniere + 1, version: 0 }).success
		).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: 0, version: 0 }).success).toBe(true);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: derniere, version: 0 }).success).toBe(
			true
		);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: 42, version: 0 }).success).toBe(true);
		expect(duelMoveSchema.safeParse({ type: 'answer', value: 'oui', version: 0 }).success).toBe(
			false
		);
		expect(duelMoveSchema.safeParse({ type: 'cheat', version: 0 }).success).toBe(false);
	});
});

describe('duelTrapSchema', () => {
	it('accepte de 0 à 24 cartes distinctes, celles des fractions comprises (0 à 161)', () => {
		expect(duelTrapSchema.safeParse({ cards: [] }).success).toBe(true);
		// Les figures (lot 5c) sont rangées de 0 à leur nombre - 1, sous la borne des fractions
		expect(FIGURE_CARDS.length).toBeLessThan(FRACTION_CARDS.length);
		expect(duelTrapSchema.safeParse({ cards: [FIGURE_CARDS.length - 1] }).success).toBe(true);
		// Les courbes (lot 7c) aussi
		expect(CURVE_CARDS.length).toBeLessThan(FRACTION_CARDS.length);
		expect(duelTrapSchema.safeParse({ cards: [CURVE_CARDS.length - 1] }).success).toBe(true);
		const cards = Array.from({ length: 24 }, (_, i) => i + 2);
		expect(duelTrapSchema.safeParse({ cards }).success).toBe(true);
		expect(duelTrapSchema.safeParse({ cards: [0, FRACTION_CARDS.length - 1] }).success).toBe(true);
	});

	it('refuse plus de 24 cartes, un doublon, une carte hors du pack', () => {
		const cards = Array.from({ length: 25 }, (_, i) => i + 2);
		expect(duelTrapSchema.safeParse({ cards }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [5, 5] }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [FRACTION_CARDS.length] }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [-1] }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [3], player: 0 }).success).toBe(false);
	});
});

describe('soloWinSchema (lot 6)', () => {
	it('un pack et un adversaire', () => {
		expect(soloWinSchema.parse({ pack: 'figures', level: 'czar' })).toEqual({
			pack: 'figures',
			level: 'czar'
		});
	});

	it('refuse un pack ou un adversaire inconnus, un champ en trop, un corps vide', () => {
		expect(soloWinSchema.safeParse({ pack: 'geometrie', level: 'czar' }).success).toBe(false);
		expect(soloWinSchema.safeParse({ pack: 'fractions', level: 'roi' }).success).toBe(false);
		expect(soloWinSchema.safeParse({ pack: 'fractions', level: 'czar', value: 1000 }).success).toBe(
			false
		);
		expect(soloWinSchema.safeParse({}).success).toBe(false);
	});
});
