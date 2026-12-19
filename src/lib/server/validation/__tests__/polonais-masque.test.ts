/**
 * Le Polonais masqué : entrées des routes du duel (Zod). Une question est une clé
 * de la liste du pack (D5) ; le joueur n'est jamais reçu ; la trappe est bornée.
 */
import { describe, expect, it } from 'vitest';
import { duelMoveSchema, duelTrapSchema } from '../polonais-masque.ts';
import { QUESTIONS_2_99, questionKey } from '#lib/games/polonais-masque/questions.ts';

describe('duelMoveSchema', () => {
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

	it('borne la version et la carte devinée', () => {
		expect(duelMoveSchema.safeParse({ type: 'end_turn', version: -1 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'end_turn', version: 1.5 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: 1, version: 0 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: 100, version: 0 }).success).toBe(false);
		expect(duelMoveSchema.safeParse({ type: 'guess', card: 42, version: 0 }).success).toBe(true);
		expect(duelMoveSchema.safeParse({ type: 'answer', value: 'oui', version: 0 }).success).toBe(
			false
		);
		expect(duelMoveSchema.safeParse({ type: 'cheat', version: 0 }).success).toBe(false);
	});
});

describe('duelTrapSchema', () => {
	it('accepte de 0 à 24 cartes distinctes de 2 à 99', () => {
		expect(duelTrapSchema.safeParse({ cards: [] }).success).toBe(true);
		const cards = Array.from({ length: 24 }, (_, i) => i + 2);
		expect(duelTrapSchema.safeParse({ cards }).success).toBe(true);
	});

	it('refuse plus de 24 cartes, un doublon, une carte hors du pack', () => {
		const cards = Array.from({ length: 25 }, (_, i) => i + 2);
		expect(duelTrapSchema.safeParse({ cards }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [5, 5] }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [100] }).success).toBe(false);
		expect(duelTrapSchema.safeParse({ cards: [3], player: 0 }).success).toBe(false);
	});
});
