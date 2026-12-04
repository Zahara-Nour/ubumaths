/**
 * Le sondage numérique des asymptotes d'une courbe y = f(x) : verticales
 * (balayage d'une fenêtre, sondes au voisinage d'un pôle), horizontales
 * (limites estimées en ±∞), obliques et courbes (ajustement polynomial
 * extrapolé).
 *
 * Descendu de `grapheur/analysis.ts` (PR C10b-4 du chantier
 * `registre-reference`) sans changer d'algorithme, pour que `.asymptotes`
 * (le registre) et la vue Graphe sondent de la même façon. Fonctions pures
 * d'un évaluateur `(x) => y | null` (`null` hors du domaine ou hors des
 * flottants) ; la vue Graphe y ajoute l'identifiant de sa courbe.
 *
 * Seul changement de comportement : `differsFromPolynomial` ne prend plus pour
 * une asymptote une droite avec laquelle la courbe SE CONFOND au voisinage de
 * l'infini (|x − 2| et y = x − 2 sur [2 ; +∞[, V195).
 *
 * @module mathAST/analysis/asymptotes-numeric
 */

import type { MathNode } from '../types';
import { getAllDiscontinuities } from './singularity-warn';
import { evaluateNodeToApproximatedNumber } from '../eval/evaluate';
import { isInfinity } from '../guards';
import { infinity } from '../factory';
import { evaluateLimit } from '../limits/index';
import { toLatex } from '../latex-generator';

// =============================================================================
// Types
// =============================================================================

/** La fenêtre balayée pour les asymptotes verticales. */
export interface AsymptoteWindow {
	readonly xMin: number;
	readonly xMax: number;
	readonly yMin: number;
	readonly yMax: number;
}

/** Un côté de l'infini : `right` en +∞, `left` en −∞, `both` des deux. */
export type AsymptoteDirection = 'left' | 'right' | 'both';

/** Une asymptote verticale trouvée par le sondage. */
export interface NumericVerticalAsymptote {
	readonly x: number;
	readonly behavior: 'positive' | 'negative' | 'both';
}

/** Une asymptote horizontale trouvée par le sondage (ou confirmée par une limite exacte). */
export interface NumericHorizontalAsymptote {
	readonly y: number;
	readonly direction: AsymptoteDirection;
	/** `y = …` exacte, quand le moteur de limites l'a confirmée. */
	readonly exactLatex?: string;
}

/** Une asymptote oblique y = m x + b trouvée par le sondage. */
export interface NumericObliqueAsymptote {
	readonly m: number;
	readonly b: number;
	readonly direction: AsymptoteDirection;
}

/** Une asymptote courbe (degré ≥ 2), coefficients du plus petit degré au plus grand. */
export interface NumericPolynomialAsymptote {
	readonly coefficients: readonly number[];
	readonly direction: AsymptoteDirection;
}

// =============================================================================
// Constantes
// =============================================================================

/** Nombre maximal d'itérations d'une dichotomie. */
const MAX_ITERATIONS = 50;

/** Nombre d'échantillons du balayage, par défaut. */
export const DEFAULT_SAMPLES = 200;

/** Grandes abscisses où l'on estime une limite en ±∞. */
// Volontairement NON décimales : une grille en puissances de 10 tombe pile sur
// la période de cos(πx/50), qui y rend exactement 1 — tous les écarts sont nuls
// et l'oscillation passe pour une asymptote y = 1.
export const LARGE_X_VALUES = [137, 1373, 13729, 137299] as const;

/**
 * Sondes de secours pour une convergence logarithmiquement lente : (ln x)²/√x
 * vaut encore 0,38 en 137 299. On n'y recourt que si les sondes ordinaires ne
 * concluent pas, et on les espace géométriquement (x² d'une sonde à l'autre),
 * pour que la fonction ait le temps de se stabiliser, ou de montrer qu'elle ne
 * le fait pas (ln x garde des écarts qui ne rétrécissent jamais).
 */
export const HUGE_X_VALUES = [1e3, 1e6, 1e12, 1e24, 1e48, 1e96] as const;

/** Tolérance de convergence d'une limite estimée. */
export const LIMIT_TOLERANCE = 0.001;

// =============================================================================
// Asymptotes verticales
// =============================================================================

/**
 * Écarts relatifs successifs utilisés pour sonder le comportement au pôle.
 * Relatifs, parce que `x + 1e-15` vaut `x` dès que |x| dépasse quelques unités.
 */
const POLE_PROBE_RATIOS = [1e-2, 1e-4, 1e-7, 1e-11, 1e-15] as const;

/**
 * Croissance minimale de |f| d'une sonde fine à la suivante (1e-7 → 1e-11 →
 * 1e-15). Un pôle croît encore là (ln : ×1,36 au pire, à l'échelle 1). Une
 * exponentielle non, ni un point simplement VOISIN d'un pôle : tan en
 * 10 004,4, à 0,0017 du pôle, vaut 553 et ne bouge plus à 1e-11 près.
 */
const POLE_STEP_GROWTH_FACTOR = 1.2;

/** Indice, dans `POLE_PROBE_RATIOS`, de la sonde à 1e-7. */
const POLE_NEAR_PROBE_INDEX = 2;

/** Nombre maximal d'intervalles candidats examinés par fenêtre. */
const MAX_ASYMPTOTE_CANDIDATES = 64;

