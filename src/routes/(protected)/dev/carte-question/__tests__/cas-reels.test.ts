/**
 * Le banc étendu dit vrai : chaque réponse d'élève est classée par le VRAI correcteur
 * comme son état l'annonce — juste, fausse (ou forme à revoir), sans réponse ; en partie
 * juste : certaines cases comme la réponse juste, d'autres non, notée fausse (une case
 * fausse) ou ½ (des cases vides, Q105).
 */
import { describe, expect, it } from 'vitest';
// Le juge des figures lit les positions par ce module, chargé par la vue de la figure dans l'appli
import '#lib/questions/construction/positions-setup.ts';
import { trainingStatus } from '#lib/questions/correction-card-verdict.ts';
import { buildSimpleCorrection } from '#lib/questions/simple-correction.ts';
import { REAL_CASES, instanceOf, recordedAnswer, type RecordedState } from '../cas-reels.ts';

describe('banc étendu de la carte : verdicts', () => {
	it('un id par cas', () => {
		expect(new Set(REAL_CASES.map((c) => c.id)).size).toBe(REAL_CASES.length);
	});

	for (const item of REAL_CASES) {
		it(`${item.kind} (${item.id})`, () => {
			const instance = instanceOf(item);
			const status = (state: RecordedState) =>
				trainingStatus(instance, recordedAnswer(item, state));
			const blanks = instance.blanks?.length;
			expect(item.right.length).toBe(blanks);
			expect(item.wrong.length).toBe(blanks);

			expect(status('juste')).toBe('correct');
			expect(['incorrect', 'bad_form']).toContain(status('fausse'));
			expect(status('vide')).toBe('empty');

			if (item.partial) {
				expect(item.partial.length).toBe(blanks);
				// Vraiment en partie : une case comme la réponse juste, une autre non
				expect(item.partial.some((v, i) => v === item.right[i])).toBe(true);
				expect(item.partial.some((v, i) => v !== item.right[i])).toBe(true);
				expect(['incorrect', 'unoptimal_form']).toContain(status('partielle'));
			}
		});
	}
});

describe('banc étendu de la carte : modèle inventé à messages', () => {
	const item = REAL_CASES.find((c) => c.id === 'choix-messages');
	const remarks = (state: RecordedState) => {
		if (!item) throw new Error('cas choix-messages absent');
		const lines = buildSimpleCorrection(instanceOf(item), recordedAnswer(item, state)).lines;
		return lines.flatMap((l) => (l.kind === 'remark' ? [l.text] : []));
	};

	it('marqué inventé', () => {
		expect(item?.invented).toBe(true);
	});

	it('la mauvaise option cochée dit son message, la bonne rien', () => {
		expect(remarks('fausse')).toEqual(['Tu as additionné 2 et 3 au lieu de les multiplier.']);
		expect(remarks('juste')).toEqual([]);
	});
});
