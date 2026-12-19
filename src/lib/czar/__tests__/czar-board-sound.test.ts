import { describe, it, expect } from 'vitest';
import type { CzarAudio } from '../czar-audio';
import type { CzarAmbience, CzarSoundCue } from '../czar-sounds';
import { COUNTDOWN_STEP_MS, HIT_GAP_MS } from '../czar-sounds';
import { createCzarBoardSound } from '../czar-board-sound';

// Types
interface FakeAudio extends CzarAudio {
	log: string[];
	played: CzarSoundCue[];
	enabled: boolean | null;
	ambience: CzarAmbience | null;
}

interface FakeStorage {
	values: Map<string, string>;
	getItem(key: string): string | null;
	setItem(key: string, value: string): void;
}

// Functions
function fakeAudio(): FakeAudio {
	const audio: FakeAudio = {
		log: [],
		played: [],
		enabled: null,
		ambience: null,
		unlock: () => audio.log.push('unlock'),
		setEnabled: (enabled) => {
			audio.enabled = enabled;
			audio.log.push(`enabled:${enabled}`);
		},
		setAmbience: (ambience) => {
			audio.ambience = ambience;
			audio.log.push(`ambience:${ambience}`);
		},
		play: (cues) => {
			audio.played.push(...cues);
			if (cues.length > 0) audio.log.push(`play:${cues.map((c) => c.sound).join(',')}`);
		},
		cancelPending: () => audio.log.push('cancel'),
		dispose: () => audio.log.push('dispose')
	};
	return audio;
}

function fakeStorage(initial: Record<string, string> = {}): FakeStorage {
	const values = new Map(Object.entries(initial));
	return {
		values,
		getItem: (key) => values.get(key) ?? null,
		setItem: (key, value) => void values.set(key, value)
	};
}

function fakeTarget() {
	const listeners = new Map<string, Set<() => void>>();
	return {
		listeners,
		addEventListener(type: string, listener: () => void) {
			if (!listeners.has(type)) listeners.set(type, new Set());
			listeners.get(type)?.add(listener);
		},
		removeEventListener(type: string, listener: () => void) {
			listeners.get(type)?.delete(listener);
		},
		fire(type: string) {
			for (const listener of listeners.get(type) ?? []) listener();
		}
	};
}

function setup(stored: Record<string, string> = {}) {
	const audio = fakeAudio();
	const storage = fakeStorage(stored);
	const target = fakeTarget();
	let clock = 1_000_000;
	const sound = createCzarBoardSound({
		createAudio: () => audio,
		storage: () => storage,
		now: () => clock
	});
	return {
		audio,
		storage,
		target,
		sound,
		advance: (ms: number) => (clock += ms)
	};
}