/**
 * La fonction explose-t-elle au voisinage de `x` ?
 *
 * On sonde de plus en plus près, des deux côtés. Une vraie asymptote fait
 * croître |f| SANS BORNE : il ne suffit pas que |f| soit grande (une
 * exponentielle l'est aussi) ni qu'elle croisse (√x croît). On exige donc que
 * |f| croisse encore à CHAQUE sonde fine, de 1e-7 à 1e-15 : eˣ en x = 164
 * croît d'un facteur 5 sur la première sonde, puis plus du tout.
 *
 * Les sondes lointaines (1 % et 0,01 % de |x|) doivent seulement exister :
 * elles ne jugent PAS la monotonie. Loin de l'origine, elles enjambent le pôle
 * voisin de tan, ou tombent sur ln(1) = 0 pour ln(x − 100).
 *
 * ⚠️ L'évaluateur du grapheur rend `null` pour ±∞ : un pôle qui dépasse les
 * flottants avant la sonde fine (e^(1/x) en 0) est indécidable ici. C'est
 * l'analyse symbolique qui le tranche (`singularities`).
 *
 * ⚠️ Pas de seuil « |f| dépasse la fenêtre » : la sonde la plus fine est à
 * 1e-15 du pôle, donc |ln| n'y vaut que ~34. Un tel seuil faisait disparaître
 * l'asymptote de ln(x) dès qu'on dézoomait au-delà de 69 unités de hauteur.
 */
export function divergesAt(evaluator: (x: number) => number | null, x: number): boolean {
	return divergesOnSide(evaluator, x, -1) || divergesOnSide(evaluator, x, 1);
}

/**
 * La fonction explose-t-elle d'UN côté de `x` (−1 à gauche, 1 à droite) ? Les
 * sondes de `divergesAt`, d'un seul côté : `.asymptotes` dit de quel côté est
 * la branche infinie (« x = 0 (à droite) »).
 */
export function divergesOnSide(
	evaluator: (x: number) => number | null,
	x: number,
	side: -1 | 1
): boolean {
	const scale = Math.max(Math.abs(x), 1);
	let previous = 0;

	for (const [index, ratio] of POLE_PROBE_RATIOS.entries()) {
		const y = evaluator(x + side * ratio * scale);
		if (y === null || !Number.isFinite(y)) return false;

		const magnitude = Math.abs(y);
		if (index < POLE_NEAR_PROBE_INDEX) continue;
		if (index > POLE_NEAR_PROBE_INDEX && magnitude < previous * POLE_STEP_GROWTH_FACTOR) {
			return false;
		}
		previous = magnitude;
	}

	return previous > 0;
}

/**
 * Localiser précisément la singularité entre deux échantillons voisins.
 *
 * Trois régimes, parce qu'aucune méthode unique ne les couvre :
 * - **bord de domaine** : dichotomie sur « la valeur existe-t-elle ? » ;
 * - **pôle qui change de signe** : 1/f est continue et s'annule au pôle →
 *   dichotomie ordinaire sur son signe, précise à l'ulp près ;
 * - **pôle de signe constant** (1/x²) : 1/f ne change pas de signe, on cherche
 *   son minimum par section ternaire.
 *
 * ⚠️ Une montée de colline ne convient pas : une fois passée de l'autre côté
 * du pôle, elle ne peut plus le retrouver. Elle plaçait l'asymptote de
 * 1/(x − e) en 2,71875, et `AsymptoteLines` l'étiquetait « x = 2,719 ».
 */
export function locatePole(
	evaluator: (x: number) => number | null,
	xLow: number,
	xHigh: number
): number {
	const valueAt = (x: number): number | null => {
		const y = evaluator(x);
		return y !== null && Number.isFinite(y) ? y : null;
	};

	const yLow = valueAt(xLow);
	const yHigh = valueAt(xHigh);

	// Bord de domaine : on cherche la frontière de l'existence.
	if ((yLow === null) !== (yHigh === null)) {
		let inside = yLow !== null ? xLow : xHigh;
		let outside = yLow !== null ? xHigh : xLow;

		for (let i = 0; i < MAX_ITERATIONS; i++) {
			const mid = (inside + outside) / 2;
			if (mid === inside || mid === outside) break;
			if (valueAt(mid) !== null) inside = mid;
			else outside = mid;
		}
		return (inside + outside) / 2;
	}

	if (yLow === null || yHigh === null) return (xLow + xHigh) / 2;

	// Pôle intérieur : zéro de 1/f.
	const inverseLow = 1 / yLow;
	if (inverseLow * (1 / yHigh) < 0) {
		let low = xLow;
		let high = xHigh;
		const lowSign = Math.sign(inverseLow);

		for (let i = 0; i < MAX_ITERATIONS; i++) {
			const mid = (low + high) / 2;
			if (mid === low || mid === high) break;

			const y = valueAt(mid);
			if (y === null) return mid;
			if (Math.sign(1 / y) === lowSign) low = mid;
			else high = mid;
		}
		return (low + high) / 2;
	}

	// Signe constant : minimum de |1/f|.
	const inverseMagnitude = (x: number): number => {
		const y = valueAt(x);
		return y === null ? 0 : Math.abs(1 / y);
	};

	let low = xLow;
	let high = xHigh;
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const third = (high - low) / 3;
		const left = low + third;
		const right = high - third;
		if (left >= right) break;

		if (inverseMagnitude(left) <= inverseMagnitude(right)) high = right;
		else low = left;
	}
	return (low + high) / 2;
}

/**
 * Les asymptotes verticales de la fenêtre.
 *
 * Méthode :
 * 1. Repérer les intervalles suspects : passage domaine ↔ hors-domaine, ou
 *    saut supérieur à la hauteur de la fenêtre.
 * 2. Localiser le pôle en se rapprochant des deux côtés.
 * 3. Ne retenir que ce qui diverge réellement.
 *
 * ⚠️ Une valeur absente n'est PAS une asymptote. Deux échantillons hors
 * domaine consécutifs ne sont même pas un candidat : sans ce garde, ln(x)
 * faisait dessiner une asymptote par échantillon sur tout x < 0, et un bord
 * de domaine à limite finie (√x en 0) en dessinait une aussi.
 *
 * @param evaluator - f, qui rend `null` hors du domaine
 * @param viewport - La fenêtre balayée
 * @param numSamples - Nombre d'échantillons du balayage
 * @param known - Singularités lues dans l'expression, examinées avant le
 *   balayage. Un point est retenu si une limite unilatérale y est infinie
 *   (symboliquement), ou à défaut si la sonde numérique le voit diverger. Une
 *   famille périodique est énumérée sur toute la fenêtre — ou pas du tout,
 *   si ses pôles sont trop serrés pour être lus.
 * @returns Les asymptotes verticales trouvées
 */
