/**
 * Suivi des Web Vitals : INP et CLS ne partent qu'une fois par valeur.
 *
 * INP et CLS sont envoyés au passage de la page en arrière-plan. Avant, la
 * même valeur repartait à CHAQUE passage, dès que la fenêtre anti-doublon de
 * 5 minutes était écoulée : un onglet laissé ouvert plusieurs jours renvoyait
 * le même INP des dizaines de fois (prod, octobre 2026 : « INP 1688ms » ×28,
 * un seul élève, une seule page). Les comptes d'INP de `error_logs` étaient
 * gonflés d'autant.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import {
	captureError,
	flushErrors,
	initWebVitals,
	noteNavigationEnd,
	noteNavigationStart,
	noteWebVitalsRoute,
	sendSamplesToServer
} from '../errorMonitoring';
import type { WebVitalSample } from '../web-vitals-mesures';

// Le module garde ses empreintes anti-doublon d'un test à l'autre
// (`vi.resetModules` ne le recharge pas en mode navigateur) : chaque test
// a ses propres valeurs.

/** Les messages réellement envoyés à l'API */
let sent: string[] = [];
/** Les corps complets envoyés (adresse, contexte) */
let bodies: { message: string; url: string; context?: Record<string, unknown> }[] = [];

/** Les mesures remises à l'envoi vers notre serveur (table des mesures) */
let samples: WebVitalSample[] = [];
const sendSamples = (batch: WebVitalSample[]) => {
	samples.push(...batch);
};

/** Rappels des PerformanceObserver, par type observé */
const observers = new Map<string, (list: { getEntries: () => unknown[] }) => void>();

let visibility: DocumentVisibilityState = 'visible';

class FakeObserver {
	static supportedEntryTypes = ['layout-shift', 'event', 'paint', 'navigation'];
	private callback: (list: { getEntries: () => unknown[] }) => void;
	constructor(callback: (list: { getEntries: () => unknown[] }) => void) {
		this.callback = callback;
	}
	observe(options: { type: string }) {
		observers.set(options.type, this.callback);
	}
	disconnect() {}
}

function emit(type: string, entries: unknown[]) {
	observers.get(type)?.({ getEntries: () => entries });
}

/** Un aller-retour de l'onglet en arrière-plan, puis l'envoi */
async function hideAndShow() {
	visibility = 'hidden';
	document.dispatchEvent(new Event('visibilitychange'));
	visibility = 'visible';
	document.dispatchEvent(new Event('visibilitychange'));
	await flushErrors();
}

/** Laisse passer la fenêtre anti-doublon (5 minutes) et la limite par minute */
function waitSixMinutes() {
	vi.advanceTimersByTime(6 * 60 * 1000);
}

beforeEach(() => {
	vi.useFakeTimers();
	sent = [];
	bodies = [];
	samples = [];
	observers.clear();
	vi.stubGlobal('PerformanceObserver', FakeObserver);
	vi.stubGlobal(
		'fetch',
		vi.fn(async (_url: string, init?: { body?: string }) => {
			const body = JSON.parse(init?.body ?? '{}');
			sent.push(body.message);
			bodies.push(body);
			return new Response(null, { status: 200 });
		})
	);
	Object.defineProperty(document, 'visibilityState', {
		configurable: true,
		get: () => visibility
	});
	initWebVitals({ sendSamples });
});

afterEach(() => {
	window.dispatchEvent(new Event('beforeunload')); // remet initWebVitals à zéro
	vi.unstubAllGlobals();
	vi.useRealTimers();
});