describe('Bataille contre le Czar : son du tableau (vrai tableau et démonstration)', () => {
	it('au montage : réglage « Son » lu (actif par défaut), fond déjà demandé appliqué', () => {
		const { audio, sound, target } = setup();
		sound.setAmbience('calm');
		expect(sound.mount(target)).toBe(true);
		expect(audio.enabled).toBe(true);
		expect(audio.ambience).toBe('calm');
	});

	it('réglage « Son coupé » retenu : lu au montage', () => {
		const { audio, sound, target, storage } = setup();
		sound.mount(target);
		expect(sound.toggle()).toBe(false);
		const key = [...storage.values.keys()][0];
		const again = setup({ [key]: storage.values.get(key) ?? '' });
		expect(again.sound.mount(again.target)).toBe(false);
		expect(again.audio.enabled).toBe(false);
		expect(audio.log).toContain('unlock');
	});

	it('premier geste (clic ou touche) : le son se déverrouille', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		target.fire('pointerdown');
		target.fire('keydown');
		expect(audio.log.filter((e) => e === 'unlock')).toHaveLength(2);
	});

	it('démontage : écouteurs retirés, lecteur libéré, plus aucun son', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.unmount();
		expect(target.listeners.get('pointerdown')?.size ?? 0).toBe(0);
		expect(target.listeners.get('keydown')?.size ?? 0).toBe(0);
		expect(audio.log).toContain('dispose');
		const before = audio.played.length;
		sound.start();
		expect(audio.played).toHaveLength(before);
	});

	it('monté deux fois : un seul lecteur, une seule paire d’écouteurs', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.mount(target);
		expect(audio.log.filter((e) => e === 'dispose')).toHaveLength(1);
		expect(target.listeners.get('pointerdown')?.size).toBe(1);
		expect(target.listeners.get('keydown')?.size).toBe(1);
	});

	it('avant le montage : rien ne sonne, rien ne casse', () => {
		const { audio, sound } = setup();
		sound.joined();
		sound.start();
		sound.hit(true, 10, 9, 10);
		sound.finish('victory');
		expect(audio.played).toEqual([]);
	});

	it('bouclier qui arrive : « tchink »', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.joined();
		expect(audio.played).toEqual([{ sound: 'clink', delayMs: 0 }]);
	});

	it('départ : tambours du 3, 2, 1 et cor', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.start();
		expect(audio.played.map((c) => c.sound)).toEqual(['drum', 'drum', 'drum', 'horn']);
		expect(audio.played.at(-1)?.delayMs).toBe(3 * COUNTDOWN_STEP_MS);
	});

	it('coups : un son par intervalle, et le tonnerre au passage sous 25 %', () => {
		const { audio, sound, target, advance } = setup();
		sound.mount(target);
		sound.hit(false, 100, 99, 100);
		sound.hit(true, 99, 98, 100);
		expect(audio.played.map((c) => c.sound)).toEqual(['hit']);
		advance(HIT_GAP_MS);
		sound.hit(true, 26, 24, 100);
		expect(audio.played.map((c) => c.sound)).toEqual(['hit', 'star', 'thunder', 'growl']);
	});

	it('seuils rattrapés par une relecture : sans son de coup', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.threshold(30, 5, 100);
		expect(audio.played.map((c) => c.sound)).toEqual(['thunder', 'growl', 'roll']);
	});

	it('tic-tac : dernières secondes, une fois par seconde', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.clock(40);
		sound.clock(10.2);
		sound.clock(10.1);
		sound.clock(9.5);
		expect(audio.played.map((c) => c.sound)).toEqual(['tick', 'tick']);
	});

	it('fin : les sons en attente se taisent, puis la fin sonne une seule fois', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.finish('victory');
		sound.finish('victory');
		expect(audio.log.filter((e) => e.startsWith('play') || e === 'cancel')).toEqual([
			'cancel',
			'play:fall,roar,fanfare',
			'cancel'
		]);
	});

	it('sablier vide : le ricanement', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.finish('defeat');
		expect(audio.played.map((c) => c.sound)).toEqual(['laugh']);
	});

	it('rejouer (démonstration) : une nouvelle bataille sonne de nouveau sa fin', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.finish('defeat');
		sound.reset();
		sound.finish('victory');
		expect(audio.played.map((c) => c.sound)).toEqual(['laugh', 'fall', 'roar', 'fanfare']);
	});

	it('« Son » : bascule, retenu, déverrouille et règle le lecteur', () => {
		const { audio, sound, target, storage } = setup();
		sound.mount(target);
		expect(sound.toggle()).toBe(false);
		expect(audio.enabled).toBe(false);
		expect([...storage.values.values()]).toEqual(['off']);
		expect(sound.toggle()).toBe(true);
		expect(audio.enabled).toBe(true);
		expect([...storage.values.values()]).toEqual(['on']);
	});

	it('silence : les sons en attente se taisent (bataille abandonnée)', () => {
		const { audio, sound, target } = setup();
		sound.mount(target);
		sound.silence();
		expect(audio.log).toContain('cancel');
	});
});