export function numericVerticalAsymptotes(
	evaluator: (x: number) => number | null,
	viewport: AsymptoteWindow,
	numSamples: number = DEFAULT_SAMPLES,
	known: Singularities = NO_SINGULARITIES
): NumericVerticalAsymptote[] {
	const asymptotes: NumericVerticalAsymptote[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;
	const viewportHeight = Math.max(viewport.yMax - viewport.yMin, 1);
	const push = (x: number): void => {
		asymptotes.push({ x, behavior: determineBehavior(evaluator, x) });
	};

	// D'abord les candidats de l'expression : leur abscisse est exacte, et ils
	// ne dépendent pas de l'échantillonnage. Dézoomé, le balayage tombe à ±3 du
	// pôle de 1/x, où la courbe vaut ±0,3 : aucun saut, rien à examiner.
	for (const { x, infiniteLimit } of known.points) {
		if (x < viewport.xMin || x > viewport.xMax) continue;
		if (!infiniteLimit && !divergesAt(evaluator, x)) continue;
		if (asymptotes.some((a) => Math.abs(a.x - x) < step * 2)) continue;
		push(x);
	}

	// Familles périodiques : tous les pôles de la fenêtre, ou aucun. Trop
	// serrés, ils font un mur de traits ; et en garder un seul (le balayage
	// gardait 45,5π pour tan sur [−580 ; 600]) laisse croire qu'il est seul.
	const unreadable: PoleFamily[] = [];
	for (const family of known.families) {
		const first = Math.ceil((viewport.xMin - family.base) / family.period);
		const last = Math.floor((viewport.xMax - family.base) / family.period);
		if (last - first + 1 > numSamples * MAX_PERIODIC_POLES_PER_SAMPLE) {
			unreadable.push(family);
			continue;
		}
		for (let k = first; k <= last; k++) push(family.base + k * family.period);
	}
	const onUnreadableFamily = (x: number): boolean =>
		unreadable.some((family) => {
			const k = Math.round((x - family.base) / family.period);
			return Math.abs(x - (family.base + k * family.period)) < step * 2;
		});

	let prevX = viewport.xMin;
	let prevY = evaluator(prevX);
	let examined = 0;

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const y = evaluator(x);

		const leftDefined = prevY !== null && Number.isFinite(prevY);
		const rightDefined = y !== null && Number.isFinite(y);

		// Candidat : une seule des deux extrémités est définie (bord de
		// domaine), ou le saut dépasse la fenêtre entière.
		const crossesDomain = leftDefined !== rightDefined;
		const jumps =
			leftDefined && rightDefined && Math.abs((prevY as number) - (y as number)) > viewportHeight;

		if ((crossesDomain || jumps) && examined < MAX_ASYMPTOTE_CANDIDATES) {
			examined++;
			const poleX = locatePole(evaluator, prevX, x);

			if (
				divergesAt(evaluator, poleX) &&
				!onUnreadableFamily(poleX) &&
				!asymptotes.some((a) => Math.abs(a.x - poleX) < step * 2)
			) {
				push(poleX);
			}
		}

		prevX = x;
		prevY = y;
	}

	return asymptotes;
}

/** Un point où l'expression n'est pas définie ou pas continue. */
export interface SingularPoint {
	readonly x: number;
	/** Une limite unilatérale y est ±∞, établie symboliquement. */
	readonly infiniteLimit: boolean;
}

/** Des pôles réguliers : `base + k · period`, pour tout entier k. */
export interface PoleFamily {
	readonly base: number;
	readonly period: number;
}

/** Ce que l'expression dit de ses singularités. */
export interface Singularities {
	readonly points: readonly SingularPoint[];
	readonly families: readonly PoleFamily[];
}

export const NO_SINGULARITIES: Singularities = { points: [], families: [] };

/**
 * Au-delà d'un pôle périodique pour deux échantillons (100 dans une fenêtre
 * ordinaire), les traits ne se lisent plus : on n'en dessine aucun.
 */
const MAX_PERIODIC_POLES_PER_SAMPLE = 0.5;

/** Singularités par expression : l'analyse de continuité est coûteuse. */
const singularitiesCache = new WeakMap<MathNode, Singularities>();

/**
 * Les singularités de l'expression : points isolés (zéros de dénominateurs,
 * bords de domaine de ln) et familles périodiques (tan, 1/cos).
 *
 * Une famille n'est retenue que si tous ses représentants sont des pôles
 * ('infinite') : l'analyse ne les énumère que sur [−2π ; 2π], et c'est leur
 * base et leur période qui permettent de les placer partout.
 *
 * Tous les types de points sont rendus, trous compris : sans limite infinie
 * établie, c'est `divergesAt` qui tranche, et sin(x)/x en 0 ne diverge pas.
 * Une analyse en échec ne rend rien — le balayage numérique reste alors
 * seul, comme avant.
 */
