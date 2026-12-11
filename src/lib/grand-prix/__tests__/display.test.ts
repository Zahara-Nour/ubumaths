import { describe, it, expect } from 'vitest';
import {
	finalOrder,
	gapText,
	hardestFirst,
	laneLetter,
	laneName,
	leaderOf,
	placeLabel,
	progressOf,
	scoreLabel,
	silkOf,
	SILKS,
	withStrides,
	raceFailureMessage
} from '../display';
import { MAX_SOLO_RIDERS } from '../rules';

describe('Grand Prix : écrans', () => {
	it('une casaque par couloir, 8 en individuelle', () => {
		expect(SILKS).toHaveLength(MAX_SOLO_RIDERS);
		expect(new Set(SILKS.map((s) => s.color)).size).toBe(MAX_SOLO_RIDERS);
		expect(silkOf(9)).toBe(SILKS[1]);
		expect(laneLetter(0)).toBe('A');
		expect(laneLetter(7)).toBe('H');
	});

	it('nom du couloir : l’écurie, ou le nom de course en individuelle (jamais un prénom)', () => {
		const riders = [{ teamIndex: 1, raceName: 'Comète Pifométrique' }];
		expect(laneName('teams', 1, riders)).toBe('Sinusborg');
		expect(laneName('solo', 1, riders)).toBe('Comète Pifométrique');
		expect(laneName('solo', 2, riders)).toBe('C');
	});

	it('foulées : les annonces dans le désordre ne font jamais reculer une écurie', () => {
		const teams = [
			{ teamIndex: 0, strides: 5, finishLine: 20 },
			{ teamIndex: 1, strides: 2, finishLine: 20 }
		];
		expect(withStrides(teams, 0, 4)[0].strides).toBe(5);
		expect(withStrides(teams, 1, 3)[1].strides).toBe(3);
		expect(progressOf({ teamIndex: 0, strides: 30, finishLine: 20 })).toBe(1);
		expect(progressOf({ teamIndex: 0, strides: 3, finishLine: null })).toBe(0);
	});

	it('arrivée : le vainqueur en tête, même à égalité de part de piste', () => {
		const standings = [
			{ teamIndex: 0, strides: 10, finishLine: 10 },
			{ teamIndex: 1, strides: 12, finishLine: 12 },
			{ teamIndex: 2, strides: 3, finishLine: 12 }
		];
		expect(finalOrder(standings, 1).map((s) => s.teamIndex)).toEqual([1, 0, 2]);
		expect(finalOrder(standings, null).map((s) => s.teamIndex)).toEqual([1, 0, 2]);
		expect(leaderOf(standings)).toBe(1);
		expect(leaderOf([{ teamIndex: 0, strides: 0, finishLine: 5 }])).toBeNull();
	});

	it('photo-finish : encolure, longueur, plusieurs longueurs', () => {
		const first = { teamIndex: 0, strides: 20, finishLine: 20 };
		expect(gapText(first, { teamIndex: 1, strides: 98, finishLine: 100 })).toBe("d'une encolure");
		expect(gapText(first, { teamIndex: 1, strides: 93, finishLine: 100 })).toBe("d'une longueur");
		expect(gapText(first, { teamIndex: 1, strides: 50, finishLine: 100 })).toBe(
			'de plusieurs longueurs'
		);
		expect(placeLabel(1)).toBe('1re');
		expect(placeLabel(3)).toBe('3e');
	});

	it('questions difficiles : la moins réussie d’abord, moins de 2 réponses non classées', () => {
		const { ranked, unranked } = hardestFirst([
			{ position: 0, correctCount: 9, wrongCount: 1 },
			{ position: 1, correctCount: 1, wrongCount: 3 },
			{ position: 2, correctCount: 0, wrongCount: 1 },
			{ position: 3, correctCount: 2, wrongCount: 6 },
			{ position: 4, correctCount: 1, wrongCount: 0 }
		]);
		// 1/4 = 2/8 : à égalité, le plus de réponses fausses d'abord
		expect(ranked.map((q) => q.position)).toEqual([3, 1, 0]);
		expect(unranked.map((q) => q.position)).toEqual([2, 4]);
		expect(scoreLabel({ position: 1, correctCount: 4, wrongCount: 7 })).toBe('4 justes sur 11');
		expect(scoreLabel({ position: 1, correctCount: 1, wrongCount: 0 })).toBe('1 juste sur 1');
	});
});

describe('Grand Prix : message d’une requête refusée', () => {
	it('401 : session perdue, même si le corps porte un message (2026-12-11)', () => {
		expect(raceFailureMessage(401, { message: 'Non autorisé' }, 'prof')).toBe(
			'Session expirée : se reconnecter, puis rouvrir la course.'
		);
		expect(raceFailureMessage(401, null, 'eleve')).toBe(
			'Tu as été déconnecté : reconnecte-toi, puis rouvre la course.'
		);
	});

	it('le message du serveur prime (503 « lent », 409…)', () => {
		expect(
			raceFailureMessage(503, { error: 'Le serveur est lent, réessaie dans un instant' }, 'eleve')
		).toBe('Le serveur est lent, réessaie dans un instant');
	});

	it('sans message : « indisponible », au registre du lecteur', () => {
		expect(raceFailureMessage(500, null, 'prof')).toBe(
			'Le Grand Prix est indisponible, réessayer dans un instant'
		);
		expect(raceFailureMessage(502, 'html', 'eleve')).toBe(
			'Le Grand Prix est indisponible, réessaie dans un instant.'
		);
	});
});
