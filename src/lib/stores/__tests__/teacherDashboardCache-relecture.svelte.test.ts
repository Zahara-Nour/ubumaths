/**
 * Cache prof : une donnée arrivée à échéance est relue toute seule (écart L141).
 *
 * Même comportement que le cache élève (écart L43, suivi par David le 2026-11-28) :
 * - à l'échéance, le cache relit les élèves (2 h), les récompenses (10 min), les
 *   avertissements d'une période (10 min) et les classes (24 h) déjà lus ;
 * - l'écran garde l'ancienne valeur jusqu'à l'arrivée de la nouvelle, jamais rien ;
 * - un onglet caché ne relit pas : il relit quand le prof revient dessus.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { flushSync } from 'svelte';
import { TeacherDashboardCache } from '../teacherDashboardCache.svelte.ts';
import type { BasicStudent, StudentWarningCounts } from '#lib/types/teacher-cache.ts';
import type { ClassWithData } from '#lib/server/students.ts';

vi.mock('$app/env', () => ({ browser: true, building: false, dev: true, version: '1' }));

// Constantes
const MINUTE = 60 * 1000;
const HEURE = 60 * MINUTE;
const CLASSE = '00000000-0000-4000-8000-0000000000c1';
const PERIODE = '00000000-0000-4000-8000-0000000000p1';
const originalFetch = globalThis.fetch;

// Functions
function reponse(body: object): Response {
	return { ok: true, json: () => Promise.resolve(body) } as Response;
}

/** Le serveur : élèves, gidouilles, avertissements et classes, selon l'adresse. */
function serveur(gidouilles: number, nomClasse = 'Seconde B', nbEleves = 3) {
	return vi.fn((url: string) => {
		if (url.endsWith('/students')) {
			return Promise.resolve(
				reponse({ students: Array.from({ length: nbEleves }, (_, i) => eleve(`s${i + 1}`)) })
			);
		}
		if (url.endsWith('/gidouilles')) {
			return Promise.resolve(
				reponse({ gidouilles: [{ student_id: 's1', gidouilles, bonus: 0, vip_cards: {} }] })
			);
		}
		if (url.includes('/warnings')) {
			return Promise.resolve(reponse({ warnings: { s1: compteurs(2) } }));
		}
		return Promise.resolve(reponse({ classes: [classe(nomClasse)] }));
	}) as unknown as typeof fetch;
}

function eleve(id: string): BasicStudent {
	return { id, firstname: 'Zoé', lastname: 'Test' } as BasicStudent;
}

function compteurs(c: number): StudentWarningCounts {
	return { C: c, M: 0, R: 0, T: 0, warnings: [] } as unknown as StudentWarningCounts;
}

function classe(name: string): ClassWithData {
	return { id: CLASSE, name, student_count: 3, schedules: [] } as unknown as ClassWithData;
}

function onglet(etat: 'hidden' | 'visible') {
	Object.defineProperty(document, 'visibilityState', { value: etat, configurable: true });
	document.dispatchEvent(new Event('visibilitychange'));
}

async function laisserLire() {
	await vi.advanceTimersByTimeAsync(0);
	flushSync();
}