export function singularities(expression: MathNode): Singularities {
	const cached = singularitiesCache.get(expression);
	if (cached) return cached;

	const points: SingularPoint[] = [];
	const families = new Map<string, PoleFamily & { allPoles: boolean }>();
	for (const discontinuity of getAllDiscontinuities(expression, 'x') ?? []) {
		try {
			if (discontinuity.periodic) {
				const base = evaluateNodeToApproximatedNumber(discontinuity.periodic.basePoint);
				const period = Math.abs(evaluateNodeToApproximatedNumber(discontinuity.periodic.period));
				if (!Number.isFinite(base) || !Number.isFinite(period) || period === 0) continue;
				const key = `${base}|${period}`;
				const allPoles = discontinuity.type === 'infinite' && (families.get(key)?.allPoles ?? true);
				families.set(key, { base, period, allPoles });
				continue;
			}
			const x = evaluateNodeToApproximatedNumber(discontinuity.point);
			if (!Number.isFinite(x)) continue;
			const { leftLimit, rightLimit } = discontinuity;
			const infiniteLimit =
				(leftLimit !== null && isInfinity(leftLimit)) ||
				(rightLimit !== null && isInfinity(rightLimit));
			points.push({ x, infiniteLimit });
		} catch {
			// Point symbolique non évaluable : le balayage s'en charge.
		}
	}

	const result: Singularities = {
		points,
		families: [...families.values()]
			.filter((family) => family.allPoles)
			.map(({ base, period }) => ({ base, period }))
	};
	singularitiesCache.set(expression, result);
	return result;
}

/**
 * Le comportement de f de part et d'autre d'une verticale : vers +∞, vers −∞,
 * ou un de chaque côté.
 */
export function determineBehavior(
	evaluator: (x: number) => number | null,
	x: number
): 'positive' | 'negative' | 'both' {
	const delta = 1e-4;

	const leftY = evaluator(x - delta);
	const rightY = evaluator(x + delta);

	const leftPositive = leftY !== null && leftY > 0;
	const leftNegative = leftY !== null && leftY < 0;
	const rightPositive = rightY !== null && rightY > 0;
	const rightNegative = rightY !== null && rightY < 0;

	if (
		(leftPositive && rightPositive) ||
		(leftY === null && rightPositive) ||
		(leftPositive && rightY === null)
	) {
		return 'positive';
	}
	if (
		(leftNegative && rightNegative) ||
		(leftY === null && rightNegative) ||
		(leftNegative && rightY === null)
	) {
		return 'negative';
	}
	return 'both';
}

// =============================================================================
// Asymptotes polynomiales (horizontale, oblique, courbe)
// =============================================================================

/**
 * Degré maximal cherché **par voie numérique**.
 *
 * ⚠️ 2, et non 4 comme annoncé au départ. Au degré 3, le coefficient constant
 * se reconstruit par annulation catastrophique : à x = 16 000, x³ vaut 4e12 et
 * lire une unité dessus demande 16 chiffres significatifs. Mesuré :
 * `(x⁴+1)/(x−1)` n'est pas détecté, et `x³ + a₀ + 1/x` ne l'est que pour
 * |a₀| ≳ 10. Plutôt que de promettre un périmètre non tenu, on s'arrête là où
 * la mesure suit — la voie symbolique (division euclidienne) le lèvera.
 */
const MAX_ASYMPTOTE_DEGREE = 2;

/** Abscisses de référence, normalisées pour rester bien conditionnées. */
const ASYMPTOTE_PROBE_SCALE = 1000;

/** La sonde la plus lointaine de l'ajustement, en unités de l'échelle (256 × 1,5). */
export const PROBE_REACH = 256 * 1.5;

/** Écart relatif toléré entre deux estimations d'un même coefficient. */
const COEFFICIENT_TOLERANCE = 1e-4;

/** Facteur minimal de resserrement entre deux écarts successifs. */
const CONVERGENCE_RATIO = 3;

/** En deçà, la fonction EST son polynôme : il n'y a pas d'asymptote à tracer. */
const POLYNOMIAL_IDENTITY_TOLERANCE = 1e-12;

/**
 * Le polynôme asymptote de `f` dans une direction, s'il existe.
 *
 * Méthode : interpolation de Lagrange sur `degree + 1` abscisses éloignées,
 * puis **vérification de stabilité** — on recommence deux fois plus loin, et
 * les coefficients doivent coïncider. C'est cette seconde passe qui distingue
 * une vraie asymptote d'un simple ajustement local.
 *
 * ⚠️ L'ancienne extraction de l'ordonnée à l'origine (`f(x) − m·x` avec un `m`
 * estimé) était condamnée : l'erreur sur la pente est multipliée par x, donc
 * par 100 000. Une erreur de 1e-5 sur `m` suffisait à faire diverger `b`, et
 * toute oblique dont l'ordonnée à l'origine n'est pas nulle était perdue.
 * Ici les abscisses sont normalisées (x / 1000) avant l'interpolation, ce qui
 * garde la matrice utilisable jusqu'au degré 4.
 *
 * @returns coefficients du plus petit degré au plus grand, ou `null`
 */
