import type { Page } from '@playwright/test';

/**
 * Sons joués par le tableau du Grand Prix, relevés à l'écran (vraie course et démonstration)
 * ==========================================================================================
 *
 * Un espion posé sur Web Audio (`addInitScript(spyOnSounds)`) relève chaque son joué ;
 * `playedSounds` le reconnaît à la durée de son fichier (`beep` : un oscillateur).
 */

// Types
interface PlayedSound {
	kind: 'osc' | 'buffer';
	duration: number;
	loop: boolean;
}

// Constantes
/** Durée (s) de chaque fichier de static/sounds/grand-prix : l'espion reconnaît le son par elle */
const SOUND_DURATIONS = {
	arrival: 1.0,
	start: 5.3,
	fanfare: 8.4,
	cheer: 3.1,
	roar: 9.9,
	crowd: 24,
	hooves: 6.4
};

// Functions
/** Relève chaque son joué par la page (oscillateur ou fichier), dans `window.__playedSounds` */
export function spyOnSounds(): void {
	const played: PlayedSound[] = [];
	(window as unknown as { __playedSounds: PlayedSound[] }).__playedSounds = played;
	const bufferStart = AudioBufferSourceNode.prototype.start;
	AudioBufferSourceNode.prototype.start = function (...args: Parameters<typeof bufferStart>) {
		played.push({ kind: 'buffer', duration: this.buffer?.duration ?? 0, loop: this.loop });
		return bufferStart.apply(this, args);
	};
	const oscillatorStart = OscillatorNode.prototype.start;
	OscillatorNode.prototype.start = function (...args: Parameters<typeof oscillatorStart>) {
		played.push({ kind: 'osc', duration: 0, loop: false });
		return oscillatorStart.apply(this, args);
	};
}

export async function playedSounds(page: Page): Promise<string[]> {
	const played = await page.evaluate(
		() => (window as unknown as { __playedSounds?: PlayedSound[] }).__playedSounds ?? []
	);
	return played.map((p) => {
		if (p.kind === 'osc') return 'beep';
		const name = Object.entries(SOUND_DURATIONS).find(
			([, seconds]) => Math.abs(seconds - p.duration) < 0.15
		)?.[0];
		return `${name ?? `?${p.duration.toFixed(2)}`}${p.loop ? ' (boucle)' : ''}`;
	});
}
