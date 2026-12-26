import { afterEach, beforeEach, describe, it, expect, vi } from 'vitest';
import type { RaceAudio } from '../race-audio';
import type { SoundCue } from '../race-sounds';
import { COUNTDOWN_STEP_MS } from '../race-sounds';
import type { RaceStanding } from '../rules';
import {
	CELEBRATION_MS,
	GALLOP_MS,
	LOBBY_COMMENTARY,
	RaceBoardShow,
	START_COMMENTARY,
	type GestureTarget
} from '../race-board-show.svelte';

// Types
interface FakeAudio extends RaceAudio {
	log: string[];
	played: SoundCue[];
}

// Functions
function fakeAudio(): FakeAudio {
	const audio: FakeAudio = {
		log: [],
		played: [],
		unlock: () => audio.log.push('unlock'),
		setEnabled: (enabled) => audio.log.push(`enabled:${enabled}`),
		setCrowd: (on) => audio.log.push(`crowd:${on}`),
		play: (cues) => {
			audio.played.push(...cues);
			if (cues.length > 0) audio.log.push(`play:${cues.map((c) => c.sound).join(',')}`);
		},
		cancelPending: () => audio.log.push('cancel'),
		dispose: () => audio.log.push('dispose')
	};
	return audio;
}

function fakeWindow(): GestureTarget & { listeners: Map<string, () => void> } {
	const listeners = new Map<string, () => void>();
	return {
		listeners,
		addEventListener: (type, listener) => listeners.set(type, listener),
		removeEventListener: (type) => listeners.delete(type)
	};
}

function setup(stored: string | null = null) {
	const audio = fakeAudio();
	const values = new Map<string, string>(stored ? [['grand-prix-son', stored]] : []);
	const storage = {
		getItem: (key: string) => values.get(key) ?? null,
		setItem: (key: string, value: string) => values.set(key, value)
	};
	let clock = 1_000_000;
	const show = new RaceBoardShow({
		createAudio: () => audio,
		storage: () => storage,
		now: () => (clock += 5000)
	});
	const target = fakeWindow();
	show.mount(target);
	return { show, audio, values, target };
}

const COURSE = { format: 'teams' as const, riders: [] };
const lane = (teamIndex: number, strides: number, finishLine = 10): RaceStanding => ({
	teamIndex,
	strides,
	finishLine
});