export function fitPolynomialBranch(
	evaluator: (x: number) => number | null,
	degree: number,
	sign: 1 | -1,
	probeScale: number = ASYMPTOTE_PROBE_SCALE
): number[] | null {
	const sample = (scale: number): number[] | null => {
		// degree + 1 abscisses régulièrement espacées, en unités de `scale`.
		const us: number[] = [];
		const ys: number[] = [];
		for (let k = 0; k <= degree; k++) {
			const u = 1 + k * 0.5;
			const y = evaluator(sign * u * scale);
			if (y === null || !Number.isFinite(y)) return null;
			us.push(u);
			ys.push(y);
		}

		const inU = solveVandermonde(us, ys);
		if (inU === null) return null;

		// Repasser en coefficients de x AVANT toute comparaison : deux
		// ajustements faits à des échelles différentes s'expriment sinon dans
		// des bases différentes et ne sont pas comparables.
		const factor = sign * scale;
		return inU.map((coefficient, k) => coefficient / factor ** k);
	};

	// Cinq échelles, chacune quatre fois plus loin que la précédente.
	const scales = [1, 4, 16, 64, 256].map((factor) => sample(probeScale * factor));
	if (scales.some((s) => s === null)) return null;
	const measured = scales as number[][];

	// Extrapolation de Richardson, à DEUX niveaux.
	//
	// L'écart entre la courbe et son asymptote n'est pas seulement en 1/x : pour
	// (x²+3x)/(x−a) il vaut A/x + A·a/x² + …, et le terme en 1/x² survit au
	// premier niveau. Mesuré sur (x²+3x)/(x−20) : le premier niveau rend 22,995
	// puis 22,9997 — l'écart résiduel suffit à faire échouer le test de
	// stabilité, et l'asymptote y = x + 23 était perdue. Le second niveau,
	// (16·R2 − R1)/15, rend 23,0000071.
	const level = (order: number, a: number[], b: number[]): number[] => {
		const factor = 4 ** order;
		return b.map((coefficient, k) => (factor * coefficient - a[k]) / (factor - 1));
	};

	const first = [
		level(1, measured[0], measured[1]),
		level(1, measured[1], measured[2]),
		level(1, measured[2], measured[3]),
		level(1, measured[3], measured[4])
	];
	const second = [
		level(2, first[0], first[1]),
		level(2, first[1], first[2]),
		level(2, first[2], first[3])
	];

	// Critère : la suite CONVERGE, elle n'a pas à avoir convergé.
	//
	// Exiger que deux extrapolations coïncident rejetait √(x²−250000), dont
	// l'approche est lente : les valeurs successives de l'ordonnée à l'origine
	// valent -230, -52, -13, -3,3 — une convergence franche vers 0, mais deux
	// estimations voisines restent distantes. On demande donc que les écarts
	// successifs se resserrent d'un facteur net.
	//
	// ⚠️ DEUX resserrements consécutifs, et non un seul : un rapport unique
	// n'est pas une signature de convergence, une suite quasi aléatoire le
	// franchit souvent. Mesuré avec un seul rapport : 9 % des fonctions de la
	// forme `x^q + a·sin(ωx)` recevaient une asymptote, dont `x² + 3cos(x)`,
	// qui oscille pourtant de ±3 indéfiniment.
	const gaps = [first.slice(0, 2), first.slice(1, 3), first.slice(2, 4)].map(([a, b]) =>
		a.map((coefficient, k) => Math.abs(b[k] - coefficient))
	);

	for (let k = 0; k <= degree; k++) {
		const magnitude = Math.max(Math.abs(second[2][k]), 1);

		// Déjà stable au chiffre près : rien à exiger de plus.
		if (gaps[2][k] <= COEFFICIENT_TOLERANCE * magnitude) continue;
		if (gaps[1][k] > gaps[0][k] / CONVERGENCE_RATIO) return null;
		if (gaps[2][k] > gaps[1][k] / CONVERGENCE_RATIO) return null;
	}

	// Incertitude de chaque coefficient : la dispersion des trois dernières
	// extrapolations. x² + ln(x)/x recevait sinon un terme constant de 1,1·10⁻⁴,
	// qui oscillait de 2·10⁻⁴ à 4,7·10⁻⁵ d'une extrapolation à l'autre.
	return second[2].map((coefficient, k) => {
		const estimates = second.map((extrapolation) => extrapolation[k]);
		return snapToZero(coefficient, Math.max(...estimates) - Math.min(...estimates));
	});
}

/**
 * Résoudre le système de Vandermonde par élimination de Gauss.
 *
 * @returns coefficients du plus petit degré au plus grand
 */
export function solveVandermonde(us: readonly number[], ys: readonly number[]): number[] | null {
	const n = us.length;
	const matrix: number[][] = us.map((u, row) => {
		const line: number[] = [];
		for (let k = 0; k < n; k++) line.push(u ** k);
		line.push(ys[row]);
		return line;
	});

	for (let col = 0; col < n; col++) {
		let pivot = col;
		for (let row = col + 1; row < n; row++) {
			if (Math.abs(matrix[row][col]) > Math.abs(matrix[pivot][col])) pivot = row;
		}
		if (Math.abs(matrix[pivot][col]) < 1e-12) return null;
		[matrix[col], matrix[pivot]] = [matrix[pivot], matrix[col]];

		for (let row = 0; row < n; row++) {
			if (row === col) continue;
			const factor = matrix[row][col] / matrix[col][col];
			for (let k = col; k <= n; k++) matrix[row][k] -= factor * matrix[col][k];
		}
	}

	return matrix.map((line, row) => line[n] / line[row]);
}

/**
 * Le plus petit degré pour lequel `f` admet un polynôme asymptote, s'il existe.
 *
 * On part du degré 0 : une horizontale est une asymptote polynomiale de degré
 * 0, une oblique de degré 1. Le premier degré qui donne un ajustement stable
 * gagne, ce qui évite qu'une horizontale soit rendue comme une parabole de
 * coefficient dominant nul.
 */
export function fitAsymptoteBranch(
	evaluator: (x: number) => number | null,
	sign: 1 | -1,
	probeScale: number = ASYMPTOTE_PROBE_SCALE
): number[] | null {
	for (let degree = 0; degree <= MAX_ASYMPTOTE_DEGREE; degree++) {
		const coefficients = fitPolynomialBranch(evaluator, degree, sign, probeScale);
		if (coefficients === null) continue;

		// Un coefficient dominant négligeable DEVANT LES AUTRES signifie que le
		// vrai degré est plus bas ; il a donc déjà été trouvé, ou le sera au tour
		// suivant. Le seuil est relatif : une parabole plate (x²/50000) a bien
		// une asymptote courbe, qu'un seuil absolu écartait.
		if (degree > 0) {
			// On compare des CONTRIBUTIONS, pas des coefficients : ceux-ci n'ont
			// pas la même dimension, et 5e-5 devant x² pèse plus que 10 devant x
			// dès que x dépasse 200 000. Comparer les nombres entre eux perdait
			// la parabole de `5e-5·x² + 10x + 1/x` ; un plancher à 1 ramenait de
			// surcroît le seuil relatif à un seuil absolu.
			const reach = probeScale * PROBE_REACH;
			const contribution = (k: number): number => Math.abs(coefficients[k]) * reach ** k;
			const others = Math.max(...coefficients.slice(0, degree).map((_, k) => contribution(k)));
			if (contribution(degree) < COEFFICIENT_TOLERANCE * Math.max(others, contribution(degree)))
				continue;
		}
		return coefficients;
	}
	return null;
}

