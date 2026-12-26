/**
 * Mesures de performance gardées chez nous (table `web_vital_samples`).
 *
 * Partagé entre le navigateur (collecte, envoi) et le serveur (réception) : mêmes
 * indicateurs, mêmes bornes, même règle sur les pages comptées.
 *
 * Anonymat : une mesure porte l'identifiant de route SvelteKit
 * (« /(public)/cours/[token] »), jamais l'adresse réelle de la page, et rien qui
 * désigne le visiteur.
 */

// Types

export type SampleMetric = (typeof SAMPLE_METRICS)[number];
export type SampleDeviceType = (typeof SAMPLE_DEVICE_TYPES)[number];

/** Une mesure telle qu'elle part au serveur */
export interface WebVitalSample {
	route: string;
	metric: SampleMetric;
	value: number;
}

/** Mesures de chargement : une par page ouverte, rattachées à la page d'arrivée */
type LoadMetric = 'LCP' | 'FCP' | 'TTFB';

// Constantes

/**
 * Indicateurs gardés (`FID`, retiré par Google, n'en fait pas partie). `NAV` est à
 * nous, pas à Google : le temps d'un changement de page dans le site (chantier
 * `web-vitals-nav`, 2026-12-20), que LCP, FCP et TTFB ne voient pas (page d'arrivée
 * seule).
 */
export const SAMPLE_METRICS = ['LCP', 'FCP', 'TTFB', 'INP', 'CLS', 'NAV'] as const;
export const SAMPLE_DEVICE_TYPES = ['mobile', 'tablet', 'desktop'] as const;

/** Adresse de réception */
export const WEB_VITALS_ENDPOINT = '/api/web-vitals';
/** Mesures par envoi : six indicateurs au plus, une mesure chacun, marge comprise */
export const MAX_SAMPLES_PER_BATCH = 10;
/** Longueur maximale d'un identifiant de route (même borne que la table) */
export const MAX_ROUTE_LENGTH = 200;
/** Durées en millisecondes : dix minutes au plus (même borne que la table) */
export const MAX_DURATION_MS = 600_000;
/** CLS, sans unité (même borne que la table) */
export const MAX_CLS = 100;

/** Écart qui sépare deux rafales de décalages, et durée maximale d'une rafale */
const CLS_BURST_GAP_MS = 1000;
const CLS_BURST_MAX_MS = 5000;

const LOAD_METRICS: readonly LoadMetric[] = ['TTFB', 'FCP', 'LCP'];
/** Segments de route non comptés : pages d'admin et pages `/dev` */
const UNMEASURED_SEGMENTS = new Set(['admin', 'dev']);

// Functions

/**
 * Vrai si les visites de cette route sont comptées : toutes, sauf les pages
 * d'admin et `/dev` (décision du 2026-11-21).
 */
export function isMeasuredRoute(routeId: string | null | undefined): routeId is string {
	if (!routeId) return false;
	return !routeId.split('/').some((segment) => UNMEASURED_SEGMENTS.has(segment));
}

/** Vrai si la valeur est un nombre fini dans les bornes de l'indicateur */
export function isPlausibleValue(metric: SampleMetric, value: number): boolean {
	if (!Number.isFinite(value) || value < 0) return false;
	return value <= (metric === 'CLS' ? MAX_CLS : MAX_DURATION_MS);
}

/**
 * CLS au sens de Google : la pire rafale de décalages, pas leur somme sur toute la
 * visite. Une rafale réunit les décalages séparés de moins d'une seconde, sur cinq
 * secondes au plus. `time` : instant du décalage (ms depuis l'ouverture).
 */
export function createClsTracker() {
	let worst = 0;
	let burst = 0;
	let burstStart = 0;
	let lastShift = Number.NEGATIVE_INFINITY;

	return {
		add(value: number, time: number): void {
			if (time - lastShift < CLS_BURST_GAP_MS && time - burstStart < CLS_BURST_MAX_MS) {
				burst += value;
			} else {
				burst = value;
				burstStart = time;
			}
			lastShift = time;
			worst = Math.max(worst, burst);
		},
		value: (): number => worst
	};
}

/** Millisecondes entières ; CLS au millième */
function roundValue(metric: SampleMetric, value: number): number {
	return metric === 'CLS' ? Math.round(value * 1000) / 1000 : Math.round(value);
}

