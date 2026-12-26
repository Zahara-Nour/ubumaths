/**
 * Grand Prix de Phynances — la mise en scène du tableau, en un seul endroit
 * =========================================================================
 *
 * Le vrai tableau (`/dashboard/teacher/grand-prix/[id]`) et la démonstration
 * (`/dev/grand-prix-demo`) montrent et font entendre la même course, sans
 * copie : ce module tient le commentaire, le compte à rebours, le galop des
 * chevaux, la foule des tribunes, le son (`race-sounds.ts`, `race-audio.ts`,
 * réglage « Son » retenu) et la fête de l'arrivée. Les pages ne disent que ce
 * qui arrive (départ, foulée, arrivée) ; l'état de la course reste à elles.
 */
import { SvelteSet } from 'svelte/reactivity';
import { LAST_STRAIGHT, laneName, leaderOf, progressOf } from './display.ts';
import { createRaceAudio, type RaceAudio } from './race-audio.ts';
import { createCrowdDirector, type CrowdDirector, type CrowdScene } from './race-crowd.ts';
import {
	browserStorage,
	COUNTDOWN_STEP_MS,
	createSoundDirector,
	readSoundEnabled,
	writeSoundEnabled
} from './race-sounds.ts';
import type { RaceFormat, RaceStanding, RaceStatus } from './rules.ts';

// Types
type PreferenceStorage = Pick<Storage, 'getItem' | 'setItem'>;

/** Ce qui reçoit le premier geste de la page (la fenêtre) */
export interface GestureTarget {
	addEventListener(type: 'pointerdown' | 'keydown', listener: () => void): void;
	removeEventListener(type: 'pointerdown' | 'keydown', listener: () => void): void;
}

export interface RaceBoardShowOptions {
	createAudio?: () => RaceAudio;
	storage?: () => PreferenceStorage | null;
	now?: () => number;
}

/** Ce que la mise en scène lit de la course */
export interface RaceShowCourse {
	format: RaceFormat;
	riders: ReadonlyArray<{ teamIndex: number; raceName: string }>;
}

// Constantes
export const GALLOP_MS = 650;
export const COUNTDOWN = ['3', '2', '1', 'Partez !'] as const;
/** Fête de la foule sur la piste, avant la photo-finish */
export const CELEBRATION_MS = 4000;
export const LOBBY_COMMENTARY = 'Les chevaux entrent dans les stalles de départ…';
export const START_COMMENTARY = 'Et ils sont partis ! Répondez vite, répondez juste.';

// Classes
export class RaceBoardShow {
	commentary = $state(LOBBY_COMMENTARY);
	countdown = $state<string | null>(null);
	crowd = $state<CrowdScene | null>(null);
	/** Arrivée avec un gagnant : la piste reste le temps de la fête */
	celebrating = $state(false);
	/** Son du tableau : actif par défaut, réglage retenu (localStorage) */
	soundEnabled = $state(true);
	readonly galloping = new SvelteSet<number>();

	#makeAudio: () => RaceAudio;
	#storage: () => PreferenceStorage | null;
	#now: () => number;
	#sounds = createSoundDirector();
	#audio: RaceAudio | null = null;
	#crowdDirector: CrowdDirector | null = null;
	#crowdOn = false;
	#leader: number | null = null;
	/** Annonces déjà faites (dernière ligne droite) */
	#announced = new Set<number>();
	/** Minuteurs d'animation, annulés au démontage et à `reset` */
	#timers = new Set<ReturnType<typeof setTimeout>>();
	#target: GestureTarget | null = null;
	// Page rechargée en pleine course : le premier clic, quel qu'il soit, rend le son
	#unlockAudio = () => this.#audio?.unlock();

	constructor(options: RaceBoardShowOptions = {}) {
		this.#makeAudio = options.createAudio ?? createRaceAudio;
		this.#storage = options.storage ?? browserStorage;
		this.#now = options.now ?? Date.now;
	}

	/** La foule est-elle déjà là (départ vu, ou relecture) ? */
	get hasCrowd(): boolean {
		return this.#crowdDirector !== null;
	}

