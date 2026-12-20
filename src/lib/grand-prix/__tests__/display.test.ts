import { describe, it, expect } from 'vitest';
import {
	finalOrder,
	gapText,
	photoFinishGap,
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
	raceFailureMessage,
	refreshedRider
} from '../display';
import { MAX_SOLO_RIDERS, type RaceStatus } from '../rules';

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

	it('photo-finish par écuries : encolure, longueur, plusieurs longueurs (part de piste)', () => {
		const first = { teamIndex: 0, strides: 20, finishLine: 20 };
		const second = (strides: number) => ({ teamIndex: 1, strides, finishLine: 100 });
		expect(gapText('teams', first, second(98))).toBe("d'une encolure");
		expect(gapText('teams', first, second(93))).toBe("d'une longueur");
		expect(gapText('teams', first, second(50))).toBe('de plusieurs longueurs');
		expect(gapText('teams', first, undefined)).toBe('seul en piste');
	});

	it('photo-finish en individuelle : compté en foulées, 1 = encolure (V335)', () => {
		for (const line of [5, 10, 15]) {
			const first = { teamIndex: 0, strides: line, finishLine: line };
			const second = (behind: number) => ({
				teamIndex: 1,
				strides: line - behind,
				finishLine: line
			});
			expect(gapText('solo', first, second(1))).toBe("d'une encolure");
			expect(gapText('solo', first, second(2))).toBe("d'une longueur");
			expect(gapText('solo', first, second(3))).toBe('de plusieurs longueurs');
			expect(photoFinishGap('solo', first, second(4))).toBe('lengths');
		}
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

	describe('relecture de l’état du cavalier', () => {
		interface Rider {
			status: RaceStatus;
			question: { position: number; statement: string } | null;
			stumbledUntil: string | null;
		}
		const question = (position: number) => ({ position, statement: `Q${position}` });
		const running = (position: number): Rider => ({
			status: 'running',
			question: question(position),
			stumbledUntil: null as string | null
		});

		it('même question : l’objet affiché est gardé, sinon la carte vide la réponse en cours (B3)', () => {
			const current = running(7);
			const fresh = { ...running(7), stumbledUntil: '2026-12-11T15:00:00Z' };
			const merged = refreshedRider(current, fresh);
			expect(merged?.question).toBe(current.question);
			// Le reste de l’état relu passe
			expect(merged?.stumbledUntil).toBe('2026-12-11T15:00:00Z');
		});

		it('question suivante : la nouvelle question remplace l’ancienne', () => {
			const fresh = running(8);
			expect(refreshedRider(running(7), fresh)?.question).toBe(fresh.question);
		});

		it('réponse en retard : jamais reculer (question ou statut plus anciens)', () => {
			expect(refreshedRider(running(8), running(7))).toBeNull();
			expect(
				refreshedRider<Rider>(
					{ status: 'finished', question: null, stumbledUntil: null },
					running(7)
				)
			).toBeNull();
		});

		it('départ et arrivée : l’état relu passe', () => {
			const lobby: Rider = { status: 'lobby', question: null, stumbledUntil: null };
			const started = running(0);
			expect(refreshedRider(lobby, started)).toBe(started);
			const finished: Rider = { status: 'finished', question: null, stumbledUntil: null };
			expect(refreshedRider(running(7), finished)).toBe(finished);
		});
	});
});