describe('Web Vitals — INP et CLS une fois par valeur', () => {
	it("n'envoie pas deux fois le même INP, même après 5 minutes", async () => {
		emit('event', [{ duration: 616, interactionId: 1 }]);
		await hideAndShow();
		waitSixMinutes();
		await hideAndShow();
		waitSixMinutes();
		await hideAndShow();

		expect(sent).toEqual(['Web Vital INP: 616ms (threshold: 200ms)']);
	});

	it('envoie le nouvel INP quand une interaction plus lente survient', async () => {
		emit('event', [{ duration: 650, interactionId: 1 }]);
		await hideAndShow();
		waitSixMinutes();
		emit('event', [{ duration: 800, interactionId: 2 }]);
		await hideAndShow();

		expect(sent).toEqual([
			'Web Vital INP: 650ms (threshold: 200ms)',
			'Web Vital INP: 800ms (threshold: 200ms)'
		]);
	});

	it("n'envoie pas deux fois le même CLS, même après 5 minutes", async () => {
		emit('layout-shift', [{ hadRecentInput: false, value: 0.3 }]);
		await hideAndShow();
		waitSixMinutes();
		await hideAndShow();

		expect(sent).toEqual(['Web Vital CLS: 0.300 (threshold: 0.1)']);
	});

	it('renvoie au passage suivant un INP abandonné par la limite par minute', async () => {
		// 10 erreurs par minute au plus : la limite est atteinte avant l'INP
		for (let i = 0; i < 10; i++) captureError(`Erreur de remplissage ${i}`);
		emit('event', [{ duration: 1234, interactionId: 1 }]);
		await hideAndShow();
		expect(sent).not.toContain('Web Vital INP: 1234ms (threshold: 200ms)');

		vi.advanceTimersByTime(61 * 1000);
		await hideAndShow();

		expect(sent).toContain('Web Vital INP: 1234ms (threshold: 200ms)');
	});
});

describe('Web Vitals — INP compté sur les seules interactions', () => {
	it("n'envoie rien pour un événement lent qui n'est pas une interaction", async () => {
		emit('event', [{ duration: 1500, interactionId: 0, name: 'pointerover', startTime: 1 }]);
		await hideAndShow();

		expect(sent).toEqual([]);
	});

	it("rattache l'INP à la page où l'interaction a commencé", async () => {
		const initial = window.location.href;
		try {
			history.pushState(null, '', '/atelier-inp-test');
			const start = new PointerEvent('pointerdown', { bubbles: true });
			window.dispatchEvent(start);
			history.pushState(null, '', '/dashboard-inp-test');
			emit('event', [
				{ duration: 1700, interactionId: 41, name: 'pointerup', startTime: start.timeStamp + 3 }
			]);
			await hideAndShow();
		} finally {
			history.replaceState(null, '', initial);
		}

		expect(sent).toEqual(['Web Vital INP: 1700ms (threshold: 200ms)']);
		expect(new URL(bodies[0].url).pathname).toBe('/atelier-inp-test');
	});

	it("joint le type d'événement et la cible, sans aria-label ni contenu saisi", async () => {
		const button = document.createElement('button');
		button.setAttribute('aria-label', "Sélectionner l'élève Léa Martin");
		button.id = 'zoom-avant';
		emit('event', [
			{ duration: 1900, interactionId: 42, name: 'click', startTime: 1, target: button }
		]);
		await hideAndShow();

		expect(bodies[0].context).toMatchObject({
			event_name: 'click',
			target: 'button#zoom-avant'
		});
	});

	it('ne garde plus les écouteurs de début après le beforeunload', async () => {
		const initial = window.location.href;
		try {
			// beforeunload (sortie annulée) puis nouvelle initialisation
			window.dispatchEvent(new Event('beforeunload'));
			initWebVitals();
			history.pushState(null, '', '/atelier-inp-reinit');
			const start = new KeyboardEvent('keydown', { bubbles: true });
			window.dispatchEvent(start);
			history.pushState(null, '', '/dashboard-inp-reinit');
			emit('event', [
				{ duration: 1800, interactionId: 43, name: 'keydown', startTime: start.timeStamp }
			]);
			await hideAndShow();
		} finally {
			history.replaceState(null, '', initial);
		}

		expect(sent).toEqual(['Web Vital INP: 1800ms (threshold: 200ms)']);
		expect(new URL(bodies[0].url).pathname).toBe('/atelier-inp-reinit');
	});
});

