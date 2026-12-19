/**
 * Cache élève : une donnée arrivée à échéance est relue toute seule (écart L43).
 *
 * Comportement suivi par David le 2026-11-28 :
 * - à l'échéance (10 min), le cache relit les récompenses et les avertissements
 *   déjà lus ;
 * - l'écran garde l'ancienne valeur jusqu'à l'arrivée de la nouvelle, jamais rien ;
 * - un onglet caché ne relit pas : il relit quand l'élève revient dessus.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { flushSync } from 'svelte';
import { StudentDashboardCache } from '../studentDashboardCache.svelte.ts';
import type { StudentRewards, StudentWarnings } from '#lib/types/student-cache.ts';

vi.mock('$app/env', () => ({ browser: true, building: false, dev: true, version: '1' }));

// Constantes
const MINUTE = 60 * 1000;
const AVANT: StudentRewards = { gidouilles: 10, bonus: 0, vip_cards: {} };
const APRES: StudentRewards = { gidouilles: 15, bonus: 0, vip_cards: {} };
const AVERTISSEMENTS: StudentWarnings = { counts: { C: 1, M: 0, R: 0, T: 0 }, warnings: [] };
const originalFetch = globalThis.fetch;

// Functions
function reponse(body: object): Response {
	return { ok: true, json: () => Promise.resolve(body) } as Response;
}

/** Simule un onglet caché ou visible, et prévient le cache comme le navigateur. */
function onglet(etat: 'hidden' | 'visible') {
	Object.defineProperty(document, 'visibilityState', { value: etat, configurable: true });
	document.dispatchEvent(new Event('visibilitychange'));
}

/** Laisse passer la lecture simulée (promesses) puis met l'écran à jour. */
async function laisserLire() {
	await vi.advanceTimersByTimeAsync(0);
	flushSync();
}

describe('cache élève : relecture à l’échéance', () => {
	let cache: StudentDashboardCache;
	let vu: StudentRewards | null | undefined;
	let stop: () => void;

	// Un écran qui lit les récompenses par `getRewardsSync`, comme un `$derived`.
	beforeEach(() => {
		vi.useFakeTimers();
		onglet('visible');
		globalThis.fetch = vi.fn(() => Promise.resolve(reponse({ rewards: APRES })));
		cache = new StudentDashboardCache();
		cache.hydrateRewards(AVANT);
		stop = $effect.root(() => {
			$effect(() => {
				vu = cache.getRewardsSync();
			});
		});
		flushSync();
	});
	afterEach(() => {
		stop();
		cache.destroy();
		globalThis.fetch = originalFetch;
		vi.useRealTimers();
	});

	it('témoin : avant l’échéance, rien n’est relu', async () => {
		await vi.advanceTimersByTimeAsync(9 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
		expect(vu?.gidouilles).toBe(10);
	});

	it('écart L43 : à l’échéance, les récompenses sont relues et l’écran les montre', async () => {
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith('/api/student/rewards');
		expect(vu?.gidouilles).toBe(15);
	});

	it('pendant la relecture, l’écran garde l’ancienne valeur (jamais rien)', async () => {
		globalThis.fetch = vi.fn(() => new Promise<Response>(() => {})); // ne répond jamais
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		flushSync();
		expect(vu?.gidouilles).toBe(10);
	});

	it('relecture en échec : l’écran garde l’ancienne valeur, nouvel essai une minute après', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		globalThis.fetch = vi.fn(() => Promise.reject(new Error('Network error')));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(vu?.gidouilles).toBe(10);

		globalThis.fetch = vi.fn(() => Promise.resolve(reponse({ rewards: APRES })));
		await vi.advanceTimersByTimeAsync(1 * MINUTE);
		await laisserLire();
		expect(vu?.gidouilles).toBe(15);
	});

	it('une invalidation annule la relecture programmée', async () => {
		cache.invalidateRewards();
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
	});

	it('une relecture en route ne remplace pas un gain arrivé pendant ce temps', async () => {
		let repondre: (r: Response) => void = () => {};
		globalThis.fetch = vi.fn(() => new Promise<Response>((ok) => (repondre = ok)));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		cache.updateGidouillesOptimistic(5); // gain pendant la lecture : 15
		repondre(reponse({ rewards: AVANT })); // la lecture partie avant rend 10
		await laisserLire();
		expect(vu?.gidouilles).toBe(15);
	});

	it('une seule relecture par échéance, même après plusieurs écritures', async () => {
		cache.hydrateRewards(AVANT);
		cache.updateGidouillesOptimistic(0);
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledTimes(1);
	});

	it('onglet caché : pas de relecture, puis relecture au retour sur l’onglet', async () => {
		onglet('hidden');
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();

		onglet('visible');
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledTimes(1);
		expect(vu?.gidouilles).toBe(15);
	});

	it('la relecture repart pour 10 minutes', async () => {
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		await vi.advanceTimersByTimeAsync(9 * MINUTE);
		expect(globalThis.fetch).toHaveBeenCalledTimes(1);
		await vi.advanceTimersByTimeAsync(1 * MINUTE);
		expect(globalThis.fetch).toHaveBeenCalledTimes(2);
	});

	it('avertissements déjà lus : relus à l’échéance, période comprise', async () => {
		cache.hydrateWarnings('p1', AVERTISSEMENTS);
		globalThis.fetch = vi.fn((url: string) =>
			Promise.resolve(
				url.startsWith('/api/student/warnings/')
					? reponse({ warnings: { ...AVERTISSEMENTS, counts: { C: 2, M: 0, R: 0, T: 0 } } })
					: reponse({ rewards: APRES })
			)
		) as typeof fetch;
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith('/api/student/warnings/p1');
		expect(cache.getWarningsSync('p1')?.counts.C).toBe(2);
	});
});