/**
 * Garde les mesures d'une visite et les remet à `send` **une seule fois**, au premier
 * `flush()` (premier passage de la page en arrière-plan).
 *
 * Une ligne par visite et par indicateur (décision du 2026-11-21) : la table est
 * anonyme, rien ne relierait deux envois d'une même visite, et un élève qui va et
 * vient entre ses onglets compterait plusieurs fois. Ce qui se passe après le
 * retour sur l'onglet n'est donc pas mesuré ici (le journal des erreurs, lui,
 * reçoit toujours une mauvaise mesure qui a grandi).
 *
 * - Chargement (TTFB, FCP, LCP) : sur la page d'arrivée ; le LCP retenu est le
 *   dernier observé avant l'envoi.
 * - CLS : rattaché à la page courante ; INP : à la page où l'interaction a commencé.
 * - NAV : **un seul** changement de page par visite, tiré au hasard parmi ceux de la
 *   visite (décision du 2026-12-20). Plusieurs mesures d'une même visite, écrites
 *   ensemble, laisseraient lire son parcours dans la table (« ni identifiant de
 *   visite », registre des traitements). Tirage équitable : le i-ième changement
 *   remplace le tiré avec une chance sur i.
 * - Une mesure hors bornes ou d'une page non comptée est écartée (et ne prend pas
 *   part au tirage).
 *
 * @param random - Tirage dans [0, 1) ; remplaçable pour les tests
 */
export function createSampleCollector(
	send: (samples: WebVitalSample[]) => void,
	random: () => number = Math.random
) {
	/** Page d'arrivée (première route notée) et page courante */
	let landingRoute: string | null = null;
	/** Vrai dès la première page notée, même sans route (page d'erreur) */
	let landed = false;
	let currentRoute: string | null = null;

	const load = new Map<LoadMetric, number>();
	let cls: number | null = null;
	let inp: { value: number; route: string | null } | null = null;
	/** Changement de page tiré, et nombre de changements mesurables vus */
	let navigation: WebVitalSample | null = null;
	let navigationCount = 0;
	/** Vrai après l'envoi de la visite : plus rien n'est gardé ni envoyé */
	let sent = false;

	function sample(route: string | null, metric: SampleMetric, value: number) {
		if (!isMeasuredRoute(route) || !isPlausibleValue(metric, value)) return null;
		return { route, metric, value: roundValue(metric, value) } satisfies WebVitalSample;
	}

	return {
		/** À chaque page affichée (arrivée et navigations internes) */
		noteRoute(routeId: string | null): void {
			// Arrivée sur une page sans route (404) : son chargement n'est pas reporté
			// sur la page suivante
			if (!landed) {
				landingRoute = routeId;
				landed = true;
			}
			currentRoute = routeId;
		},

		recordLoad(metric: LoadMetric, value: number): void {
			if (!sent) load.set(metric, value);
		},

		/** CLS de la visite */
		recordCls(value: number): void {
			cls = value;
		},

		/** INP de la visite et route où son interaction a commencé */
		recordInp(value: number, routeId: string | null): void {
			inp = { value, route: routeId };
		},

		/** Changement de page fini : la page d'arrivée et le temps mis à l'afficher */
		recordNavigation(routeId: string | null, durationMs: number): void {
			if (sent) return;
			const candidate = sample(routeId, 'NAV', durationMs);
			if (!candidate) return;
			navigationCount += 1;
			if (navigationCount === 1 || random() < 1 / navigationCount) navigation = candidate;
		},

		flush(): void {
			// Tant qu'aucune page n'est notée (page pas encore démarrée), tout attend
			if (sent || !landed) return;
			sent = true;

			const samples: WebVitalSample[] = [];
			const keep = (item: WebVitalSample | null) => {
				if (item) samples.push(item);
			};

			for (const metric of LOAD_METRICS) {
				const value = load.get(metric);
				if (value !== undefined) keep(sample(landingRoute, metric, value));
			}
			load.clear();
			if (cls !== null) keep(sample(currentRoute, 'CLS', cls));
			if (inp !== null) keep(sample(inp.route, 'INP', inp.value));
			keep(navigation);

			if (samples.length > 0) send(samples);
		}
	};
}

export type SampleCollector = ReturnType<typeof createSampleCollector>;

/**
 * Chronomètre d'un changement de page dans le site : de son début (`start`, au
 * `beforeNavigate`) à la page affichée (`end`, après `afterNavigate`).
 *
 * - Un nouveau début remplace le précédent (deux clics rapides : le dernier compte ;
 *   un changement annulé est remplacé par le suivant).
 * - Une redirection compte : l'élève attend jusqu'à la page finale.
 * - Une fin sans début (arrivée sur le site) ne rend rien ; une fin ne sert qu'une fois.
 */
export function createNavigationTimer() {
	let startedAt: number | null = null;

	return {
		start(time: number): void {
			startedAt = time;
		},
		/** Départ ignoré (page quittée, seule l'adresse change) : rien ne reste en attente */
		clear(): void {
			startedAt = null;
		},
		/** Durée du changement en cours, ou `null` s'il n'y en a pas */
		end(time: number): number | null {
			const start = startedAt;
			startedAt = null;
			return start === null ? null : time - start;
		}
	};
}
