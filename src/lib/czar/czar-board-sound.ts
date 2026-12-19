/**
 * Bataille contre le Czar — le son du tableau, en un seul endroit
 * ===============================================================
 *
 * Le vrai tableau et la démonstration (`/dev/czar-demo`) sonnent pareil, sans
 * copie : ce module tient le lecteur (`czar-audio.ts`), le chef d'orchestre
 * (`czar-sounds.ts`) et le réglage « Son » commun avec le Grand Prix. Les pages
 * ne disent que ce qui arrive (un bouclier, un coup, la fin…).
 */
import { createCzarAudio, type CzarAudio } from './czar-audio.ts';
import {
	createCzarSoundDirector,
	type CzarAmbience,
	type CzarSoundDirector
} from './czar-sounds.ts';
import type { CzarResult } from './rules.ts';
// Un seul réglage « Son » pour les deux jeux du tableau (phase 0 du 2026-12-19)
import {
	browserStorage,
	readSoundEnabled,
	writeSoundEnabled
} from '#lib/grand-prix/race-sounds.ts';

// Types
/** Stockage du réglage « Son » (`localStorage`) */
type PreferenceStorage = Pick<Storage, 'getItem' | 'setItem'>;

/** Ce qui reçoit le premier geste de la page (la fenêtre) */
export interface GestureTarget {
	addEventListener(type: 'pointerdown' | 'keydown', listener: () => void): void;
	removeEventListener(type: 'pointerdown' | 'keydown', listener: () => void): void;
}

export interface CzarBoardSoundOptions {
	createAudio?: () => CzarAudio;
	storage?: () => PreferenceStorage | null;
	now?: () => number;
}

export interface CzarBoardSound {
	/** Lit le réglage, crée le lecteur, écoute le premier geste ; rend le réglage lu */
	mount(target: GestureTarget): boolean;
	/** Écouteurs retirés, lecteur libéré */
	unmount(): void;
	/** Bascule « Son » / « Son coupé », retenu ; rend le nouveau réglage */
	toggle(): boolean;
	/** À appeler sur un geste de l'utilisateur (le navigateur l'exige) */
	unlock(): void;
	/** Fond sonore ; retenu s'il arrive avant le montage */
	setAmbience(ambience: CzarAmbience): void;
	/** Un bouclier arrive */
	joined(): void;
	/** Départ : tambours, cor */
	start(): void;
	/** Un coup juste : son du coup, puis les seuils franchis */
	hit(star: boolean, before: number, after: number, maxHp: number): void;
	/** Seuils franchis sans coup montré (relecture) */
	threshold(before: number, after: number, maxHp: number): void;
	/** Secondes restantes : tic-tac de la fin */
	clock(secondsLeft: number): void;
	/** Fin : les sons en attente se taisent, puis la fin sonne (une fois) */
	finish(result: CzarResult): void;
	/** Les sons en attente se taisent (bataille abandonnée) */
	silence(): void;
	/** Nouvelle bataille sur la même page (démonstration : « Rejouer ») */
	reset(): void;
}

// Functions
export function createCzarBoardSound(options: CzarBoardSoundOptions = {}): CzarBoardSound {
	const makeAudio = options.createAudio ?? createCzarAudio;
	const storage = options.storage ?? browserStorage;
	const now = options.now ?? Date.now;
	let director: CzarSoundDirector = createCzarSoundDirector();
	let audio: CzarAudio | null = null;
	let enabled = true;
	let ambience: CzarAmbience = 'off';
	let target: GestureTarget | null = null;
	// Page rechargée en pleine bataille : le premier clic, quel qu'il soit, rend le son
	const unlockAudio = () => audio?.unlock();

	return {
		mount(gestures) {
			// Monté deux fois : l'ancien lecteur et ses écouteurs partent d'abord
			this.unmount();
			enabled = readSoundEnabled(storage());
			audio = makeAudio();
			audio.setEnabled(enabled);
			audio.setAmbience(ambience);
			target = gestures;
			target.addEventListener('pointerdown', unlockAudio);
			target.addEventListener('keydown', unlockAudio);
			return enabled;
		},
		unmount() {
			target?.removeEventListener('pointerdown', unlockAudio);
			target?.removeEventListener('keydown', unlockAudio);
			target = null;
			audio?.dispose();
			audio = null;
		},
		toggle() {
			enabled = !enabled;
			writeSoundEnabled(storage(), enabled);
			audio?.unlock();
			audio?.setEnabled(enabled);
			return enabled;
		},
		unlock: () => audio?.unlock(),
		setAmbience(value) {
			ambience = value;
			audio?.setAmbience(value);
		},
		joined: () => audio?.play(director.joined(now())),
		start: () => audio?.play(director.start()),
		hit(star, before, after, maxHp) {
			audio?.play(director.hit(star, now()));
			audio?.play(director.threshold(before, after, maxHp));
		},
		threshold: (before, after, maxHp) => audio?.play(director.threshold(before, after, maxHp)),
		clock: (secondsLeft) => audio?.play(director.clock(secondsLeft)),
		finish(result) {
			audio?.cancelPending();
			audio?.play(director.finish(result));
		},
		silence: () => audio?.cancelPending(),
		reset() {
			audio?.cancelPending();
			director = createCzarSoundDirector();
		}
	};
}