describe('Grand Prix : mise en scène du tableau (commune au vrai tableau et à la démonstration)', () => {
	beforeEach(() => vi.useFakeTimers());
	afterEach(() => vi.useRealTimers());

	it('réglage « Son » lu au montage, basculé et retenu ; premier geste = son débloqué', () => {
		const { show, audio, values, target } = setup('off');
		expect(show.soundEnabled).toBe(false);
		expect(audio.log).toContain('enabled:false');
		target.listeners.get('pointerdown')?.();
		expect(audio.log).toContain('unlock');
		show.toggleSound();
		expect(show.soundEnabled).toBe(true);
		expect(values.get('grand-prix-son')).toBe('on');
		show.unmount();
		expect(target.listeners.size).toBe(0);
		expect(audio.log.at(-1)).toBe('dispose');
	});

	it('départ : commentaire, foule debout, « 3, 2, 1, Partez ! » puis plus rien, bips et trompette', () => {
		const { show, audio } = setup();
		expect(show.commentary).toBe(LOBBY_COMMENTARY);
		show.start('teams', [0, 1], () => true);
		expect(show.commentary).toBe(START_COMMENTARY);
		expect(show.crowd).not.toBeNull();
		expect(show.hasCrowd).toBe(true);
		expect(audio.played.map((c) => c.sound)).toEqual(['beep', 'beep', 'beep', 'start']);
		vi.advanceTimersByTime(0);
		expect(show.countdown).toBe('3');
		vi.advanceTimersByTime(3 * COUNTDOWN_STEP_MS);
		expect(show.countdown).toBe('Partez !');
		vi.advanceTimersByTime(COUNTDOWN_STEP_MS);
		expect(show.countdown).toBeNull();
	});

	it('course finie pendant le compte à rebours : le compte s’arrête', () => {
		const { show } = setup();
		let running = true;
		show.start('teams', [0, 1], () => running);
		vi.advanceTimersByTime(0);
		running = false;
		show.finish(COURSE, null, 'running');
		vi.advanceTimersByTime(2 * COUNTDOWN_STEP_MS);
		expect(show.countdown).toBeNull();
	});

	it('foulée : le cheval galope un instant ; prise de tête et dernière ligne droite commentées', () => {
		const { show, audio } = setup();
		show.start('teams', [0, 1], () => true);
		show.stride(COURSE, [lane(0, 1), lane(1, 0)], 0);
		expect(show.galloping.has(0)).toBe(true);
		// Premier en tête : pas d'annonce « prend la tête »
		expect(show.commentary).toBe(START_COMMENTARY);
		vi.advanceTimersByTime(GALLOP_MS);
		expect(show.galloping.has(0)).toBe(false);

		show.stride(COURSE, [lane(0, 1), lane(1, 2)], 1);
		expect(show.commentary).toBe('Sinusborg prend la tête !');
		expect(audio.played.some((c) => c.sound === 'cheer')).toBe(true);

		show.stride(COURSE, [lane(0, 1), lane(1, 8)], 1);
		expect(show.commentary).toBe('Dernière ligne droite pour Sinusborg !');
	});

	it('arrivée en direct : clameur une seule fois (annonce en double), fête puis podium', () => {
		const { show, audio } = setup();
		show.start('teams', [0, 1], () => true);
		show.finish(COURSE, 1, 'running');
		show.finish(COURSE, 1, 'finished');
		expect(audio.played.filter((c) => c.sound === 'roar')).toHaveLength(1);
		expect(show.commentary).toBe('Sinusborg franchit la ligne en tête !');
		expect(show.celebrating).toBe(true);
		vi.advanceTimersByTime(CELEBRATION_MS);
		expect(show.celebrating).toBe(false);
	});

	it('arrêt sans gagnant : « Course arrêtée. », ni clameur ni fête', () => {
		const { show, audio } = setup();
		show.start('teams', [0, 1], () => true);
		show.finish(COURSE, null, 'running');
		expect(show.commentary).toBe('Course arrêtée.');
		expect(audio.played.some((c) => c.sound === 'roar')).toBe(false);
		expect(show.celebrating).toBe(false);
	});

	it('« Rejouer » : tout revient comme à l’ouverture, les sons en attente se taisent', () => {
		const { show, audio } = setup();
		show.start('teams', [0, 1], () => true);
		show.stride(COURSE, [lane(0, 1), lane(1, 0)], 0);
		show.finish(COURSE, 0, 'running');
		show.reset();
		expect(audio.log.at(-1)).toBe('cancel');
		expect(show.commentary).toBe(LOBBY_COMMENTARY);
		expect(show.crowd).toBeNull();
		expect(show.hasCrowd).toBe(false);
		expect(show.celebrating).toBe(false);
		expect(show.galloping.size).toBe(0);
		// La première tête de la course suivante n'est pas une « prise de tête »
		show.start('teams', [0, 1], () => true);
		show.stride(COURSE, [lane(0, 0), lane(1, 1)], 1);
		expect(show.commentary).toBe(START_COMMENTARY);
	});

	it('un élève arrive dans la salle d’attente : sabots au pas, espacés', () => {
		const { show, audio } = setup();
		show.joined();
		show.joined();
		// L'horloge du décor avance de 5 s à chaque lecture : le second passe aussi
		expect(audio.played.filter((c) => c.sound === 'arrival')).toHaveLength(2);
	});

	it('fond de foule retenu avant le montage, appliqué au lecteur', () => {
		const audio = fakeAudio();
		const show = new RaceBoardShow({ createAudio: () => audio, storage: () => null });
		show.setCrowdNoise(true);
		show.mount(fakeWindow());
		expect(audio.log).toContain('crowd:true');
	});
});
