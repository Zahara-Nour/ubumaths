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

/** Coefficients aₙ, bₙ (n ⩾ 1) d'une fraction continue b₀ + a₁/(b₁ + a₂/(b₂ + …)) */
type ContinuedFractionTerm = (n: number) => { readonly a: number; readonly b: number };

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
	if (Math.abs(x - m) >= 0.1 * (x + m)) {
		// x/m déborde quand m est minuscule (χ² en x ≈ 10⁻³¹⁰) : ln x − ln m
		const ratio = x / m;
		const logRatio = Number.isFinite(ratio) ? Math.log(ratio) : Math.log(x) - Math.log(m);
		return x * logRatio + m - x;
	}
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
 * Valeur de b₀ + a₁/(b₁ + a₂/(b₂ + …)), évaluée de gauche à droite par
 * l'algorithme de Lentz modifié (Thompson et Barnett, J. Comput. Phys. 64,
 * 1986) : les réduites fₙ = fₙ₋₁·Cₙ·Dₙ, avec Cₙ = bₙ + aₙ/Cₙ₋₁ et
 * Dₙ = 1/(bₙ + aₙDₙ₋₁) ; un 0 est remplacé par `TINY`. Arrêt quand le facteur
 * CₙDₙ ne change plus fₙ.
 */
function continuedFraction(first: number, term: ContinuedFractionTerm): number {
	const nonZero = (value: number): number => (value === 0 ? TINY : value);
	let value = nonZero(first);
	let numeratorRatio = value;
	let inverseDenominator = 0;
	for (let n = 1; n < MAX_ITERATIONS; n++) {
		const { a, b } = term(n);
		inverseDenominator = 1 / nonZero(b + a * inverseDenominator);
		numeratorRatio = nonZero(b + a / numeratorRatio);
		const factor = numeratorRatio * inverseDenominator;
		value *= factor;
		if (Math.abs(factor - 1) < EPSILON) break;
	}
	return value;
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
	// DLMF 8.9.2 (forme paire) : Q(a, x) = e^(−x) xᵃ/Γ(a) / G avec
	// G = (x + 1 − a) − 1(1 − a)/((x + 3 − a) − 2(2 − a)/((x + 5 − a) − …))
	const denominator = continuedFraction(x + 1 - a, (n) => ({
		a: -n * (n - a),
		b: x + 1 - a + 2 * n
	}));
	const upper = (a * factor) / denominator;
	return { lower: 1 - upper, upper };
}

/**
 * Fraction continue de la bêta incomplète (DLMF 8.17.22) : 1/(1 + d₁/(1 +
 * d₂/(1 + …))) avec d₂ₘ₊₁ = −(a + m)(a + b + m)x / ((a + 2m)(a + 2m + 1)) et
 * d₂ₘ = m(b − m)x / ((a + 2m − 1)(a + 2m)) ; converge vite sous
 * x < (a + 1)/(a + b + 2).
 */
function betaContinuedFraction(x: number, a: number, b: number): number {
	const coefficient = (n: number): number => {
		const m = Math.floor(n / 2);
		return n % 2 === 0
			? (m * (b - m) * x) / ((a + n - 1) * (a + n))
			: (-(a + m) * (a + b + m) * x) / ((a + n - 1) * (a + n));
	};
	return 1 / continuedFraction(1, (n) => ({ a: coefficient(n), b: 1 }));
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
