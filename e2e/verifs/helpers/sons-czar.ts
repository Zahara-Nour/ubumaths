import type { Page } from '@playwright/test';

/**
 * Sons joués par le tableau du Czar, relevés à l'écran (vraie bataille et démonstration)
 * =====================================================================================
 *
 * Un espion posé sur Web Audio (`addInitScript(spyOnSounds)`) relève chaque son joué ;
 * `playedSounds` le reconnaît à la durée de son fichier.
 */

// Types
interface PlayedSound {
	kind: 'osc' | 'buffer';
	duration: number;
	loop: boolean;
}

// Constantes
/** Durée (s) de chaque fichier joué (static/sounds/czar, clameur et fanfare du Grand Prix) */
export const SOUND_DURATIONS = {
	hit: 0.5,
	clink: 0.8,
	drum: 1.4,
	star: 1.6,
	roll: 1.71,
	laugh: 2.4,
	growl: 2.59,
	fall: 2.8,
	horn: 4.36,
	thunder: 6,
	drums: 7.27,
	fanfare: 8.4,
	roar: 9.9,
	wind: 26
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
		if (p.kind === 'osc') return 'tick';
		// Le plus proche à 0,1 s près : Firefox décode la fanfare en 8,45 s et la clameur
		// en 9,96 s (nuit du 2026-12-21), l'écart à 0,04 s près ne les reconnaissait pas
		const name = Object.entries(SOUND_DURATIONS)
			.map(([sound, seconds]) => ({ sound, gap: Math.abs(seconds - p.duration) }))
			.filter(({ gap }) => gap < 0.1)
			.sort((a, b) => a.gap - b.gap)[0]?.sound;
		return `${name ?? `?${p.duration.toFixed(2)}`}${p.loop ? ' (boucle)' : ''}`;
	});
}
