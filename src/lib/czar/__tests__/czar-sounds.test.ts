import { describe, it, expect } from 'vitest';
import {
	CLINK_GAP_MS,
	COUNTDOWN_STEP_MS,
	HIT_GAP_MS,
	TICK_FROM_SECONDS,
	ambienceOf,
	createCzarSoundDirector
} from '../czar-sounds';

// Constantes
const T0 = 1_000_000;

describe('Bataille contre le Czar : ambiance sonore (chef d’orchestre)', () => {
	it('attente : un « tchink » quand un bouclier arrive, au plus un par intervalle', () => {
		const director = createCzarSoundDirector();
		expect(director.joined(T0)).toEqual([{ sound: 'clink', delayMs: 0 }]);
		expect(director.joined(T0 + 50)).toEqual([]);
		expect(director.joined(T0 + CLINK_GAP_MS - 1)).toEqual([]);
		expect(director.joined(T0 + CLINK_GAP_MS)).toEqual([{ sound: 'clink', delayMs: 0 }]);
	});

	it('départ : trois coups de tambour au rythme du 3, 2, 1, puis le cor sur « En garde ! »', () => {
		expect(createCzarSoundDirector().start()).toEqual([
			{ sound: 'drum', delayMs: 0 },
			{ sound: 'drum', delayMs: COUNTDOWN_STEP_MS },
			{ sound: 'drum', delayMs: 2 * COUNTDOWN_STEP_MS },
			{ sound: 'horn', delayMs: 3 * COUNTDOWN_STEP_MS }
		]);
	});

	it('coup juste : un coup sourd, ou un tintement pour une étoile, au plus un par intervalle', () => {
		const director = createCzarSoundDirector();
		expect(director.hit(false, T0)).toEqual([{ sound: 'hit', delayMs: 0 }]);
		// Toute une classe qui répond juste : un seul son
		expect(director.hit(true, T0 + 10)).toEqual([]);
		expect(director.hit(false, T0 + HIT_GAP_MS - 1)).toEqual([]);
		expect(director.hit(true, T0 + HIT_GAP_MS)).toEqual([{ sound: 'star', delayMs: 0 }]);
	});

	it('passage sous 25 % : tonnerre et grognement, une seule fois (au passage)', () => {
		const director = createCzarSoundDirector();
		expect(director.threshold(26, 25, 100)).toEqual([]);
		expect(director.threshold(25, 24, 100)).toEqual([
			{ sound: 'thunder', delayMs: 0 },
			{ sound: 'growl', delayMs: 350 }
		]);
		// Déjà furieux : plus rien
		expect(director.threshold(24, 20, 100)).toEqual([]);
	});

	it('dernière poignée (moins de 8 %) : un roulement de tambour au passage', () => {
		const director = createCzarSoundDirector();
		expect(director.threshold(9, 8, 100)).toEqual([]);
		expect(director.threshold(8, 7, 100)).toEqual([{ sound: 'roll', delayMs: 0 }]);
		expect(director.threshold(7, 3, 100)).toEqual([]);
	});

	it('les deux seuils franchis d’un coup (annonce perdue) : tonnerre, puis roulement après', () => {
		const cues = createCzarSoundDirector().threshold(30, 5, 100);
		expect(cues.map((c) => c.sound)).toEqual(['thunder', 'growl', 'roll']);
		expect(cues[2].delayMs).toBeGreaterThan(cues[1].delayMs);
	});

	it('coup fatal : aucun son de seuil, la fin s’en charge', () => {
		expect(createCzarSoundDirector().threshold(30, 0, 100)).toEqual([]);
	});

	it('sablier : un tic-tac par seconde sur les 15 dernières, jamais deux fois la même', () => {
		const director = createCzarSoundDirector();
		expect(director.clock(TICK_FROM_SECONDS + 0.5)).toEqual([]);
		expect(director.clock(TICK_FROM_SECONDS)).toEqual([{ sound: 'tick', delayMs: 0 }]);
		// Horloge relue deux fois par seconde
		expect(director.clock(TICK_FROM_SECONDS - 0.4)).toEqual([]);
		expect(director.clock(TICK_FROM_SECONDS - 1)).toEqual([{ sound: 'tick', delayMs: 0 }]);
		expect(director.clock(0.6)).toEqual([{ sound: 'tick', delayMs: 0 }]);
		// Sablier vide : silence (le ricanement vient de la fin)
		expect(director.clock(0)).toEqual([]);
	});

	it('victoire : fracas, puis clameur et fanfare', () => {
		expect(createCzarSoundDirector().finish('victory')).toEqual([
			{ sound: 'fall', delayMs: 0 },
			{ sound: 'roar', delayMs: 400 },
			{ sound: 'fanfare', delayMs: 900 }
		]);
	});

	it('sablier vide ou bataille arrêtée avec des PV : le Czar ricane', () => {
		expect(createCzarSoundDirector().finish('defeat')).toEqual([{ sound: 'laugh', delayMs: 0 }]);
	});

	it('la fin ne sonne qu’une fois (annonce et relecture arrivent toutes les deux)', () => {
		const director = createCzarSoundDirector();
		expect(director.finish('defeat')).toHaveLength(1);
		expect(director.finish('defeat')).toEqual([]);
	});
});

describe('Bataille contre le Czar : fond sonore', () => {
	it('vent et tambours pendant la bataille, plus forts quand le Czar est furieux', () => {
		expect(ambienceOf('lobby', 100, 100, null)).toBe('off');
		// Compte à rebours : les tambours du départ seuls
		expect(ambienceOf('running', 100, 100, '2')).toBe('off');
		expect(ambienceOf('running', 100, 100, null)).toBe('calm');
		expect(ambienceOf('running', 20, 100, null)).toBe('furious');
		expect(ambienceOf('finished', 0, 100, null)).toBe('off');
	});
});
