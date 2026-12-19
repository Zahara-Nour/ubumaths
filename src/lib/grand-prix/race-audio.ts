/**
 * Grand Prix de Phynances — lecteur de l'ambiance sonore (Web Audio)
 * ==================================================================
 *
 * Joue ce que décide `race-sounds.ts`, sur le tableau projeté seulement.
 * Enregistrements CC0 (crédits : static/sounds/grand-prix/CREDITS.txt), chargés
 * à l'ouverture du tableau ; les bips du compte à rebours sont synthétisés.
 *
 * Les navigateurs ne jouent un son qu'après un geste : `unlock()` est appelée
 * au clic (« Lancer », bouton du son, ou tout clic sur la page). Onglet caché :
 * silence, et rien ne s'accumule pour plus tard. Sans Web Audio, ou si un
 * fichier ne se décode pas, ce son-là manque et la course continue.
 */
import type { RaceSound, SoundCue } from './race-sounds.ts';

// Types
type FileSound = Exclude<RaceSound, 'beep'> | 'crowd';

export interface RaceAudio {
	/** À appeler depuis un geste de l'utilisateur (clic) */
	unlock(): void;
	setEnabled(enabled: boolean): void;
	/** Fond de foule en boucle, pendant la course */
	setCrowd(on: boolean): void;
	play(cues: readonly SoundCue[]): void;
	/** Course arrêtée ou abandonnée pendant le compte à rebours : les sons en attente se taisent */
	cancelPending(): void;
	dispose(): void;
}

// Constantes
const BASE_PATH = '/sounds/grand-prix';
const FILES: Record<FileSound, string> = {
	arrival: 'arrivee.m4a',
	start: 'depart.m4a',
	hooves: 'sabots.m4a',
	cheer: 'hourra.m4a',
	roar: 'clameur.m4a',
	fanfare: 'fanfare.m4a',
	crowd: 'fond.m4a'
};
/** Volumes relatifs (fichiers normalisés à la même crête) */
const GAINS: Record<FileSound, number> = {
	arrival: 0.5,
	start: 0.7,
	hooves: 0.35,
	cheer: 0.8,
	roar: 0.9,
	fanfare: 0.55,
	crowd: 0.18
};
/** Une foulée : un court extrait des sabots, pris au hasard dans l'enregistrement */
const HOOVES_SLICE_S = 0.9;
const FADE_S = 0.04;
const CROWD_FADE_S = 1.2;
/** Coupure du son : fondu très court, pour ne pas claquer */
const MUTE_FADE_S = 0.08;
const BEEP_HZ = 660;
const BEEP_S = 0.18;
const BEEP_GAIN = 0.15;

// Functions
function createContext(): AudioContext | null {
	if (typeof window === 'undefined') return null;
	// Safari : ancien constructeur préfixé
	type AudioContextGlobals = typeof globalThis & {
		AudioContext?: typeof AudioContext;
		webkitAudioContext?: typeof AudioContext;
	};
	const globals = globalThis as AudioContextGlobals;
	const Constructor = globals.AudioContext ?? globals.webkitAudioContext;
	if (!Constructor) return null;
	try {
		return new Constructor();
	} catch {
		return null;
	}
}

async function loadBuffer(context: AudioContext, file: string): Promise<AudioBuffer | null> {
	try {
		const response = await fetch(`${BASE_PATH}/${file}`);
		if (!response.ok) return null;
		return await context.decodeAudioData(await response.arrayBuffer());
	} catch {
		return null;
	}
}

