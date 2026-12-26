import { describe, it, expect } from 'vitest';
import {
	browserStorage,
	ARRIVAL_GAP_MS,
	CHEER_GAP_MS,
	COUNTDOWN_STEP_MS,
	HOOVES_GAP_MS,
	createSoundDirector,
	readSoundEnabled,
	writeSoundEnabled
} from '../race-sounds';

// Constantes
const T0 = 1_000_000;

describe('Grand Prix : ambiance sonore (chef d’orchestre)', () => {
	it('départ : trois bips au rythme du compte à rebours, puis la trompette sur « Partez ! »', () => {
		const director = createSoundDirector();
		expect(director.start()).toEqual([
			{ sound: 'beep', delayMs: 0 },
			{ sound: 'beep', delayMs: COUNTDOWN_STEP_MS },
			{ sound: 'beep', delayMs: 2 * COUNTDOWN_STEP_MS },
			{ sound: 'start', delayMs: 3 * COUNTDOWN_STEP_MS }
		]);
	});

	it('foulée : des sabots, mais jamais plus d’un bruit de sabots par intervalle', () => {
		const director = createSoundDirector();
		expect(director.stride(T0)).toEqual([{ sound: 'hooves', delayMs: 0 }]);
		// 30 élèves : plusieurs foulées par seconde, un seul bruit
		expect(director.stride(T0 + 10)).toEqual([]);
		expect(director.stride(T0 + HOOVES_GAP_MS - 1)).toEqual([]);
		expect(director.stride(T0 + HOOVES_GAP_MS)).toEqual([{ sound: 'hooves', delayMs: 0 }]);
	});

	it('moment fort (prise de tête, dernière ligne droite) : un hourra, au plus un par intervalle', () => {
		const director = createSoundDirector();
		expect(director.highlight(T0)).toEqual([{ sound: 'cheer', delayMs: 0 }]);
		expect(director.highlight(T0 + 500)).toEqual([]);
		expect(director.highlight(T0 + CHEER_GAP_MS - 1)).toEqual([]);
		expect(director.highlight(T0 + CHEER_GAP_MS)).toEqual([{ sound: 'cheer', delayMs: 0 }]);
	});

	it('les sabots ne retiennent pas les hourras, ni l’inverse', () => {
		const director = createSoundDirector();
		expect(director.stride(T0)).toHaveLength(1);
		expect(director.highlight(T0 + 1)).toHaveLength(1);
		expect(director.stride(T0 + 2)).toEqual([]);
	});

	it('un élève arrive : des sabots au pas, au plus un par intervalle (30 élèves d’un coup)', () => {
		const director = createSoundDirector();
		expect(director.joined(T0)).toEqual([{ sound: 'arrival', delayMs: 0 }]);
		expect(director.joined(T0 + 200)).toEqual([]);
		expect(director.joined(T0 + ARRIVAL_GAP_MS - 1)).toEqual([]);
		expect(director.joined(T0 + ARRIVAL_GAP_MS)).toEqual([{ sound: 'arrival', delayMs: 0 }]);
	});

	it('les arrivées ne retiennent pas les foulées', () => {
		const director = createSoundDirector();
		expect(director.joined(T0)).toHaveLength(1);
		expect(director.stride(T0 + 1)).toHaveLength(1);
	});

	it('arrivée avec un gagnant : la clameur et la fanfare', () => {
		const director = createSoundDirector();
		expect(director.finish(2)).toEqual([
			{ sound: 'roar', delayMs: 0 },
			{ sound: 'fanfare', delayMs: 0 }
		]);
	});

	it('course arrêtée sans gagnant : pas de clameur', () => {
		expect(createSoundDirector().finish(null)).toEqual([]);
	});
});

describe('Grand Prix : son activé ou coupé (réglage retenu)', () => {
	function memoryStorage(): Pick<Storage, 'getItem' | 'setItem'> {
		const values = new Map<string, string>();
		return {
			getItem: (key) => values.get(key) ?? null,
			setItem: (key, value) => void values.set(key, value)
		};
	}

	it('actif par défaut', () => {
		expect(readSoundEnabled(memoryStorage())).toBe(true);
	});

	it('coupé, il le reste d’une partie à l’autre ; réactivé, aussi', () => {
		const storage = memoryStorage();
		writeSoundEnabled(storage, false);
		expect(readSoundEnabled(storage)).toBe(false);
		writeSoundEnabled(storage, true);
		expect(readSoundEnabled(storage)).toBe(true);
	});

	it('sans stockage (navigation privée stricte) : actif, et rien ne casse', () => {
		const broken: Pick<Storage, 'getItem' | 'setItem'> = {
			getItem: () => {
				throw new Error('refusé');
			},
			setItem: () => {
				throw new Error('refusé');
			}
		};
		expect(readSoundEnabled(broken)).toBe(true);
		expect(() => writeSoundEnabled(broken, false)).not.toThrow();
		expect(readSoundEnabled(null)).toBe(true);
	});
});

describe('Grand Prix : stockage du navigateur', () => {
	it('stockage refusé (SecurityError à la lecture de localStorage) : null, sans exception', () => {
		const descriptor = Object.getOwnPropertyDescriptor(globalThis, 'localStorage');
		Object.defineProperty(globalThis, 'localStorage', {
			configurable: true,
			get() {
				throw new Error('SecurityError');
			}
		});
		try {
			expect(browserStorage()).toBeNull();
			expect(readSoundEnabled(browserStorage())).toBe(true);
		} finally {
			if (descriptor) Object.defineProperty(globalThis, 'localStorage', descriptor);
			else delete (globalThis as { localStorage?: unknown }).localStorage;
		}
	});
});