/** Ligne `student_buddies` telle que la rend `GET /api/student/buddy`. */
function ligneBuddy(xp: number) {
	return {
		student_id: '00000000-0000-4000-8000-000000000001',
		palotin_type: 'giron',
		xp,
		level: 2,
		current_streak: 1,
		longest_streak: 1,
		last_activity_date: null,
		xp_earned_today: 0,
		last_xp_date: null,
		themes_explored: [],
		change_count: 0,
		equipped_skin_id: null,
		constance_week_start: null,
		constance_days_this_week: 0,
		chosen_at: '2026-10-01T00:00:00.000Z',
		choice_reminder_dismissed_at: null
	};
}

describe('cache élève : le Palotin suit son échéance (écart L141)', () => {
	let cache: StudentDashboardCache;
	let xpVu: number | undefined;
	let stop: () => void;

	// Un écran qui lit le Palotin par `getBuddySync`, comme BuddyWidget.
	beforeEach(() => {
		vi.useFakeTimers();
		onglet('visible');
		globalThis.fetch = vi.fn(() => Promise.resolve(reponse({ buddy: ligneBuddy(80) })));
		cache = new StudentDashboardCache();
		cache.hydrateBuddy(ligneBuddy(50) as Parameters<typeof cache.hydrateBuddy>[0]);
		stop = $effect.root(() => {
			$effect(() => {
				xpVu = cache.getBuddySync()?.xp;
			});
		});
		flushSync();
	});
	afterEach(() => {
		stop();
		cache.destroy();
		globalThis.fetch = originalFetch;
		vi.useRealTimers();
	});

	it('témoin : avant l’échéance, rien n’est relu', async () => {
		await vi.advanceTimersByTimeAsync(9 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
		expect(xpVu).toBe(50);
	});

	it('à l’échéance, le Palotin est relu et l’écran le montre', async () => {
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith('/api/student/buddy');
		expect(xpVu).toBe(80);
	});

	it('pendant la relecture ou après un échec, l’écran garde l’ancien Palotin', async () => {
		globalThis.fetch = vi.fn(() => Promise.reject(new Error('Network error')));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(xpVu).toBe(50);

		globalThis.fetch = vi.fn(() => Promise.resolve(reponse({ buddy: ligneBuddy(80) })));
		await vi.advanceTimersByTimeAsync(1 * MINUTE);
		await laisserLire();
		expect(xpVu).toBe(80);
	});

	it('un gain arrivé pendant la relecture n’est pas écrasé', async () => {
		let repondre: (r: Response) => void = () => {};
		globalThis.fetch = vi.fn(() => new Promise<Response>((ok) => (repondre = ok)));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		cache.updateBuddyXpOptimistic(5); // 55
		repondre(reponse({ buddy: ligneBuddy(50) }));
		await laisserLire();
		expect(xpVu).toBe(55);
	});

	it('gain pendant la relecture : résultat jeté, puis le Palotin est relu', async () => {
		let repondre: (r: Response) => void = () => {};
		globalThis.fetch = vi.fn(() => new Promise<Response>((ok) => (repondre = ok)));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		cache.updateBuddyXpOptimistic(5);
		globalThis.fetch = vi.fn(() => Promise.resolve(reponse({ buddy: ligneBuddy(55) })));
		repondre(reponse({ buddy: ligneBuddy(50) }));
		await laisserLire();
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledTimes(1);
		expect(xpVu).toBe(55);
	});

	it('onglet caché : relecture au retour sur l’onglet', async () => {
		onglet('hidden');
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
		onglet('visible');
		await laisserLire();
		expect(xpVu).toBe(80);
	});

	it('une invalidation annule la relecture programmée', async () => {
		cache.invalidateBuddy();
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
	});
});