	/** Lit le réglage « Son », crée le lecteur, écoute le premier geste */
	mount(gestures: GestureTarget): void {
		this.unmount();
		this.soundEnabled = readSoundEnabled(this.#storage());
		this.#audio = this.#makeAudio();
		this.#audio.setEnabled(this.soundEnabled);
		this.#audio.setCrowd(this.#crowdOn);
		this.#target = gestures;
		gestures.addEventListener('pointerdown', this.#unlockAudio);
		gestures.addEventListener('keydown', this.#unlockAudio);
	}

	/** Écouteurs retirés, minuteurs annulés, lecteur libéré */
	unmount(): void {
		this.#target?.removeEventListener('pointerdown', this.#unlockAudio);
		this.#target?.removeEventListener('keydown', this.#unlockAudio);
		this.#target = null;
		this.#clearTimers();
		this.#audio?.dispose();
		this.#audio = null;
	}

	/** Bascule « Son » / « Son coupé », retenu */
	toggleSound(): void {
		this.soundEnabled = !this.soundEnabled;
		writeSoundEnabled(this.#storage(), this.soundEnabled);
		this.#audio?.unlock();
		this.#audio?.setEnabled(this.soundEnabled);
	}

	/** À appeler sur un geste de l'utilisateur (le navigateur l'exige) */
	unlock(): void {
		this.#audio?.unlock();
	}

	/** Fond de foule : seulement pendant la course, sur la piste */
	setCrowdNoise(on: boolean): void {
		this.#crowdOn = on;
		this.#audio?.setCrowd(on);
	}

	/** Les sons en attente se taisent (course abandonnée pendant le compte à rebours) */
	silence(): void {
		this.#audio?.cancelPending();
	}

	/** Tête de course connue à l'ouverture (page rechargée) : pas d'annonce « prend la tête » */
	setLeader(teams: readonly RaceStanding[]): void {
		this.#leader = leaderOf(teams);
	}

	/** Tribunes des écuries en course, la foule calme */
	resetCrowd(format: RaceFormat, teamIndexes: readonly number[]): void {
		this.#crowdDirector = createCrowdDirector(format, teamIndexes);
		this.crowd = this.#crowdDirector.scene();
	}

	/** Un élève arrive dans la salle d'attente (sabots au pas, espacés) */
	joined(): void {
		this.#audio?.play(this.#sounds.joined(this.#now()));
	}

	/**
	 * Départ : commentaire, foule debout, « 3, 2, 1, Partez ! » et ses bips. Le
	 * compte à rebours s'arrête si la course n'est plus en cours (`isRunning`).
	 */
	start(format: RaceFormat, teamIndexes: readonly number[], isRunning: () => boolean): void {
		this.commentary = START_COMMENTARY;
		this.resetCrowd(format, teamIndexes);
		this.crowd = this.#crowdDirector?.start() ?? this.crowd;
		COUNTDOWN.forEach((step, i) =>
			this.#later(() => {
				if (isRunning()) this.countdown = step;
			}, i * COUNTDOWN_STEP_MS)
		);
		this.#later(() => (this.countdown = null), COUNTDOWN.length * COUNTDOWN_STEP_MS);
		this.#audio?.play(this.#sounds.start());
	}

	/** Un cheval a avancé (`teams` : le classement après sa foulée) */
	stride(course: RaceShowCourse, teams: readonly RaceStanding[], teamIndex: number): void {
		const nameOf = (index: number) => laneName(course.format, index, course.riders);
		this.galloping.add(teamIndex);
		this.#later(() => this.galloping.delete(teamIndex), GALLOP_MS);
		const now = this.#now();
		this.#audio?.play(this.#sounds.stride(now));
		if (this.#crowdDirector) this.crowd = this.#crowdDirector.stride(teamIndex, now);

		const team = teams.find((t) => t.teamIndex === teamIndex);
		const newLeader = leaderOf(teams);
		let highlight = false;
		if (newLeader !== null && newLeader !== this.#leader) {
			if (this.#leader !== null) {
				this.commentary = `${nameOf(newLeader)} prend la tête !`;
				highlight = true;
				if (this.#crowdDirector) this.crowd = this.#crowdDirector.lead(newLeader, now);
			}
			this.#leader = newLeader;
		}
		if (team && progressOf(team) >= LAST_STRAIGHT && !this.#announced.has(team.teamIndex)) {
			this.#announced.add(team.teamIndex);
			this.commentary = `Dernière ligne droite pour ${nameOf(team.teamIndex)} !`;
			highlight = true;
			if (this.#crowdDirector) this.crowd = this.#crowdDirector.lastStraight(team.teamIndex);
		}
		if (highlight) this.#audio?.play(this.#sounds.highlight(now));
	}

	/**
	 * Arrivée (ou arrêt) ; `before` : l'état de la course avant. Annonce en
	 * double (arrêt du prof puis canal) : une seule clameur. Arrêt pendant le
	 * compte à rebours : ni bips ni trompette après coup.
	 */
	finish(course: RaceShowCourse, winnerTeam: number | null, before: RaceStatus): void {
		if (before !== 'finished') {
			this.#audio?.cancelPending();
			this.#audio?.play(this.#sounds.finish(winnerTeam));
			if (this.#crowdDirector) this.crowd = this.#crowdDirector.finish(winnerTeam);
			// Arrivée vue en direct : la foule fête avant la photo-finish
			if (before === 'running' && winnerTeam !== null) {
				this.celebrating = true;
				this.#later(() => (this.celebrating = false), CELEBRATION_MS);
			}
		}
		this.countdown = null;
		this.commentary =
			winnerTeam === null
				? 'Course arrêtée.'
				: `${laneName(course.format, winnerTeam, course.riders)} franchit la ligne en tête !`;
	}

	/** Nouvelle course sur la même page (démonstration : « Rejouer ») */
	reset(): void {
		this.#clearTimers();
		this.#audio?.cancelPending();
		this.#sounds = createSoundDirector();
		this.#crowdDirector = null;
		this.#leader = null;
		this.#announced.clear();
		this.galloping.clear();
		this.crowd = null;
		this.celebrating = false;
		this.countdown = null;
		this.commentary = LOBBY_COMMENTARY;
	}

	#later(action: () => void, ms: number): void {
		const timer = setTimeout(() => {
			this.#timers.delete(timer);
			action();
		}, ms);
		this.#timers.add(timer);
	}

	#clearTimers(): void {
		for (const timer of this.#timers) clearTimeout(timer);
		this.#timers.clear();
	}
}