/**
 * Au-delà de ce facteur sur le bruit, l'écart juste avant la frontière où f
 * rejoint son polynôme est FRANC : la courbe y tombe d'un coup (un angle, un
 * raccord de morceaux), elle ne s'en approche pas.
 */
const ABRUPT_JOIN_FACTOR = 1e3;

/**
 * `f` est-elle DISTINCTE de son polynôme asymptote ?
 *
 * Une parabole n'est pas asymptote d'elle-même : l'ajustement y est parfait,
 * mais il n'y a rien à tracer. On mesure donc l'écart à une échelle modérée,
 * où il est encore franc.
 *
 * ⚠️ Ne pas vérifier ici que l'écart DÉCROÎT : à x = 100 000, c'est l'erreur
 * résiduelle sur le coefficient dominant (1e-8 × x) qui domine l'écart réel,
 * lequel remonte alors. Le test se sabotait lui-même et rejetait `x + 1/x`.
 * La décroissance est déjà garantie par la stabilité de l'extrapolation.
 *
 * ⚠️ V195 : un écart mesuré PRÈS de l'origine ne suffit pas. |x − 2| s'écarte
 * de x − 2 en x = 1, mais SE CONFOND avec elle sur [2 ; +∞[ : y = x − 2 n'est
 * pas une asymptote (une courbe qui coïncide avec une droite au voisinage de
 * l'infini n'a pas cette droite pour asymptote). Quand les sondes lointaines
 * ne mesurent plus aucun écart, on cherche donc la frontière où il
 * disparaît : une courbe qui s'approche (tanh, e^x) y arrive en douceur,
 * l'écart juste avant est au niveau du bruit ; une courbe qui rejoint sa
 * droite (|x − 2|, un morceau affine) y arrive d'un coup, l'écart juste avant
 * est encore franc.
 */
export function differsFromPolynomial(
	evaluator: (x: number) => number | null,
	coefficients: readonly number[],
	sign: 1 | -1
): boolean {
	const valueAt = (x: number): number => coefficients.reduce((sum, c, k) => sum + c * x ** k, 0);
	/** L'écart à x, rapporté au bruit admis ; `null` hors du domaine. */
	const relativeGap = (x: number): number | null => {
		const y = evaluator(x);
		if (y === null || !Number.isFinite(y)) return null;
		const magnitude = Math.max(Math.abs(y), 1);
		return Math.abs(y - valueAt(x)) / (POLYNOMIAL_IDENTITY_TOLERANCE * magnitude);
	};

	// Des sondes PROCHES autant que lointaines.
	//
	// Proches, parce que « f vaut la limite au loin » ne dit pas « f est
	// constante » : tanh(17) vaut 1 à 3,4e-15 près, et un garde qui ne
	// regardait que le lointain supprimait l'asymptote de tanh et de exp(-x²) —
	// la famille même que ce chantier voulait servir. tanh(1) = 0,76 tranche.
	//
	// Lointaines, parce qu'une branche d'hyperbole n'est pas définie près de
	// l'origine et qu'une approche exponentielle est déjà sous l'ulp à x = 100.
	// Dans ces cas les sondes proches ne mesurent RIEN — ce qu'il ne faut pas
	// confondre avec « la fonction EST le polynôme ».
	//
	// ⚠️ 1373 doit rester DANS la plage d'ajustement : c'est ce qui garantit
	// qu'au moins une sonde est mesurable dès que l'ajustement a réussi.
	const probes: { x: number; distinct: boolean }[] = [];
	for (const scale of [1, 3, 17, 53, 137, 1373]) {
		const x = sign * scale;
		const gap = relativeGap(x);
		if (gap !== null) probes.push({ x, distinct: gap > 1 });
	}

	// Rien de mesurable : on ne peut pas affirmer que la fonction EST le
	// polynôme, donc on laisse passer l'asymptote trouvée par l'ajustement.
	if (probes.length === 0) return true;
	const last = probes.findLastIndex((probe) => probe.distinct);
	// Aucun écart nulle part : f EST son polynôme
	if (last === -1) return false;
	// Un écart encore mesuré à la sonde la plus lointaine : f s'en distingue
	if (last === probes.length - 1) return true;

	// La frontière où l'écart disparaît, entre la dernière sonde qui le voit et
	// la suivante (V195)
	let distinct = probes[last].x;
	let joined = probes[last + 1].x;
	for (let i = 0; i < 2 * MAX_ITERATIONS; i++) {
		const middle = (distinct + joined) / 2;
		if (middle === distinct || middle === joined) break;
		const gap = relativeGap(middle);
		if (gap !== null && gap > 1) distinct = middle;
		else joined = middle;
	}
	// Un pas en arrière, du côté de la sonde qui voyait l'écart
	const backwards = Math.sign(probes[last].x - probes[last + 1].x);
	const before = joined + backwards * 1e-6 * Math.max(1, Math.abs(joined));
	const gapBefore = relativeGap(before);
	return gapBefore === null || gapBefore <= ABRUPT_JOIN_FACTOR;
}

// =============================================================================
// Asymptotes horizontales
// =============================================================================

