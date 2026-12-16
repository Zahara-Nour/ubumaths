/**
 * Le banc étendu dit vrai : chaque réponse d'élève est classée par le VRAI correcteur
 * comme son état l'annonce (juste, fausse, en partie juste, vide).
 */
import { describe, expect, it } from 'vitest';
// Le juge des figures lit les positions par ce module, chargé par la vue de la figure dans l'appli
import '#lib/questions/construction/positions-setup.ts';
import { trainingStatus } from '#lib/questions/correction-card-verdict.ts';
import { REAL_CASES, instanceOf, recordedAnswer, recordedStates } from '../cas-reels.ts';

describe('banc étendu de la carte : verdicts', () => {
	for (const item of REAL_CASES) {
		it(`${item.kind} (${item.id})`, () => {
			const instance = instanceOf(item);
			expect(instance.blanks?.length).toBe(item.right.length);
			const got = Object.fromEntries(
				recordedStates(item).map((s) => [s, trainingStatus(instance, recordedAnswer(item, s))])
			);
			expect(got.juste).toBe('correct');
			expect(got.fausse).not.toBe('correct');
			expect(got.vide).not.toBe('correct');
			if (item.partial) expect(got.partielle).not.toBe('correct');
		});
	}
});
