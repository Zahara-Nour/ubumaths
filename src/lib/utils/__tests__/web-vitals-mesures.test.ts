/**
 * Mesures de performance envoyées à notre serveur (chantier amelioration, PR 2).
 *
 * Le collecteur garde les mesures d'une visite et les envoie quand la page passe en
 * arrière-plan : toutes, bonnes ou mauvaises, rattachées à l'identifiant de route
 * (« /(public)/cours/[token] »), jamais à l'adresse réelle.
 */
import { describe, it, expect, vi } from 'vitest';
import {
	createClsTracker,
	createNavigationTimer,
	createSampleCollector,
	isMeasuredRoute,
	isPlausibleValue,
	type WebVitalSample
} from '../web-vitals-mesures.ts';

function collecteur(random?: () => number) {
	const send = vi.fn<(samples: WebVitalSample[]) => void>();
	return { send, collector: createSampleCollector(send, random) };
}

describe('isMeasuredRoute', () => {
	it.each(['/', '/(public)/cours/[token]', '/(protected)/automaths/test'])('compte %s', (route) => {
		expect(isMeasuredRoute(route)).toBe(true);
	});

	it.each([
		'/(protected)/dashboard/admin',
		'/(protected)/dashboard/admin/errors',
		'/(protected)/dev',
		'/(protected)/dev/modeles/[id]'
	])('écarte %s (admin et /dev)', (route) => {
		expect(isMeasuredRoute(route)).toBe(false);
	});

	it('ne confond pas un mot qui commence par « dev » ou « admin »', () => {
		expect(isMeasuredRoute('/(public)/developpement')).toBe(true);
		expect(isMeasuredRoute('/(public)/administration')).toBe(true);
	});

	it('écarte une route inconnue (null) ou vide', () => {
		expect(isMeasuredRoute(null)).toBe(false);
		expect(isMeasuredRoute('')).toBe(false);
	});
});

describe('isPlausibleValue', () => {
	it('accepte une durée jusqu’à dix minutes', () => {
		expect(isPlausibleValue('LCP', 0)).toBe(true);
		expect(isPlausibleValue('LCP', 600_000)).toBe(true);
	});

	it('refuse une valeur absurde, négative ou non finie', () => {
		expect(isPlausibleValue('LCP', 5_648_992)).toBe(false);
		expect(isPlausibleValue('TTFB', -1)).toBe(false);
		expect(isPlausibleValue('INP', Number.NaN)).toBe(false);
		expect(isPlausibleValue('FCP', Number.POSITIVE_INFINITY)).toBe(false);
	});

	it('borne le CLS à 100', () => {
		expect(isPlausibleValue('CLS', 0.05)).toBe(true);
		expect(isPlausibleValue('CLS', 100.5)).toBe(false);
	});
});