/**
 * Les asymptotes horizontales, par les limites estimées en ±∞.
 *
 * Méthode :
 * 1. Évaluer f en de grandes abscisses.
 * 2. Vérifier que les valeurs convergent.
 * 3. Si oui, y = la limite.
 *
 * @param evaluator - f, qui rend `null` hors du domaine
 * @param expression - L'expression, pour confirmer la limite exactement
 * @returns Les asymptotes horizontales trouvées
 */
export function numericHorizontalAsymptotes(
	evaluator: (x: number) => number | null,
	expression?: MathNode
): NumericHorizontalAsymptote[] {
	const asymptotes: NumericHorizontalAsymptote[] = [];

	// Le numérique d'abord, le symbolique en renfort : il ne fait qu'AJOUTER
	// une limite que les sondes voient converger trop lentement (ln(x)/√x vaut
	// encore 0,032 en x = 137 299), ou CONFIRMER celle qu'elles trouvent, avec
	// son écriture exacte. En désaccord, le numérique garde la main.
	const resolve = (sign: 1 | -1): { y: number; exactLatex?: string } | null => {
		const numeric =
			estimateLimit(
				evaluator,
				LARGE_X_VALUES.map((x) => sign * x)
			) ??
			estimateLimit(
				evaluator,
				HUGE_X_VALUES.map((x) => sign * x)
			);
		const exact = expression ? symbolicLimit(expression, sign) : null;
		if (exact === null) return numeric === null ? null : { y: numeric };
		if (numeric === null) return exact;
		const agree = Math.abs(numeric - exact.y) <= LIMIT_TOLERANCE * Math.max(1, Math.abs(exact.y));
		return agree ? exact : { y: numeric };
	};
	const right = resolve(1);
	const left = resolve(-1);
	const limitRight = right?.y ?? null;
	const limitLeft = left?.y ?? null;
	const latexOf = (y: number): { exactLatex?: string } => {
		const latex = [right, left].find((limit) => limit?.y === y)?.exactLatex;
		return latex === undefined ? {} : { exactLatex: latex };
	};

	// Une fonction constante n'est pas sa propre asymptote : le pointillé se
	// poserait exactement sur la courbe. Les obliques et les courbes refusent
	// déjà ce cas.
	//
	// Chaque direction est jugée séparément : exiger que les DEUX limites
	// existent laissait passer la demi-constante `x < 0 ? null : 3`.
	const differsRight = limitRight !== null && differsFromPolynomial(evaluator, [limitRight], 1);
	const differsLeft = limitLeft !== null && differsFromPolynomial(evaluator, [limitLeft], -1);
	const usableRight = limitRight !== null && differsRight ? limitRight : null;
	const usableLeft = limitLeft !== null && differsLeft ? limitLeft : null;
	if (usableRight === null && usableLeft === null) return [];

	if (usableRight !== null && usableLeft !== null) {
		// Les deux limites existent
		if (Math.abs(usableRight - usableLeft) < LIMIT_TOLERANCE) {
			const exact = right?.exactLatex !== undefined ? right : left;
			const exactOfEither = exact?.exactLatex !== undefined ? { exactLatex: exact.exactLatex } : {};
			// La même limite des deux côtés
			asymptotes.push({
				y: exact?.exactLatex !== undefined ? exact.y : (usableRight + usableLeft) / 2,
				direction: 'both',
				// Même limite des deux côtés, à la tolérance près : l'écriture exacte
				// d'un côté vaut pour l'autre ((1 + 1/x)^x : e, que le moteur ne
				// trouve qu'en +∞).
				...exactOfEither
			});
		} else {
			// Deux limites différentes
			asymptotes.push({
				y: usableRight,
				direction: 'right',
				...latexOf(usableRight)
			});
			asymptotes.push({
				y: usableLeft,
				direction: 'left',
				...latexOf(usableLeft)
			});
		}
	} else if (usableRight !== null) {
		asymptotes.push({
			y: usableRight,
			direction: 'right',
			...latexOf(usableRight)
		});
	} else if (usableLeft !== null) {
		asymptotes.push({
			y: usableLeft,
			direction: 'left',
			...latexOf(usableLeft)
		});
	}

	return asymptotes;
}

/** Limites symboliques par expression et par sens : `evaluateLimit` coûte. */
const symbolicLimitCache = new WeakMap<MathNode, Map<1 | -1, SymbolicLimit | null>>();

interface SymbolicLimit {
	readonly y: number;
	readonly exactLatex: string;
}

/**
 * La limite FINIE de l'expression en ±∞, établie symboliquement, ou `null`
 * (infinie, inexistante, hors de portée, ou analyse en échec).
 */
function symbolicLimit(expression: MathNode, sign: 1 | -1): SymbolicLimit | null {
	let bySign = symbolicLimitCache.get(expression);
	if (!bySign) {
		bySign = new Map();
		symbolicLimitCache.set(expression, bySign);
	}
	if (bySign.has(sign)) return bySign.get(sign) ?? null;

	let found: SymbolicLimit | null = null;
	try {
		const result = evaluateLimit(expression, 'x', infinity(sign === 1 ? 'positive' : 'negative'));
		if (result.status === 'exact' && result.value !== null) {
			const y = evaluateNodeToApproximatedNumber(result.value);
			if (Number.isFinite(y)) found = { y, exactLatex: `y = ${toLatex(result.value)}` };
		}
	} catch {
		// Hors de portée du moteur : le numérique reste seul.
	}
	bySign.set(sign, found);
	return found;
}

/**
 * La limite de f estimée sur une suite d'abscisses, ou `null` si les valeurs
 * ne convergent pas.
 */
