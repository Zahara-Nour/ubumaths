/**
 * Bataille contre le Czar — lecteur de l'ambiance sonore (Web Audio)
 * ==================================================================
 *
 * Joue ce que décide `czar-sounds.ts`, sur le tableau projeté seulement.
 * Enregistrements CC0 (crédits : static/sounds/czar/CREDITS.txt ; clameur et
 * fanfare sont celles du Grand Prix), chargés à l'ouverture du tableau ; le
 * tic-tac du sablier est synthétisé. Même mécanique que le lecteur du Grand Prix
 * (`grand-prix/race-audio.ts`).
 *
 * Les navigateurs ne jouent un son qu'après un geste : `unlock()` est appelée
 * au clic. Onglet caché : silence, et rien ne s'accumule pour plus tard. Sans
 * Web Audio, ou si un fichier ne se décode pas, ce son-là manque et la bataille
 * continue.
 */
import type { CzarAmbience, CzarSound, CzarSoundCue } from './czar-sounds.ts';

// Types
type FileSound = Exclude<CzarSound, 'tick'>;
type LoopSound = 'wind' | 'drums';

export interface CzarAudio {
	/** À appeler depuis un geste de l'utilisateur (clic) */
	unlock(): void;
	setEnabled(enabled: boolean): void;
	/** Fond de vent et de tambours ; plus fort et plus rapide quand le Czar est furieux */
	setAmbience(ambience: CzarAmbience): void;
	play(cues: readonly CzarSoundCue[]): void;
	/** Bataille finie ou abandonnée pendant le compte à rebours : les sons en attente se taisent */
	cancelPending(): void;
	dispose(): void;
}

interface Loop {
	source: AudioBufferSourceNode;
	gain: GainNode;
}

// Constantes
const CZAR_PATH = '/sounds/czar';
const GRAND_PRIX_PATH = '/sounds/grand-prix';
const FILES: Record<FileSound | LoopSound, string> = {
	clink: `${CZAR_PATH}/bouclier.m4a`,
	drum: `${CZAR_PATH}/tambour.m4a`,
	horn: `${CZAR_PATH}/cor.m4a`,
	hit: `${CZAR_PATH}/coup.m4a`,
	star: `${CZAR_PATH}/etoile.m4a`,
	thunder: `${CZAR_PATH}/tonnerre.m4a`,
	growl: `${CZAR_PATH}/grognement.m4a`,
	roll: `${CZAR_PATH}/roulement.m4a`,
	fall: `${CZAR_PATH}/fracas.m4a`,
	laugh: `${CZAR_PATH}/ricanement.m4a`,
	roar: `${GRAND_PRIX_PATH}/clameur.m4a`,
	fanfare: `${GRAND_PRIX_PATH}/fanfare.m4a`,
	wind: `${CZAR_PATH}/vent.m4a`,
	drums: `${CZAR_PATH}/tambours.m4a`
};
/** Volumes relatifs (fichiers normalisés à la même crête) */
const GAINS: Record<FileSound, number> = {
	clink: 0.45,
	drum: 0.8,
	horn: 0.7,
	hit: 0.4,
	star: 0.35,
	thunder: 0.9,
	growl: 0.8,
	roll: 0.7,
	fall: 0.85,
	laugh: 0.85,
	roar: 0.8,
	fanfare: 0.55
};
/** Fond : volume et vitesse de chaque boucle, calme ou furieux */
const AMBIENCE: Record<
	Exclude<CzarAmbience, 'off'>,
	Record<LoopSound, { gain: number; rate: number }>
> = {
	calm: { wind: { gain: 0.16, rate: 1 }, drums: { gain: 0.12, rate: 1 } },
	furious: { wind: { gain: 0.3, rate: 1 }, drums: { gain: 0.2, rate: 1.3 } }
};
const LOOPS: readonly LoopSound[] = ['wind', 'drums'];
const LOOP_FADE_S = 1.2;
/** Coupure du son : fondu très court, pour ne pas claquer */
const MUTE_FADE_S = 0.08;
const TICK_HZ = 1500;
const TICK_S = 0.05;
const TICK_GAIN = 0.12;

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

async function loadBuffer(context: AudioContext, url: string): Promise<AudioBuffer | null> {
	try {
		const response = await fetch(url);
		if (!response.ok) return null;
		return await context.decodeAudioData(await response.arrayBuffer());
	} catch {
		return null;
	}
}