describe('Web Vitals — mesures gardées chez nous', () => {
	it('remet les mesures de chargement, même bonnes, sur la route de la page', async () => {
		noteWebVitalsRoute('/(public)/automaths');
		emit('navigation', [{ responseStart: 120, requestStart: 100 }]);
		emit('paint', [{ name: 'first-contentful-paint', startTime: 800 }]);
		emit('largest-contentful-paint', [{ startTime: 1200 }]);
		await hideAndShow();

		expect(samples).toEqual([
			{ route: '/(public)/automaths', metric: 'TTFB', value: 120 },
			{ route: '/(public)/automaths', metric: 'FCP', value: 800 },
			{ route: '/(public)/automaths', metric: 'LCP', value: 1200 },
			{ route: '/(public)/automaths', metric: 'CLS', value: 0 }
		]);
		// Sous les seuils : rien dans le journal des erreurs
		expect(sent).toEqual([]);
	});

	// Écart L213 : base lente → chargements lents → un envoi au journal par élève, qui
	// chargeait encore la base. Ces mesures sont déjà toutes dans la table des mesures.
	it('une mauvaise mesure de chargement va à la table des mesures, pas au journal', async () => {
		noteWebVitalsRoute('/(public)/automaths');
		emit('navigation', [{ responseStart: 2500, requestStart: 100 }]);
		emit('paint', [{ name: 'first-contentful-paint', startTime: 3900 }]);
		emit('largest-contentful-paint', [{ startTime: 4321 }]);
		await hideAndShow();

		expect(samples).toEqual(
			expect.arrayContaining([
				{ route: '/(public)/automaths', metric: 'TTFB', value: 2500 },
				{ route: '/(public)/automaths', metric: 'FCP', value: 3900 },
				{ route: '/(public)/automaths', metric: 'LCP', value: 4321 }
			])
		);
		expect(sent).toEqual([]);
	});

	it('un mauvais INP part encore aux deux endroits, avec son détail au journal', async () => {
		noteWebVitalsRoute('/(public)/automaths');
		emit('event', [{ duration: 1555, interactionId: 51, name: 'click', startTime: 1 }]);
		await hideAndShow();

		expect(samples).toContainEqual({ route: '/(public)/automaths', metric: 'INP', value: 1555 });
		expect(sent).toEqual(['Web Vital INP: 1555ms (threshold: 200ms)']);
		expect(bodies[0].context).toMatchObject({ event_name: 'click' });
	});

	it('rattache l’INP à la route où l’interaction a commencé', async () => {
		noteWebVitalsRoute('/(public)/atelier');
		const start = new PointerEvent('pointerdown', { bubbles: true });
		window.dispatchEvent(start);
		noteWebVitalsRoute('/(protected)/dashboard');
		emit('event', [
			{ duration: 96, interactionId: 51, name: 'pointerup', startTime: start.timeStamp + 3 }
		]);
		await hideAndShow();

		expect(samples).toContainEqual({ route: '/(public)/atelier', metric: 'INP', value: 96 });
	});

	it('CLS : la pire rafale de décalages, sur la page courante', async () => {
		noteWebVitalsRoute('/(public)/automaths');
		emit('layout-shift', [
			{ hadRecentInput: false, value: 0.04, startTime: 1000 },
			{ hadRecentInput: false, value: 0.02, startTime: 1400 },
			{ hadRecentInput: true, value: 0.5, startTime: 1500 },
			{ hadRecentInput: false, value: 0.03, startTime: 9000 }
		]);
		await hideAndShow();

		expect(samples).toEqual([{ route: '/(public)/automaths', metric: 'CLS', value: 0.06 }]);
	});

	it('ne remet pas deux fois les mêmes mesures', async () => {
		noteWebVitalsRoute('/(public)/automaths');
		emit('largest-contentful-paint', [{ startTime: 1200 }]);
		await hideAndShow();
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'LCP')).toHaveLength(1);
		expect(samples.filter((sample) => sample.metric === 'CLS')).toHaveLength(1);
	});

	it('ne remet rien pour une page d’admin', async () => {
		noteWebVitalsRoute('/(protected)/dashboard/admin/errors');
		emit('largest-contentful-paint', [{ startTime: 1200 }]);
		await hideAndShow();

		expect(samples).toEqual([]);
	});
});

describe('Web Vitals — envoi à notre serveur', () => {
	const batch: WebVitalSample[] = [{ route: '/(public)', metric: 'LCP', value: 1200 }];

	it('part par sendBeacon, en JSON, sans second envoi', async () => {
		const beacon = vi.spyOn(navigator, 'sendBeacon').mockReturnValue(true);

		sendSamplesToServer(batch);

		expect(beacon).toHaveBeenCalledTimes(1);
		const [url, blob] = beacon.mock.calls[0] as [string, Blob];
		expect(url).toBe('/api/web-vitals');
		expect(blob.type).toBe('application/json');
		expect(JSON.parse(await blob.text()).samples).toEqual(batch);
		expect(fetch).not.toHaveBeenCalled();
		beacon.mockRestore();
	});

	it.each([
		['refusé', () => false],
		[
			'en erreur',
			() => {
				throw new Error('SecurityError');
			}
		]
	])('sendBeacon %s : un seul envoi par fetch', (_cas, behaviour) => {
		const beacon = vi.spyOn(navigator, 'sendBeacon').mockImplementation(behaviour);

		sendSamplesToServer(batch);

		expect(fetch).toHaveBeenCalledTimes(1);
		expect(vi.mocked(fetch).mock.calls[0][0]).toBe('/api/web-vitals');
		beacon.mockRestore();
	});
});