export function estimateLimit(
	evaluator: (x: number) => number | null,
	xValues: readonly number[] | number[]
): number | null {
	const values: number[] = [];

	for (const x of xValues) {
		const y = evaluator(x);
		if (y === null || !isFinite(y)) return null;
		values.push(y);
	}

	// Les écarts doivent rétrécir — ou être DÉJÀ nuls.
	//
	// ⚠️ `diff >= prevDiff * 0.9` rejetait `0 >= 0`, donc une limite atteinte
	// exactement au flottant près : exp(-x) vaut 0 dès x = -750, la sigmoïde
	// vaut 1 dès x = 40. Ces deux fonctions n'avaient aucune asymptote.
	for (let i = 2; i < values.length; i++) {
		const diff = Math.abs(values[i] - values[i - 1]);
		const prevDiff = Math.abs(values[i - 1] - values[i - 2]);

		if (diff === 0) continue;
		if (diff >= prevDiff * 0.9) return null;
	}

	// Les deux dernières valeurs doivent être assez proches
	const lastTwo = values.slice(-2);
	if (Math.abs(lastTwo[0] - lastTwo[1]) > LIMIT_TOLERANCE) {
		return null;
	}

	// La dernière valeur, sauf si elle est plus petite que l'incertitude de
	// l'estimation : ln(x)/x vaut encore 8,6·10⁻⁵ à la dernière sonde.
	return snapToZero(values[values.length - 1], Math.abs(lastTwo[0] - lastTwo[1]));
}

/**
 * Une estimation plus petite que sa propre incertitude ne se distingue pas de
 * 0 : on rend 0. Sinon, l'élève lit `y = 0.00008616` au lieu de `y = 0`.
 */
function snapToZero(value: number, uncertainty: number): number {
	return Math.abs(value) <= uncertainty ? 0 : value;
}

// =============================================================================
// Asymptotes obliques
// =============================================================================

/**
 * Les asymptotes obliques y = mx + b en ±∞.
 *
 * Méthode : ajustement d'une droite sur de grandes abscisses, extrapolé
 * (`fitPolynomialBranch`) ; une pente nulle est une horizontale, écartée.
 *
 * @param evaluator - f, qui rend `null` hors du domaine
 * @returns Les asymptotes obliques trouvées
 */
export function numericObliqueAsymptotes(
	evaluator: (x: number) => number | null
): NumericObliqueAsymptote[] {
	const asymptotes: NumericObliqueAsymptote[] = [];

	const obliqueRight = estimateObliqueAsymptote(evaluator, 1);
	const obliqueLeft = estimateObliqueAsymptote(evaluator, -1);

	if (obliqueRight !== null && obliqueLeft !== null) {
		// La même asymptote des deux côtés ?
		if (
			Math.abs(obliqueRight.m - obliqueLeft.m) < LIMIT_TOLERANCE &&
			Math.abs(obliqueRight.b - obliqueLeft.b) < LIMIT_TOLERANCE
		) {
			asymptotes.push({
				m: (obliqueRight.m + obliqueLeft.m) / 2,
				b: (obliqueRight.b + obliqueLeft.b) / 2,
				direction: 'both'
			});
		} else {
			asymptotes.push({
				...obliqueRight,
				direction: 'right'
			});
			asymptotes.push({
				...obliqueLeft,
				direction: 'left'
			});
		}
	} else if (obliqueRight !== null) {
		asymptotes.push({
			...obliqueRight,
			direction: 'right'
		});
	} else if (obliqueLeft !== null) {
		asymptotes.push({
			...obliqueLeft,
			direction: 'left'
		});
	}

	return asymptotes;
}

/**
 * La pente m et l'ordonnée à l'origine b d'une oblique, d'un côté.
 */
function estimateObliqueAsymptote(
	evaluator: (x: number) => number | null,
	sign: 1 | -1
): { m: number; b: number } | null {
	const coefficients = fitPolynomialBranch(evaluator, 1, sign);
	if (coefficients === null) return null;

	const [b, m] = coefficients;
	// Une pente nulle décrit une horizontale : ce n'est pas notre affaire.
	if (Math.abs(m) < LIMIT_TOLERANCE) return null;
	if (!differsFromPolynomial(evaluator, coefficients, sign)) return null;

	return { m, b };
}

// =============================================================================
// Asymptotes courbes
// =============================================================================

/**
 * Asymptotes **courbes** : le polynôme de degré ≥ 2 dont la courbe se rapproche.
 *
 * `(x³ + 1)/x` suit `y = x²`, `(x³ + 2x² - x + 1)/(x - 1)` suit
 * `y = x² + 3x + 2`. Les degrés 0 et 1 relèvent des asymptotes horizontales et
 * obliques, déjà traitées ailleurs ; on ne les rend pas deux fois.
 *
 * @param evaluator - f, qui rend `null` hors du domaine
 * @returns Les asymptotes courbes trouvées
 */
export function numericPolynomialAsymptotes(
	evaluator: (x: number) => number | null
): NumericPolynomialAsymptote[] {
	const asymptotes: NumericPolynomialAsymptote[] = [];

	const branch = (sign: 1 | -1): number[] | null => {
		const coefficients = fitAsymptoteBranch(evaluator, sign);
		if (coefficients === null || coefficients.length < 3) return null;
		if (!differsFromPolynomial(evaluator, coefficients, sign)) return null;
		return coefficients;
	};

	const right = branch(1);
	const left = branch(-1);

	const same =
		right !== null &&
		left !== null &&
		right.length === left.length &&
		right.every((c, k) => Math.abs(c - left[k]) < COEFFICIENT_TOLERANCE * Math.max(Math.abs(c), 1));

	if (same && right !== null) {
		asymptotes.push({ coefficients: right, direction: 'both' });
	} else {
		if (right !== null) asymptotes.push({ coefficients: right, direction: 'right' });
		if (left !== null) asymptotes.push({ coefficients: left, direction: 'left' });
	}

	return asymptotes;
}