describe('createSampleCollector', () => {
	it('envoie les mesures de chargement, bonnes comprises, sur la route d’arrivée', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/(public)/cours/[token]');
		collector.recordLoad('TTFB', 120.4);
		collector.recordLoad('FCP', 800.6);
		collector.recordLoad('LCP', 1200);

		collector.flush();

		expect(send).toHaveBeenCalledTimes(1);
		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(public)/cours/[token]', metric: 'TTFB', value: 120 },
			{ route: '/(public)/cours/[token]', metric: 'FCP', value: 801 },
			{ route: '/(public)/cours/[token]', metric: 'LCP', value: 1200 }
		]);
	});

	it('garde le dernier LCP observé avant l’envoi', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordLoad('LCP', 900);
		collector.recordLoad('LCP', 1500);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'LCP', value: 1500 }]);
	});

	it('rattache le chargement à la page d’arrivée, même après une navigation interne', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.noteRoute('/(protected)/automaths');
		collector.recordLoad('LCP', 1000);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'LCP', value: 1000 }]);
	});

	it('arrivée sur une page sans route (404) : le chargement n’est pas reporté sur la suivante', () => {
		const { send, collector } = collecteur();
		collector.noteRoute(null);
		collector.recordLoad('LCP', 1000);
		collector.noteRoute('/(public)');

		collector.flush();

		expect(send).not.toHaveBeenCalled();
	});

	it('n’envoie le chargement qu’une fois, et ignore un LCP venu après', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordLoad('LCP', 1000);
		collector.flush();

		collector.recordLoad('LCP', 4000);
		collector.flush();

		expect(send).toHaveBeenCalledTimes(1);
	});

	it('envoie le CLS sur la page courante, arrondi au millième', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.noteRoute('/(protected)/automaths');
		collector.recordCls(0.04567);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(protected)/automaths', metric: 'CLS', value: 0.046 }
		]);
	});

	it('envoie un CLS nul : une page stable compte dans le relevé', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordCls(0);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'CLS', value: 0 }]);
	});

	it('envoie l’INP sur la route où l’interaction a commencé', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/(protected)/automaths');
		collector.recordInp(180, '/(protected)/automaths/test');

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(protected)/automaths/test', metric: 'INP', value: 180 }
		]);
	});

	it('une ligne par visite : CLS et INP ne repartent pas après un retour sur l’onglet', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordCls(0.1);
		collector.recordInp(100, '/');
		collector.flush();

		// l'élève revient, une interaction lente survient, il repart
		collector.recordCls(0.3);
		collector.recordInp(250, '/');
		collector.flush();

		expect(send).toHaveBeenCalledTimes(1);
		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/', metric: 'CLS', value: 0.1 },
			{ route: '/', metric: 'INP', value: 100 }
		]);
	});

	it('un passage en arrière-plan avant que la page soit notée ne consomme pas l’envoi', () => {
		const { send, collector } = collecteur();
		collector.recordLoad('TTFB', 90);
		collector.flush();
		expect(send).not.toHaveBeenCalled();

		collector.noteRoute('/');
		collector.recordCls(0.2);
		collector.flush();
		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/', metric: 'TTFB', value: 90 },
			{ route: '/', metric: 'CLS', value: 0.2 }
		]);
	});

	it('n’envoie rien pour une page d’admin ou de /dev', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/(protected)/dashboard/admin/errors');
		collector.recordLoad('LCP', 1000);
		collector.recordCls(0.2);
		collector.recordInp(300, '/(protected)/dev/modeles');

		collector.flush();

		expect(send).not.toHaveBeenCalled();
	});

	it('n’envoie rien tant que la route est inconnue', () => {
		const { send, collector } = collecteur();
		collector.recordLoad('LCP', 1000);
		collector.recordCls(0.2);
		collector.recordInp(300, null);

		collector.flush();

		expect(send).not.toHaveBeenCalled();
	});

	it('écarte une valeur absurde et garde les autres', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordLoad('LCP', 5_648_992);
		collector.recordLoad('TTFB', 90);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'TTFB', value: 90 }]);
	});

	it('une mesure écartée ne fait pas perdre les autres du même envoi', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordInp(900_000, '/');
		collector.recordCls(0.2);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'CLS', value: 0.2 }]);
	});
});