describe('Web Vitals — temps des changements de page (NAV)', () => {
	// Horloge et frames sous le contrôle des minuteurs simulés
	beforeEach(() => {
		vi.spyOn(performance, 'now').mockImplementation(() => Date.now());
		vi.stubGlobal('requestAnimationFrame', (callback: FrameRequestCallback) =>
			setTimeout(() => callback(Date.now()), 16)
		);
	});

	afterEach(() => {
		vi.restoreAllMocks();
	});

	/** Rendu suivant : la frame, puis la fin de la frame */
	async function paint() {
		await vi.advanceTimersByTimeAsync(20);
	}

	/** Un changement de page complet, de `from` à `to`, rendu compris */
	async function navigate(fromPath: string, toPath: string, routeId: string) {
		noteNavigationStart(fromPath, toPath, false);
		vi.advanceTimersByTime(400);
		noteWebVitalsRoute(routeId);
		noteNavigationEnd(routeId, fromPath, toPath);
		await paint();
	}

	it('remet le temps d’un changement de page, sur la route de la page affichée', async () => {
		noteWebVitalsRoute('/(public)');
		await navigate('/', '/atelier', '/(public)/atelier');
		await hideAndShow();

		const navs = samples.filter((sample) => sample.metric === 'NAV');
		expect(navs).toHaveLength(1);
		expect(navs[0].route).toBe('/(public)/atelier');
		// 400 ms jusqu'à la page montée, puis la frame qui la peint
		expect(navs[0].value).toBeGreaterThanOrEqual(400);
		expect(navs[0].value).toBeLessThan(450);
	});

	it('une seule mesure NAV par visite', async () => {
		noteWebVitalsRoute('/(public)');
		await navigate('/', '/atelier', '/(public)/atelier');
		await navigate('/atelier', '/automaths', '/(public)/automaths');
		await navigate('/automaths', '/grapheur', '/(public)/grapheur');
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toHaveLength(1);
	});

	it('seule l’adresse change (onglet, ancre) : rien', async () => {
		noteWebVitalsRoute('/(public)/atelier');
		await navigate('/atelier', '/atelier', '/(public)/atelier');
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toEqual([]);
	});

	it('départ suivi d’un changement de la seule adresse : le départ en attente est effacé', async () => {
		noteWebVitalsRoute('/(public)/atelier');
		// Changement vers une autre page, annulé par la page (aucune fin)
		noteNavigationStart('/atelier', '/automaths', false);
		// Puis un changement d'ancre ; puis une fin arrivée sans départ
		noteNavigationStart('/atelier', '/atelier', false);
		noteNavigationEnd('/(public)/grapheur', '/atelier', '/grapheur');
		await paint();
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toEqual([]);
	});

	it('page quittée (lien vers un autre site, rechargement) : rien', async () => {
		noteWebVitalsRoute('/(public)/atelier');
		noteNavigationStart('/atelier', '/automaths', true);
		noteWebVitalsRoute('/(public)/automaths');
		noteNavigationEnd('/(public)/automaths', '/atelier', '/automaths');
		await paint();
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toEqual([]);
	});

	it('arrivée sur le site : pas de mesure NAV (le chargement a LCP, FCP, TTFB)', async () => {
		noteWebVitalsRoute('/(public)');
		noteNavigationEnd('/(public)', null, '/');
		await paint();
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toEqual([]);
	});

	it('onglet passé en arrière-plan avant l’affichage : la mesure n’est pas envoyée', async () => {
		noteWebVitalsRoute('/(public)');
		noteNavigationStart('/', '/atelier', false);
		await hideAndShow();
		noteWebVitalsRoute('/(public)/atelier');
		noteNavigationEnd('/(public)/atelier', '/', '/atelier');
		await paint();
		await hideAndShow();

		expect(samples.filter((sample) => sample.metric === 'NAV')).toEqual([]);
	});
});
