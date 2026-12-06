/**
 * Statistiques — fonctions spéciales des lois (chantier lois-post-bac, PR L1a)
 *
 * ln Γ, fonctions gamma et bêta incomplètes régularisées, et les probabilités
 * « brutes » de Poisson et binomiale qui leur servent de facteur. Réécrites à
 * partir des formules (aucun code repris d'une bibliothèque, décision de David
 * du 2026-12-06) ; les valeurs sont comparées à SciPy
 * (`__tests__/lois-reference.test.ts`, écart relatif 1e-10).
 *
 * Précision RELATIVE gardée loin du centre et pour les grands paramètres
 * (n, λ jusqu'à 10⁶) : les probabilités ponctuelles ne passent pas par une
 * différence de ln Γ (qui perdrait ~ 10⁻⁹ pour n = 10⁶), mais par la méthode
 * du point-selle de C. Loader (« Fast and accurate computation of binomial
 * probabilities », 2000) : l'erreur de Stirling δ(n) et la déviance bd0.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/special-functions
 */

// =============================================================================
// Types
// =============================================================================

/** Les deux queues d'une loi en un point : P(X ⩽ x) et P(X > x), chacune précise */
export interface TailPair {
	readonly lower: number;
	readonly upper: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** ½ ln(2π) */
const HALF_LOG_TWO_PI = 0.5 * Math.log(2 * Math.PI);

/**
 * Coefficients de la série de Stirling, B₂ₖ / (2k(2k − 1)) : ln Γ(x + 1) −
 * [(x + ½) ln x − x + ½ ln 2π] ≈ Σ c_k / x^(2k − 1)
 */
const STIRLING_SERIES = [
	1 / 12,
	-1 / 360,
	1 / 1260,
	-1 / 1680,
	1 / 1188,
	-691 / 360360,
	1 / 156,
	-3617 / 122400
];

/** À partir de là, la série de Stirling suffit (dernier terme ≈ 10⁻¹⁸) */
const STIRLING_SERIES_FROM = 15;

/** Itérations au plus d'une série ou d'une fraction continue (≈ √paramètre pour 10⁶) */
const MAX_ITERATIONS = 200_000;

const EPSILON = 1e-16;

/** Garde de l'algorithme de Lentz contre une division par 0 */
const TINY = 1e-300;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Erreur de la formule de Stirling, δ(x) = ln Γ(x + 1) − [(x + ½) ln x − x +
 * ½ ln 2π], pour x > 0. Au-delà de 15 : la série ; en deçà, la relation
 * δ(x) = δ(x + 1) + (x + ½) ln(1 + 1/x) − 1, chaque terme petit et calculé
 * sans perte (log1p).
 */
export function stirlingError(x: number): number {
	let correction = 0;
	let y = x;
	while (y < STIRLING_SERIES_FROM) {
		correction += (y + 0.5) * Math.log1p(1 / y) - 1;
		y += 1;
	}
	const inverse = 1 / y;
	const inverseSquared = inverse * inverse;
	let power = inverse;
	let sum = 0;
	for (const coefficient of STIRLING_SERIES) {
		sum += coefficient * power;
		power *= inverseSquared;
	}
	return sum + correction;
}

/** ln Γ(x) pour x > 0 : δ(x) + (x − ½) ln x − x + ½ ln 2π */
export function logGamma(x: number): number {
	return stirlingError(x) + (x - 0.5) * Math.log(x) - x + HALF_LOG_TWO_PI;
}

/**
 * Déviance bd0(x, m) = x ln(x/m) + m − x (x ⩾ 0, m > 0), sans perte quand x est
 * proche de m : avec v = (x − m)/(x + m), ln(x/m) = 2 artanh v, d'où
 * bd0 = (x − m)·v + 2x (v³/3 + v⁵/5 + …).
 */
export function deviance(x: number, m: number): number {
	if (x === 0) return m;
	if (Math.abs(x - m) >= 0.1 * (x + m)) return x * Math.log(x / m) + m - x;
	const v = (x - m) / (x + m);
	const vSquared = v * v;
	let sum = (x - m) * v;
	let term = 2 * x * v;
	for (let j = 1; j < 1000; j++) {
		term *= vSquared;
		const next = sum + term / (2 * j + 1);
		if (next === sum) break;
		sum = next;
	}
	return sum;
}

/**
 * e^(−λ) λᵏ / Γ(k + 1) pour k réel ⩾ 0 et λ ⩾ 0 : la probabilité de Poisson,
 * prolongée aux k non entiers (facteur de la gamma incomplète).
 */
export function poissonDensityRaw(k: number, lambda: number): number {
	if (lambda === 0) return k === 0 ? 1 : 0;
	if (k < 0) return 0;
	if (k === 0) return Math.exp(-lambda);
	return Math.exp(-stirlingError(k) - deviance(k, lambda)) / Math.sqrt(2 * Math.PI * k);
}

/**
 * Γ(n + 1) / (Γ(k + 1) Γ(n − k + 1)) pᵏ qⁿ⁻ᵏ pour 0 ⩽ k ⩽ n réels, q = 1 − p
 * donné à part (sa précision compte quand p est proche de 1).
 */
export function binomialDensityRaw(k: number, n: number, p: number, q: number): number {
	if (k < 0 || k > n) return 0;
	if (p === 0) return k === 0 ? 1 : 0;
	if (q === 0) return k === n ? 1 : 0;
	if (k === 0) return n === 0 ? 1 : Math.exp(n * (p < 0.5 ? Math.log1p(-p) : Math.log(q)));
	if (k === n) return Math.exp(n * (q < 0.5 ? Math.log1p(-q) : Math.log(p)));
	const logPart =
		stirlingError(n) -
		stirlingError(k) -
		stirlingError(n - k) -
		deviance(k, n * p) -
		deviance(n - k, n * q);
	return Math.exp(logPart) / Math.sqrt((2 * Math.PI * k * (n - k)) / n);
}

/**
 * Fonctions gamma incomplètes régularisées, P(a, x) (`lower`) et Q(a, x)
 * (`upper`), a > 0. La plus petite est calculée directement : la série
 * P = e^(−x) xᵃ/Γ(a + 1) · Σ xⁿ/((a + 1)…(a + n)) sous x < a + 1, la fraction
 * continue de Q (Lentz) au-dessus ; l'autre en est le complément.
 */
export function gammaRegularized(a: number, x: number): TailPair {
	if (x <= 0) return { lower: 0, upper: 1 };
	if (x === Infinity) return { lower: 1, upper: 0 };
	const factor = poissonDensityRaw(a, x);
	if (x < a + 1) {
		let term = 1;
		let sum = 1;
		for (let n = 1; n < MAX_ITERATIONS; n++) {
			term *= x / (a + n);
			sum += term;
			if (term < sum * EPSILON) break;
		}
		const lower = factor * sum;
		return { lower, upper: 1 - lower };
	}
	// Q(a, x) = e^(−x) xᵃ/Γ(a) · 1/(x + 1 − a − 1(1 − a)/(x + 3 − a − 2(2 − a)/(…)))
	let b = x + 1 - a;
	let c = 1 / TINY;
	let d = 1 / b;
	let fraction = d;
	for (let i = 1; i < MAX_ITERATIONS; i++) {
		const coefficient = -i * (i - a);
		b += 2;
		d = coefficient * d + b;
		if (Math.abs(d) < TINY) d = TINY;
		c = b + coefficient / c;
		if (Math.abs(c) < TINY) c = TINY;
		d = 1 / d;
		const delta = d * c;
		fraction *= delta;
		if (Math.abs(delta - 1) < EPSILON) break;
	}
	const upper = a * factor * fraction;
	return { lower: 1 - upper, upper };
}

/**
 * Fraction continue de la bêta incomplète, 1/(1 + d₁/(1 + d₂/(1 + …))) avec
 * d₂ₘ₊₁ = −(a + m)(a + b + m)x / ((a + 2m)(a + 2m + 1)) et
 * d₂ₘ = m(b − m)x / ((a + 2m − 1)(a + 2m)) ; converge vite sous
 * x < (a + 1)/(a + b + 2). Algorithme de Lentz.
 */
function betaContinuedFraction(x: number, a: number, b: number): number {
	let c = 1;
	let d = 1 - ((a + b) * x) / (a + 1);
	if (Math.abs(d) < TINY) d = TINY;
	d = 1 / d;
	let fraction = d;
	for (let m = 1; m < MAX_ITERATIONS; m++) {
		const even = (m * (b - m) * x) / ((a + 2 * m - 1) * (a + 2 * m));
		d = 1 + even * d;
		if (Math.abs(d) < TINY) d = TINY;
		c = 1 + even / c;
		if (Math.abs(c) < TINY) c = TINY;
		d = 1 / d;
		fraction *= d * c;
		const odd = (-(a + m) * (a + b + m) * x) / ((a + 2 * m) * (a + 2 * m + 1));
		d = 1 + odd * d;
		if (Math.abs(d) < TINY) d = TINY;
		c = 1 + odd / c;
		if (Math.abs(c) < TINY) c = TINY;
		d = 1 / d;
		const delta = d * c;
		fraction *= delta;
		if (Math.abs(delta - 1) < EPSILON) break;
	}
	return fraction;
}

/**
 * Bêta incomplète régularisée I_x(a, b) (`lower`) et 1 − I_x(a, b) (`upper`),
 * a, b > 0, avec y = 1 − x donné à part (sans perte quand x est proche de 1).
 * Facteur xᵃ yᵇ / (a B(a, b)) = binomialDensityRaw(a, a + b, x, y) · b/(a + b) ;
 * la queue du côté de x est calculée directement, l'autre en complément.
 */
export function betaRegularized(x: number, y: number, a: number, b: number): TailPair {
	if (x <= 0) return { lower: 0, upper: 1 };
	if (y <= 0) return { lower: 1, upper: 0 };
	if (x < (a + 1) / (a + b + 2)) {
		const lower =
			((binomialDensityRaw(a, a + b, x, y) * b) / (a + b)) * betaContinuedFraction(x, a, b);
		return { lower, upper: 1 - lower };
	}
	const upper =
		((binomialDensityRaw(b, a + b, y, x) * a) / (a + b)) * betaContinuedFraction(y, b, a);
	return { lower: 1 - upper, upper };
}