describe('cache prof : relecture à l’échéance (écart L141)', () => {
	let cache: TeacherDashboardCache;
	let gidouillesVues: number | undefined;
	let stop: () => void;

	beforeEach(() => {
		vi.useFakeTimers();
		onglet('visible');
		globalThis.fetch = serveur(15);
		cache = new TeacherDashboardCache();
		cache.hydrateRewards(CLASSE, [{ id: 's1', gidouilles: 10, bonus: 0, vip_cards: {} }]);
		stop = $effect.root(() => {
			$effect(() => {
				gidouillesVues = cache.getRewardsSync(CLASSE)?.get('s1')?.gidouilles;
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
		expect(gidouillesVues).toBe(10);
	});

	it('récompenses : relues à l’échéance, l’écran les montre', async () => {
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith(`/api/classes/${CLASSE}/gidouilles`, {
			credentials: 'include'
		});
		expect(gidouillesVues).toBe(15);
	});

	it('relecture en échec : l’écran garde l’ancienne valeur, nouvel essai une minute après', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		globalThis.fetch = vi.fn(() => Promise.reject(new Error('Network error')));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(gidouillesVues).toBe(10);

		globalThis.fetch = serveur(15);
		await vi.advanceTimersByTimeAsync(1 * MINUTE);
		await laisserLire();
		expect(gidouillesVues).toBe(15);
	});

	it('une gidouille donnée pendant la relecture n’est pas écrasée', async () => {
		let repondre: (r: Response) => void = () => {};
		globalThis.fetch = vi.fn(() => new Promise<Response>((ok) => (repondre = ok)));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		cache.updateGidouillesOptimistic(CLASSE, 's1', 1); // 11
		repondre(
			reponse({ gidouilles: [{ student_id: 's1', gidouilles: 10, bonus: 0, vip_cards: {} }] })
		);
		await laisserLire();
		expect(gidouillesVues).toBe(11);
	});

	it('une invalidation annule la relecture programmée', async () => {
		cache.invalidateRewards(CLASSE);
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
	});

	it('onglet caché : pas de relecture, puis relecture au retour sur l’onglet', async () => {
		onglet('hidden');
		await vi.advanceTimersByTimeAsync(15 * MINUTE);
		expect(globalThis.fetch).not.toHaveBeenCalled();
		onglet('visible');
		await laisserLire();
		expect(gidouillesVues).toBe(15);
	});

	it('avertissements d’une période : gardés à l’échéance puis relus', async () => {
		cache.hydrateWarnings(CLASSE, PERIODE, new Map([['s1', compteurs(1)]]));
		globalThis.fetch = vi.fn(() => new Promise<Response>(() => {})); // ne répond jamais
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		expect(cache.getWarningsSync(CLASSE, PERIODE)?.get('s1')?.C).toBe(1);

		cache.destroy();
		cache = new TeacherDashboardCache();
		globalThis.fetch = serveur(15);
		cache.hydrateWarnings(CLASSE, PERIODE, new Map([['s1', compteurs(1)]]));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith(
			`/api/classes/${CLASSE}/warnings?period_id=${PERIODE}`,
			{ credentials: 'include' }
		);
		expect(cache.getWarningsSync(CLASSE, PERIODE)?.get('s1')?.C).toBe(2);
	});

	it('avertissement donné pendant la relecture : résultat jeté, puis l’entrée est relue', async () => {
		cache.invalidateRewards(CLASSE);
		cache.hydrateWarnings(CLASSE, PERIODE, new Map([['s1', compteurs(1)]]));
		let repondre: (r: Response) => void = () => {};
		globalThis.fetch = vi.fn(() => new Promise<Response>((ok) => (repondre = ok)));
		await vi.advanceTimersByTimeAsync(10 * MINUTE);
		cache.updateWarningsOptimistic(CLASSE, PERIODE, 's1', compteurs(3));
		// Le serveur, relu ensuite, a bien enregistré l'avertissement
		globalThis.fetch = vi.fn(() =>
			Promise.resolve(reponse({ warnings: { s1: compteurs(3) } }))
		) as unknown as typeof fetch;
		repondre(reponse({ warnings: { s1: compteurs(1) } })); // lecture partie avant : jetée
		await laisserLire();
		await laisserLire();
		expect(cache.getWarningsSync(CLASSE, PERIODE)?.get('s1')?.C).toBe(3);
		// L'entrée a gardé une minuterie : elle a été relue
		expect(globalThis.fetch).toHaveBeenCalledTimes(1);
	});

	it('élèves : gardés à l’échéance (2 h), sans état de chargement, puis relus', async () => {
		cache.hydrateStudents(CLASSE, [eleve('s1')]);
		globalThis.fetch = serveur(15, 'Seconde B', 3);
		await vi.advanceTimersByTimeAsync(2 * HEURE - 1);
		expect(cache.getStudentsSync(CLASSE)).toHaveLength(1);
		await vi.advanceTimersByTimeAsync(1);
		expect(cache.hasStudentsCached(CLASSE)).toBe(true);
		await laisserLire();
		expect(cache.getStudentsSync(CLASSE)).toHaveLength(3);
	});

	it('classes : gardées à l’échéance (24 h), puis relues', async () => {
		cache.hydrateAllClasses([classe('Seconde A')]);
		globalThis.fetch = serveur(15, 'Seconde B');
		await vi.advanceTimersByTimeAsync(24 * HEURE);
		await laisserLire();
		expect(globalThis.fetch).toHaveBeenCalledWith('/api/teacher/classes', {
			credentials: 'include'
		});
		expect(cache.getAllClassesSync().map((c) => c.name)).toEqual(['Seconde B']);
	});
});
