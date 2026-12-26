/**
 * Fenêtre « Quelle série ? » des boutons Grand Prix et Czar du dashboard prof
 * (chantier grand-prix-dashboard, phase 0 du 2026-12-18).
 */
import { describe, it, expect } from 'vitest';
import { filterSeries, launcherOutcome, parseLaunchContext } from '../launcher';

const RACE_ID = '11111111-1111-4111-8111-111111111111';
const BATTLE_ID = '66666666-6666-4666-8666-666666666666';
const SERIES = [
	{ id: 'a', title: 'Équations du premier degré' },
	{ id: 'b', title: 'Relatifs : additions' },
	{ id: 'c', title: 'Fractions égales' }
];

describe('launcherOutcome', () => {
	it('rien d’ouvert : choisir une série, ordre du serveur gardé (récentes en premier)', () => {
		expect(launcherOutcome({ openGame: null, series: SERIES }, 'grand_prix')).toEqual({
			kind: 'choose',
			series: SERIES
		});
	});

	it('Grand Prix ouvert, bouton Grand Prix : on va à la course', () => {
		const context = { openGame: { kind: 'grand_prix' as const, id: RACE_ID }, series: SERIES };
		expect(launcherOutcome(context, 'grand_prix')).toEqual({
			kind: 'goto',
			href: `/dashboard/teacher/grand-prix/${RACE_ID}`
		});
	});

	it('bataille ouverte, bouton Czar : on va à la bataille', () => {
		const context = { openGame: { kind: 'czar' as const, id: BATTLE_ID }, series: SERIES };
		expect(launcherOutcome(context, 'czar')).toEqual({
			kind: 'goto',
			href: `/dashboard/teacher/czar/${BATTLE_ID}`
		});
	});

	it('bataille ouverte, bouton Grand Prix : message et lien vers la bataille', () => {
		const context = { openGame: { kind: 'czar' as const, id: BATTLE_ID }, series: SERIES };
		const outcome = launcherOutcome(context, 'grand_prix');
		expect(outcome.kind).toBe('other-game');
		if (outcome.kind !== 'other-game') return;
		expect(outcome.game).toEqual({ kind: 'czar', id: BATTLE_ID });
		expect(outcome.message).toContain('bataille contre le Czar en cours');
	});

	it('Grand Prix ouvert, bouton Czar : message et lien vers la course', () => {
		const context = { openGame: { kind: 'grand_prix' as const, id: RACE_ID }, series: SERIES };
		const outcome = launcherOutcome(context, 'czar');
		expect(outcome.kind).toBe('other-game');
		if (outcome.kind !== 'other-game') return;
		expect(outcome.message).toContain('Grand Prix en cours');
	});

	it('aucune série : liste vide (la fenêtre renvoie vers « Mes séries »)', () => {
		expect(launcherOutcome({ openGame: null, series: [] }, 'czar')).toEqual({
			kind: 'choose',
			series: []
		});
	});
});

describe('filterSeries', () => {
	it('recherche vide : tout, dans le même ordre', () => {
		expect(filterSeries(SERIES, '   ')).toEqual(SERIES);
	});

	it('ignore la casse et les accents', () => {
		expect(filterSeries(SERIES, 'equation').map((s) => s.id)).toEqual(['a']);
		expect(filterSeries(SERIES, 'ÉGALES').map((s) => s.id)).toEqual(['c']);
	});

	it('aucune correspondance : liste vide', () => {
		expect(filterSeries(SERIES, 'pythagore')).toEqual([]);
	});
});

describe('parseLaunchContext', () => {
	it('réponse attendue : rendue telle quelle', () => {
		const body = { openGame: { kind: 'czar', id: BATTLE_ID }, series: SERIES };
		expect(parseLaunchContext(body)).toEqual(body);
		expect(parseLaunchContext({ openGame: null, series: [] })).toEqual({
			openGame: null,
			series: []
		});
	});

	it('forme inattendue : null', () => {
		expect(parseLaunchContext(null)).toBeNull();
		expect(parseLaunchContext({ error: 'x' })).toBeNull();
		expect(parseLaunchContext({ openGame: { kind: 'bingo', id: RACE_ID }, series: [] })).toBeNull();
		expect(
			parseLaunchContext({ openGame: { kind: 'czar', id: 'pas-un-uuid' }, series: [] })
		).toBeNull();
		expect(parseLaunchContext({ openGame: null, series: [{ id: 1 }] })).toBeNull();
	});
});