export function createCzarAudio(): CzarAudio {
	const context = createContext();
	const buffers = new Map<FileSound | LoopSound, AudioBuffer>();
	const timers = new Set<ReturnType<typeof setTimeout>>();
	const loops = new Map<LoopSound, Loop>();
	let master: GainNode | null = null;
	let enabled = true;
	let ambience: CzarAmbience = 'off';
	let tickHigh = true;
	let disposed = false;

	if (context) {
		master = context.createGain();
		// Tonnerre, grognement et fond ensemble : le limiteur évite la saturation dans la salle
		const limiter = context.createDynamicsCompressor();
		limiter.threshold.value = -6;
		limiter.ratio.value = 12;
		master.connect(limiter).connect(context.destination);
		for (const [name, url] of Object.entries(FILES) as Array<[FileSound | LoopSound, string]>) {
			void loadBuffer(context, url).then((buffer) => {
				if (!buffer || disposed) return;
				buffers.set(name, buffer);
				// Le fond attendait son fichier
				if (name === 'wind' || name === 'drums') syncAmbience();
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

	/** Tic-tac : deux notes qui alternent, très courtes */
	function playTick() {
		if (!context || !master) return;
		const start = context.currentTime;
		const oscillator = context.createOscillator();
		const gain = context.createGain();
		oscillator.type = 'square';
		oscillator.frequency.setValueAtTime(tickHigh ? TICK_HZ : TICK_HZ * 0.75, start);
		tickHigh = !tickHigh;
		gain.gain.setValueAtTime(TICK_GAIN, start);
		gain.gain.exponentialRampToValueAtTime(0.0001, start + TICK_S);
		oscillator.connect(gain).connect(master);
		oscillator.start(start);
		oscillator.stop(start + TICK_S);
	}

	function playFile(name: FileSound) {
		const buffer = buffers.get(name);
		if (!context || !master || !buffer) return;
		const source = context.createBufferSource();
		const gain = context.createGain();
		source.buffer = buffer;
		gain.gain.setValueAtTime(GAINS[name], context.currentTime);
		source.connect(gain).connect(master);
		source.start(context.currentTime);
	}

	function playNow(sound: CzarSound) {
		if (!audible()) return;
		try {
			if (sound === 'tick') playTick();
			else playFile(sound);
		} catch {
			// Son impossible : la bataille continue en silence
		}
	}

	function stopLoop(name: LoopSound) {
		const loop = loops.get(name);
		if (!loop || !context) return;
		loops.delete(name);
		try {
			const now = context.currentTime;
			loop.gain.gain.cancelScheduledValues(now);
			loop.gain.gain.setValueAtTime(loop.gain.gain.value, now);
			loop.gain.gain.linearRampToValueAtTime(0, now + LOOP_FADE_S);
			loop.source.stop(now + LOOP_FADE_S);
		} catch {
			// Déjà arrêté
		}
	}

	/** Le fond suit l'ambiance voulue, le réglage, et l'onglet visible */
	function syncAmbience() {
		for (const name of LOOPS) {
			const buffer = buffers.get(name);
			if (ambience === 'off' || !audible() || !buffer || !context || !master) {
				stopLoop(name);
				continue;
			}
			const target = AMBIENCE[ambience][name];
			const now = context.currentTime;
			try {
				const playing = loops.get(name);
				if (playing) {
					// Calme ↔ furieux : la boucle change de volume et de vitesse sans s'arrêter
					playing.gain.gain.cancelScheduledValues(now);
					playing.gain.gain.setValueAtTime(playing.gain.gain.value, now);
					playing.gain.gain.linearRampToValueAtTime(target.gain, now + LOOP_FADE_S);
					playing.source.playbackRate.cancelScheduledValues(now);
					playing.source.playbackRate.setValueAtTime(playing.source.playbackRate.value, now);
					playing.source.playbackRate.linearRampToValueAtTime(target.rate, now + LOOP_FADE_S);
					continue;
				}
				const source = context.createBufferSource();
				const gain = context.createGain();
				source.buffer = buffer;
				source.loop = true;
				source.playbackRate.setValueAtTime(target.rate, now);
				gain.gain.setValueAtTime(0, now);
				gain.gain.linearRampToValueAtTime(target.gain, now + LOOP_FADE_S);
				source.connect(gain).connect(master);
				source.start(now);
				loops.set(name, { source, gain });
			} catch {
				loops.delete(name);
			}
		}
	}

	function onVisibility() {
		syncAmbience();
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
				.then(syncAmbience)
				.catch(() => {});
		},
		setEnabled(value) {
			enabled = value;
			applyMasterGain();
			syncAmbience();
		},
		setAmbience(value) {
			if (value === ambience) return;
			ambience = value;
			syncAmbience();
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
			for (const name of LOOPS) stopLoop(name);
			if (typeof document !== 'undefined') {
				document.removeEventListener('visibilitychange', onVisibility);
			}
			void context?.close().catch(() => {});
		}
	};
}
