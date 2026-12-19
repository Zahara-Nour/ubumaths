/**
 * Source d'une séance de révision : paquet (deck) ou paquet calculé d'un chapitre
 * ==============================================================================
 *
 * Un même écran de séance pour les deux. Avant, l'écran lisait `card.card.id` /
 * `card.card.cardType` alors que `GET /api/srs/review/due` rend des cartes
 * PLATES (`cardId`, `cardType`) : chaque carte d'un paquet faisait planter
 * l'écran. La traduction est désormais testée pour les deux formes.
 */
import { describe, it, expect } from 'vitest';
import {
	dueUrl,
	submitRequest,
	toSessionPayload,
	type ReviewSource,
	type SessionCard
} from '../review-source';
import type { ChapterDueResponse, DueCardsResponse, DueReviewCardStats } from '../types';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/types/template.ts';

const deck: ReviewSource = { kind: 'deck', deckId: 'd1', states: 'review', all: true };
const chapter: ReviewSource = { kind: 'chapter', chapterId: 'c1' };
/** Instance factice : seule sa forme d'objet compte pour la traduction. */
const instance = { id: 'i1', statement: '1+1' } as unknown as QuestionInstance;
const stats: DueReviewCardStats = {
	state: 'new',
	difficulty: 5,
	stability: 0,
	totalReviews: 0,
	lastReview: null,
	nextReview: '2026-10-03T00:00:00Z'
};

describe('dueUrl', () => {
	it('paquet : deck, filtre d’états et révision forcée', () => {
		expect(dueUrl(deck)).toBe('/api/srs/review/due?deck_id=d1&states=review&all=true');
		expect(dueUrl({ kind: 'deck', deckId: 'd1' })).toBe('/api/srs/review/due?deck_id=d1');
	});

	it('chapitre : route du paquet calculé', () => {
		expect(dueUrl(chapter)).toBe('/api/srs/chapters/c1/due');
	});

	it('séance en QCM (chantier `revision-qcm`) : `mode=qcm`, paquet et chapitre', () => {
		expect(dueUrl({ kind: 'deck', deckId: 'd1' }, true)).toBe(
			'/api/srs/review/due?deck_id=d1&mode=qcm'
		);
		expect(dueUrl(chapter, true)).toBe('/api/srs/chapters/c1/due?mode=qcm');
	});
});

describe('submitRequest', () => {
	const card: SessionCard = { key: 'k1', kind: 'template', instance, notionId: null };

	it('paquet : carte et deck', () => {
		expect(submitRequest(deck, card, 3, 12)).toEqual({
			url: '/api/srs/review/submit',
			body: { cardId: 'k1', deckId: 'd1', grade: 3, timeSpent: 12 }
		});
	});

	it('chapitre : le modèle, jamais une carte', () => {
		expect(submitRequest(chapter, card, 1, 5)).toEqual({
			url: '/api/srs/chapters/c1/submit',
			body: { templateId: 'k1', grade: 1, timeSpent: 5 }
		});
	});

	it('coup de pouce ouvert : withHelp dans le corps (paquet et chapitre)', () => {
		expect(submitRequest(deck, card, 3, 12, true).body).toMatchObject({ withHelp: true });
		expect(submitRequest(chapter, card, 3, 12, true).body).toMatchObject({ withHelp: true });
	});

	it('sans indice : pas de clé', () => {
		expect(submitRequest(deck, card, 3, 12).body).not.toHaveProperty('withHelp');
	});

	it('question répondue en QCM : answeredAsChoice dans le corps (paquet et chapitre)', () => {
		const qcm: SessionCard = {
			...card,
			instance: {
				...instance,
				blanks: [{ type: 'choice', expectedAnswer: '0', fromExpectedErrors: true }]
			} as unknown as QuestionInstance
		};
		expect(submitRequest(deck, qcm, 3, 12).body).toMatchObject({ answeredAsChoice: true });
		expect(submitRequest(chapter, qcm, 3, 12).body).toMatchObject({ answeredAsChoice: true });
		expect(submitRequest(deck, card, 3, 12).body).not.toHaveProperty('answeredAsChoice');
	});
});

describe('toSessionPayload', () => {
	it('paquet : cartes PLATES du serveur (modèle et carte libre)', () => {
		const response: DueCardsResponse = {
			cards: [
				{ cardId: 'c-t', cardType: 'template', templateId: 't', instance, notionId: 'n1', stats },
				{
					cardId: 'c-c',
					cardType: 'custom',
					frontContent: templateMarkdown('Q'),
					backContent: templateMarkdown('R'),
					stats
				}
			],
			skipped: 1
		};
		const payload = toSessionPayload(deck, response);
		expect(payload.skipped).toBe(1);
		expect(payload.cards).toEqual([
			{ key: 'c-t', kind: 'template', instance, notionId: 'n1' },
			{ key: 'c-c', kind: 'custom', frontContent: 'Q', backContent: 'R' }
		]);
	});

	it('chapitre : la clé est le modèle', () => {
		const response: ChapterDueResponse = {
			chapter: { id: 'c1', title: 'Fonctions' },
			cards: [{ templateId: 't1', instance, notionId: 'n2', isNew: true }],
			skipped: 0
		};
		const payload = toSessionPayload(chapter, response);
		expect(payload).toEqual({
			cards: [{ key: 't1', kind: 'template', instance, notionId: 'n2' }],
			skipped: 0
		});
	});

	it('carte sans notion (serveur plus ancien) : notion inconnue, carte gardée', () => {
		const payload = toSessionPayload(chapter, { cards: [{ templateId: 't1', instance }] });
		expect(payload.cards).toEqual([{ key: 't1', kind: 'template', instance, notionId: null }]);
	});

	it('carte mal formée : écartée et comptée, pas de plantage', () => {
		const payload = toSessionPayload(chapter, { cards: [{ templateId: 't1' }, 42] });
		expect(payload).toEqual({ cards: [], skipped: 2 });
		expect(toSessionPayload(deck, null)).toEqual({ cards: [], skipped: 0 });
	});
});
