import { describe, it, expect } from 'vitest';
import {
	clockLabel,
	CZAR_LINES,
	czarFailureMessage,
	fightersLabel,
	hpFraction,
	isFurious,
	lineAfterHit,
	moodOf,
	openGameHref,
	openGameLabel,
	openGameOf,
	plannedHp,
	secondsLeft
} from '../display';

const ID = '0b6f3c2e-8a1d-4e5f-9c7b-1a2b3c4d5e6f';

describe('Bataille contre le Czar : écrans', () => {
	it('sablier : minutes et secondes, jamais négatif', () => {
		expect(clockLabel(245)).toBe('4:05');
		expect(clockLabel(0.2)).toBe('0:01');
		expect(clockLabel(-3)).toBe('0:00');
		expect(secondsLeft('2026-12-13T10:08:00Z', Date.parse('2026-12-13T10:00:00Z'))).toBe(480);
		expect(secondsLeft('2026-12-13T10:00:00Z', Date.parse('2026-12-13T10:01:00Z'))).toBe(0);
		expect(secondsLeft(null, 0)).toBe(0);
	});

	it('barre de vie : part bornée, pleine avant le départ', () => {
		expect(hpFraction(87, 130)).toBeCloseTo(0.669, 3);
		expect(hpFraction(null, null)).toBe(1);
		expect(hpFraction(-1, 130)).toBe(0);
	});

	it('furieux sous 25 % de PV, jamais à 0', () => {
		expect(isFurious(33, 130)).toBe(false);
		expect(isFurious(32, 130)).toBe(true);
		expect(isFurious(0, 130)).toBe(false);
		expect(moodOf('running', null, 10, 130)).toBe('furious');
		expect(moodOf('running', null, 100, 130)).toBe('calm');
		expect(moodOf('finished', 'victory', 0, 130)).toBe('beaten');
		expect(moodOf('finished', 'defeat', 14, 130)).toBe('proud');
	});

	it('phrase après un coup : furieux au passage du seuil, sinon de temps en temps', () => {
		expect(lineAfterHit(33, 32, 130, 0.9)).toBe(CZAR_LINES.furious);
		expect(lineAfterHit(100, 99, 130, 0.9)).toBeNull();
		expect(lineAfterHit(100, 99, 130, 0)).toBe(CZAR_LINES.hits[0]);
		expect(lineAfterHit(6, 5, 130, 0.01)).toBe(CZAR_LINES.lastBreath);
		// Le coup fatal : l'écran de victoire parle
		expect(lineAfterHit(1, 0, 130, 0)).toBeNull();
	});

	it('PV prévus et Galopins prêts', () => {
		expect(plannedHp(26, 5)).toBe(130);
		expect(fightersLabel(1)).toBe('1 Galopin prêt');
		expect(fightersLabel(12)).toBe('12 Galopins prêts');
	});

	it('message de refus : le serveur prime, 401 = déconnecté', () => {
		expect(czarFailureMessage(409, { error: 'La bataille est finie' }, 'eleve')).toBe(
			'La bataille est finie'
		);
		expect(czarFailureMessage(401, { error: 'x' }, 'prof')).toMatch(/Session expirée/);
		expect(czarFailureMessage(500, null, 'eleve')).toMatch(/réessaie/);
	});

	it('partie ouverte dans la classe : lue dans un 409, lien vers son tableau', () => {
		const czar = openGameOf({ error: 'x', openGame: { kind: 'czar', id: ID } });
		expect(czar).toEqual({ kind: 'czar', id: ID });
		expect(czar && openGameHref(czar)).toBe(`/dashboard/teacher/czar/${ID}`);
		expect(czar && openGameLabel(czar)).toBe('Aller à la bataille');
		const race = openGameOf({ openGame: { kind: 'grand_prix', id: ID } });
		expect(race && openGameHref(race)).toBe(`/dashboard/teacher/grand-prix/${ID}`);
		expect(openGameOf({ openGame: { kind: 'autre', id: ID } })).toBeNull();
		expect(openGameOf({ openGame: { kind: 'czar', id: '../../admin' } })).toBeNull();
		expect(openGameOf({ openGame: { kind: 'czar', id: '-'.repeat(36) } })).toBeNull();
		expect(openGameOf(null)).toBeNull();
	});
});