export function createRaceAudio(): RaceAudio {
	const context = createContext();
	const buffers = new Map<FileSound, AudioBuffer>();
	const timers = new Set<ReturnType<typeof setTimeout>>();
	let master: GainNode | null = null;
	let crowd: { source: AudioBufferSourceNode; gain: GainNode } | null = null;
	let enabled = true;
	let crowdWanted = false;
	let disposed = false;

	if (context) {
		master = context.createGain();
		// Clameur, fanfare et fond ensemble : le limiteur évite la saturation dans la salle
		const limiter = context.createDynamicsCompressor();
		limiter.threshold.value = -6;
		limiter.ratio.value = 12;
		master.connect(limiter).connect(context.destination);
		for (const [name, file] of Object.entries(FILES) as Array<[FileSound, string]>) {
			void loadBuffer(context, file).then((buffer) => {
				if (!buffer || disposed) return;
				buffers.set(name, buffer);
				// Le fond attendait son fichier
				if (name === 'crowd') syncCrowd();
			});
		}
	}

	/** Le son peut-il sortir maintenant ? (jamais en différé : onglet caché = rien) */
	function audible(): boolean {
		return (
			!disposed &&
			enabled &&
			context?.state === 'running' &&
			typeof document !== 'undefined' &&
			document.visibilityState === 'visible'
		);
	}

	function playBeep() {
		if (!context || !master) return;
		const start = context.currentTime;
		const oscillator = context.createOscillator();
		const gain = context.createGain();
		oscillator.type = 'triangle';
		oscillator.frequency.setValueAtTime(BEEP_HZ, start);
		gain.gain.setValueAtTime(0, start);
		gain.gain.linearRampToValueAtTime(BEEP_GAIN, start + 0.01);
		gain.gain.exponentialRampToValueAtTime(0.0001, start + BEEP_S);
		oscillator.connect(gain).connect(master);
		oscillator.start(start);
		oscillator.stop(start + BEEP_S);
	}

	function playFile(name: FileSound) {
		const buffer = buffers.get(name);
		if (!context || !master || !buffer) return;
		const start = context.currentTime;
		const source = context.createBufferSource();
		const gain = context.createGain();
		source.buffer = buffer;
		source.connect(gain).connect(master);
		if (name === 'hooves') {
			// Extrait au hasard, fondu aux deux bouts : chaque foulée sonne un peu autrement
			const offset = Math.random() * Math.max(0, buffer.duration - HOOVES_SLICE_S);
			gain.gain.setValueAtTime(0, start);
			gain.gain.linearRampToValueAtTime(GAINS.hooves, start + FADE_S);
			gain.gain.setValueAtTime(GAINS.hooves, start + HOOVES_SLICE_S - FADE_S);
			gain.gain.linearRampToValueAtTime(0, start + HOOVES_SLICE_S);
			source.start(start, offset, HOOVES_SLICE_S);
			return;
		}
		gain.gain.setValueAtTime(GAINS[name], start);
		source.start(start);
	}

	function playNow(sound: RaceSound) {
		if (!audible()) return;
		try {
			if (sound === 'beep') playBeep();
			else playFile(sound);
		} catch {
			// Son impossible : la course continue en silence
		}
	}

	function stopCrowd() {
		if (!crowd || !context) return;
		const { source, gain } = crowd;
		crowd = null;
		try {
			const now = context.currentTime;
			gain.gain.cancelScheduledValues(now);
			gain.gain.setValueAtTime(gain.gain.value, now);
			gain.gain.linearRampToValueAtTime(0, now + CROWD_FADE_S);
			source.stop(now + CROWD_FADE_S);
		} catch {
			// Déjà arrêté
		}
	}

	/** Le fond suit l'état voulu, le réglage, et l'onglet visible */
	function syncCrowd() {
		const shouldPlay = crowdWanted && audible() && buffers.has('crowd');
		if (!shouldPlay) {
			stopCrowd();
			return;
		}
		if (crowd || !context || !master) return;
		try {
			const source = context.createBufferSource();
			const gain = context.createGain();
			source.buffer = buffers.get('crowd') ?? null;
			source.loop = true;
			const now = context.currentTime;
			gain.gain.setValueAtTime(0, now);
			gain.gain.linearRampToValueAtTime(GAINS.crowd, now + CROWD_FADE_S);
			source.connect(gain).connect(master);
			source.start(now);
			crowd = { source, gain };
		} catch {
			crowd = null;
		}
	}

	function onVisibility() {
		syncCrowd();
	}

	/** Coupé : même ce qui joue déjà se tait */
	function applyMasterGain() {
		if (!context || !master) return;
		const now = context.currentTime;
		master.gain.cancelScheduledValues(now);
		master.gain.setValueAtTime(master.gain.value, now);
		master.gain.linearRampToValueAtTime(enabled ? 1 : 0, now + MUTE_FADE_S);
	}

	function clearTimers() {
		for (const timer of timers) clearTimeout(timer);
		timers.clear();
	}

	if (typeof document !== 'undefined') {
		document.addEventListener('visibilitychange', onVisibility);
	}

	return {
		unlock() {
			// Safari peut laisser le contexte « interrupted » (veille, onglet caché)
			if (!context || context.state === 'running' || context.state === 'closed') return;
			context
				.resume()
				.then(syncCrowd)
				.catch(() => {});
		},
		setEnabled(value) {
			enabled = value;
			applyMasterGain();
			syncCrowd();
		},
		setCrowd(on) {
			crowdWanted = on;
			syncCrowd();
		},
		play(cues) {
			for (const cue of cues) {
				if (cue.delayMs <= 0) {
					playNow(cue.sound);
					continue;
				}
				const timer = setTimeout(() => {
					timers.delete(timer);
					playNow(cue.sound);
				}, cue.delayMs);
				timers.add(timer);
			}
		},
		cancelPending: clearTimers,
		dispose() {
			disposed = true;
			clearTimers();
			stopCrowd();
			if (typeof document !== 'undefined') {
				document.removeEventListener('visibilitychange', onVisibility);
			}
			void context?.close().catch(() => {});
		}
	};
}