describe('createSampleCollector — changements de page (NAV)', () => {
	it('envoie le temps d’un changement de page, sur la page d’arrivée de ce changement', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/(protected)/dashboard');
		collector.noteRoute('/(protected)/dashboard/student/mon-travail');
		collector.recordNavigation('/(protected)/dashboard/student/mon-travail', 1200.4);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(protected)/dashboard/student/mon-travail', metric: 'NAV', value: 1200 }
		]);
	});

	it('une seule mesure NAV par visite, même après plusieurs changements de page', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordNavigation('/(public)/atelier', 300);
		collector.recordNavigation('/(public)/automaths', 900);
		collector.recordNavigation('/(protected)/grand-prix', 1500);

		collector.flush();

		const navs = send.mock.calls[0][0].filter((sample) => sample.metric === 'NAV');
		expect(navs).toHaveLength(1);
	});

	it('tire la mesure au hasard : chaque changement de page a sa chance', () => {
		// Tirage « toujours en dessous » : chaque nouveau changement remplace le précédent
		const toujours = collecteur(() => 0);
		// Tirage « jamais en dessous » : le premier reste
		const jamais = collecteur(() => 0.999);
		for (const { collector } of [toujours, jamais]) {
			collector.noteRoute('/');
			collector.recordNavigation('/(public)/atelier', 300);
			collector.recordNavigation('/(public)/automaths', 900);
			collector.recordNavigation('/(protected)/grand-prix', 1500);
			collector.flush();
		}

		expect(toujours.send.mock.calls[0][0]).toEqual([
			{ route: '/(protected)/grand-prix', metric: 'NAV', value: 1500 }
		]);
		expect(jamais.send.mock.calls[0][0]).toEqual([
			{ route: '/(public)/atelier', metric: 'NAV', value: 300 }
		]);
	});

	it('tirage équitable : le i-ième changement remplace le tiré avec une chance sur i', () => {
		// 0,4 : sous 1/2 (le 2ᵉ remplace le 1ᵉʳ), pas sous 1/3 (le 3ᵉ ne remplace pas)
		const { send, collector } = collecteur(() => 0.4);
		collector.noteRoute('/');
		collector.recordNavigation('/(public)/atelier', 300);
		collector.recordNavigation('/(public)/automaths', 900);
		collector.recordNavigation('/(protected)/grand-prix', 1500);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(public)/automaths', metric: 'NAV', value: 900 }
		]);
	});

	it('un changement vers une page d’admin, de /dev ou d’erreur ne prend pas part au tirage', () => {
		const { send, collector } = collecteur(() => 0);
		collector.noteRoute('/');
		collector.recordNavigation('/(public)/atelier', 300);
		collector.recordNavigation('/(protected)/dashboard/admin/users', 900);
		collector.recordNavigation('/dev/essai', 900);
		collector.recordNavigation(null, 900);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(public)/atelier', metric: 'NAV', value: 300 }
		]);
	});

	it('un temps absurde (plus de dix minutes) ne prend pas part au tirage', () => {
		const { send, collector } = collecteur(() => 0);
		collector.noteRoute('/');
		collector.recordNavigation('/(public)/atelier', 300);
		collector.recordNavigation('/(public)/automaths', 600_001);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([
			{ route: '/(public)/atelier', metric: 'NAV', value: 300 }
		]);
	});

	it('un changement de page après l’envoi n’est ni gardé ni envoyé', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.flush();
		collector.recordNavigation('/(public)/atelier', 300);
		collector.flush();

		expect(send).not.toHaveBeenCalled();
	});

	it('sans changement de page, aucune mesure NAV', () => {
		const { send, collector } = collecteur();
		collector.noteRoute('/');
		collector.recordLoad('LCP', 1000);

		collector.flush();

		expect(send.mock.calls[0][0]).toEqual([{ route: '/', metric: 'LCP', value: 1000 }]);
	});
});

describe('createNavigationTimer', () => {
	it('rend le temps entre le début du changement et l’affichage de la page', () => {
		const timer = createNavigationTimer();
		timer.start(1000);

		expect(timer.end(2200)).toBe(1200);
	});

	it('arrivée sur le site (aucun début noté) : rien', () => {
		const timer = createNavigationTimer();

		expect(timer.end(500)).toBeNull();
	});

	it('deux clics rapides : seul le dernier compte, depuis son propre début', () => {
		const timer = createNavigationTimer();
		timer.start(1000);
		timer.start(1300);

		expect(timer.end(2000)).toBe(700);
	});

	it('départ ignoré puis effacé : la fin suivante ne rend rien', () => {
		const timer = createNavigationTimer();
		timer.start(1000);
		timer.clear();

		expect(timer.end(1800)).toBeNull();
	});

	it('une fin ne compte qu’une fois', () => {
		const timer = createNavigationTimer();
		timer.start(1000);
		timer.end(1500);

		expect(timer.end(1800)).toBeNull();
	});
});

describe('createClsTracker', () => {
	it('vaut 0 sans décalage', () => {
		expect(createClsTracker().value()).toBe(0);
	});

	it('additionne les décalages d’une même rafale (moins d’une seconde d’écart)', () => {
		const cls = createClsTracker();
		cls.add(0.05, 1000);
		cls.add(0.03, 1500);
		expect(cls.value()).toBeCloseTo(0.08);
	});

	it('retient la pire rafale, pas la somme de la visite', () => {
		const cls = createClsTracker();
		cls.add(0.05, 1000);
		cls.add(0.2, 10_000);
		cls.add(0.01, 60_000);
		expect(cls.value()).toBeCloseTo(0.2);
	});

	it('coupe une rafale au bout de cinq secondes', () => {
		const cls = createClsTracker();
		for (let time = 0; time <= 5600; time += 800) cls.add(0.01, time);
		// 0 à 4800 ms : sept décalages ; 5600 ms ouvre une nouvelle rafale
		expect(cls.value()).toBeCloseTo(0.07);
	});
});
