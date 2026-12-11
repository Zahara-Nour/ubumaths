/**
 * Tests d'hypothèse et intervalles de confiance : cas limites, refus, conditions
 * (chantier lois-post-bac, PR L2a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 1, § 2).
 * Les valeurs elles-mêmes sont dans `tests-reference.test.ts`.
 */
import { describe, it, expect } from 'vitest';
import {
	criticalValue,
	exactBinomialPValue,
	exactBinomialRegion,
	goodnessOfFitTest,
	independenceTest,
	meanZTest,
	pValueOf,
	proportionTest,
	studentTest,
	twoProportionsTest,
	twoSampleStudentTest
} from '../hypothesis-tests';
import { meanInterval, meanIntervalKnownSigma, proportionInterval } from '../confidence';
import { pairedDifferences, sampleSummary } from '../sample';

describe('échantillon', () => {
	it('une seule valeur : s indéfini ; liste vide refusée', () => {
		expect(sampleSummary([4]).deviation).toBeNaN();
		expect(() => sampleSummary([])).toThrow(RangeError);
	});

	it('différences appariées ; longueurs différentes refusées', () => {
		expect(pairedDifferences([5, 7], [3, 9])).toEqual([2, -2]);
		expect(() => pairedDifferences([1, 2], [1])).toThrow(RangeError);
	});
});

describe('une proportion', () => {
	it('conditions rappelées : 3 sur 20 avec p₀ = 0,1 ne les remplit pas (Q-L2-3)', () => {
		const result = proportionTest(3, 20, 0.1, 'greater');
		expect(result.conditions.map((c) => [c.label, c.met])).toEqual([
			['n', false],
			['n × p₀', false],
			['n × (1 − p₀)', true]
		]);
		// Le test z se fait quand même, la p-valeur exacte est à côté
		expect(result.pValue).toBeGreaterThan(0);
		expect(result.exactPValue).not.toBeNull();
	});

	it('58 sur 100, p₀ = 0,5 : conditions remplies', () => {
		expect(proportionTest(58, 100, 0.5, 'two-sided').conditions.every((c) => c.met)).toBe(true);
	});

	it('paramètres impossibles : RangeError', () => {
		expect(() => proportionTest(58, 40, 0.5, 'two-sided')).toThrow(RangeError);
		expect(() => proportionTest(2, 10, 0, 'two-sided')).toThrow(RangeError);
		expect(() => proportionTest(2, 10, 1.2, 'two-sided')).toThrow(RangeError);
		expect(() => proportionTest(2.5, 10, 0.5, 'two-sided')).toThrow(RangeError);
	});

	it('p-valeur exacte bilatérale : 1 au mode, et sur le second mode quand (n + 1)p₀ est entier', () => {
		expect(exactBinomialPValue(5, 10, 0.5, 'two-sided')).toBe(1);
		// B(9 ; 0,5) : P(X = 4) = P(X = 5)
		expect(exactBinomialPValue(4, 9, 0.5, 'two-sided')).toBe(1);
		expect(exactBinomialPValue(5, 9, 0.5, 'two-sided')).toBe(1);
	});

	it('p-valeur exacte unilatérale aux bords du support', () => {
		expect(exactBinomialPValue(0, 50, 0.2, 'greater')).toBe(1);
		expect(exactBinomialPValue(50, 50, 0.9, 'less')).toBe(1);
	});
});

describe('deux proportions', () => {
	it('aucune réussite, ou que des réussites : la statistique n’existe pas', () => {
		const none = twoProportionsTest(
			{ successes: 0, trials: 20 },
			{ successes: 0, trials: 30 },
			'two-sided'
		);
		expect(none).toEqual({
			ok: false,
			message: 'Aucune réussite dans les deux échantillons : la statistique z n’existe pas.'
		});
		const all = twoProportionsTest(
			{ successes: 20, trials: 20 },
			{ successes: 30, trials: 30 },
			'two-sided'
		);
		expect(all.ok).toBe(false);
	});
});

describe('Student', () => {
	it('valeurs toutes égales : refus en français', () => {
		expect(studentTest(sampleSummary([3, 3, 3]), 2, 'two-sided')).toEqual({
			ok: false,
			message: 'Les valeurs sont toutes égales (s = 0) : la statistique t n’existe pas.'
		});
	});

	it('une seule valeur : refus', () => {
		expect(studentTest(sampleSummary([3]), 2, 'two-sided').ok).toBe(false);
	});

	it('deux échantillons : une seule valeur dans l’un, ou tout égal partout', () => {
		expect(twoSampleStudentTest(sampleSummary([1]), sampleSummary([1, 2]), 'two-sided').ok).toBe(
			false
		);
		expect(
			twoSampleStudentTest(sampleSummary([2, 2]), sampleSummary([5, 5, 5]), 'two-sided').ok
		).toBe(false);
	});

	it('Welch : ν non entier, entre min(n₁, n₂) − 1 et n₁ + n₂ − 2', () => {
		const result = twoSampleStudentTest(
			sampleSummary([5.1, 4.8, 6.2, 5.5, 4.9, 5.7, 6.0, 5.3]),
			sampleSummary([5.9, 6.4, 6.1, 7.0, 6.6, 5.8, 6.9, 6.3, 6.7, 7.2, 6.0]),
			'two-sided'
		);
		expect(result.ok).toBe(true);
		if (!result.ok || result.value.law.kind !== 'student') return;
		const df = result.value.law.df;
		expect(Number.isInteger(df)).toBe(false);
		expect(df).toBeGreaterThanOrEqual(7);
		expect(df).toBeLessThanOrEqual(17);
	});

	it('Welch : s minuscules ou immenses, ν et p restent finis (revue de L2a)', () => {
		for (const scale of [1e-155, 1e-200, 1e155]) {
			for (const equalVariances of [false, true]) {
				const result = twoSampleStudentTest(
					{ count: 10, mean: 0, deviation: scale },
					{ count: 12, mean: scale, deviation: 2 * scale },
					'two-sided',
					equalVariances
				);
				if (!result.ok) throw new Error(result.message);
				const { law, pValue, statistic } = result.value;
				expect(law.kind === 'student' && Number.isFinite(law.df)).toBe(true);
				expect(Number.isFinite(statistic)).toBe(true);
				expect(pValue).toBeGreaterThan(0);
				expect(pValue).toBeLessThanOrEqual(1);
			}
		}
	});

	it('Welch : ν identique à l’échelle près', () => {
		const df = (scale: number) => {
			const result = twoSampleStudentTest(
				{ count: 8, mean: 5, deviation: 0.5 * scale },
				{ count: 11, mean: 6, deviation: 0.45 * scale },
				'two-sided'
			);
			if (!result.ok || result.value.law.kind !== 'student') throw new Error('test refusé');
			return result.value.law.df;
		};
		expect(df(1e-150)).toBeCloseTo(df(1), 10);
		expect(df(1e150)).toBeCloseTo(df(1), 10);
	});

	it('résumé impossible : RangeError, jamais le message « s = 0 » (revue de L2a)', () => {
		expect(() => sampleSummary([1, 2, NaN])).toThrow(RangeError);
		expect(() => sampleSummary([1, 2, 1e308, 1e308])).toThrow(RangeError);
		expect(() => studentTest({ count: 5, mean: 1, deviation: -1 }, 0, 'two-sided')).toThrow(
			RangeError
		);
		expect(() =>
			twoSampleStudentTest(
				{ count: 5, mean: 1, deviation: -1 },
				{ count: 5, mean: 1, deviation: 1 },
				'two-sided'
			)
		).toThrow(RangeError);
		expect(() => meanZTest({ count: 5, mean: NaN }, 1, 0, 'two-sided')).toThrow(RangeError);
		expect(() => meanInterval({ count: 5, mean: Infinity, deviation: 1 }, 0.95)).toThrow(
			RangeError
		);
	});

	it('t = 0 : p-valeur bilatérale 1, unilatérales ½', () => {
		const law = { kind: 'student', df: 5 } as const;
		expect(pValueOf(law, 'two-sided', 0)).toBe(1);
		expect(pValueOf(law, 'greater', 0)).toBe(0.5);
	});
});

describe('khi-deux', () => {
	it('adéquation : cases attendues < 5 signalées, le test se fait (Q-L2-4)', () => {
		const result = goodnessOfFitTest([3, 8, 9], [0.2, 0.4, 0.4]);
		expect(result.ok).toBe(true);
		if (!result.ok) return;
		expect(result.value.smallExpected).toEqual([[0, 0]]);
		expect(result.value.expected[0][0]).toBeCloseTo(4, 12);
	});

	it('adéquation : la plus grande contribution est celle du plus grand écart', () => {
		const result = goodnessOfFitTest([80, 10, 10], [0.25, 0.5, 0.25]);
		if (!result.ok) throw new Error(result.message);
		const [row] = result.value.contributions;
		expect(row.indexOf(Math.max(...row))).toBe(0);
	});

	it('adéquation : entrées impossibles refusées', () => {
		expect(() => goodnessOfFitTest([5], [1])).toThrow(RangeError);
		expect(() => goodnessOfFitTest([5, 5], [0.5])).toThrow(RangeError);
		expect(() => goodnessOfFitTest([5, 5], [0.5, 0.4])).toThrow(RangeError);
		expect(() => goodnessOfFitTest([5, 5], [1, 0])).toThrow(RangeError);
		expect(() => goodnessOfFitTest([5, -1], [0.5, 0.5])).toThrow(RangeError);
		expect(goodnessOfFitTest([0, 0], [0.5, 0.5]).ok).toBe(false);
	});

	it('indépendance : une ligne vide rend un refus en français', () => {
		expect(
			independenceTest([
				[0, 0],
				[3, 4]
			])
		).toEqual({
			ok: false,
			message:
				'Une ligne ou une colonne du tableau est vide : son effectif attendu est nul, le khi-deux n’existe pas.'
		});
	});

	it('indépendance : tableau trop petit ou irrégulier refusé', () => {
		expect(() => independenceTest([[1, 2]])).toThrow(RangeError);
		expect(() => independenceTest([[1, 2], [3]])).toThrow(RangeError);
	});

	it('le khi-deux se teste à droite seulement', () => {
		const law = { kind: 'chi-squared', df: 3 } as const;
		expect(() => pValueOf(law, 'two-sided', 2)).toThrow(RangeError);
		expect(() => pValueOf(law, 'less', 2)).toThrow(RangeError);
		expect(() => criticalValue(law, 'less', 0.05)).toThrow(RangeError);
	});
});

describe('valeurs critiques', () => {
	it('loi normale, bilatéral 5 % : 1,96', () => {
		expect(criticalValue({ kind: 'normal' }, 'two-sided', 0.05)).toBeCloseTo(1.959964, 6);
		expect(criticalValue({ kind: 'normal' }, 'less', 0.05)).toBeCloseTo(-1.644854, 6);
	});

	it('seuil hors de ]0 ; 1[ refusé', () => {
		expect(() => criticalValue({ kind: 'normal' }, 'two-sided', 0)).toThrow(RangeError);
		expect(() => criticalValue({ kind: 'normal' }, 'two-sided', 5)).toThrow(RangeError);
	});
});

describe('intervalles de confiance', () => {
	it('58 sur 100 à 95 % : [0,483 ; 0,677] (exemple de la phase 0)', () => {
		const result = proportionInterval(58, 100, 0.95);
		expect(result.low).toBeCloseTo(0.483, 3);
		expect(result.high).toBeCloseTo(0.677, 3);
		expect(result.margin).toBeCloseTo(0.097, 3);
		expect(result.clamped).toBe(false);
		expect(result.conditions.every((c) => c.met)).toBe(true);
	});

	it('1 sur 10 : borne basse ramenée à 0, conditions non remplies', () => {
		const result = proportionInterval(1, 10, 0.95);
		expect(result.low).toBe(0);
		expect(result.clamped).toBe(true);
		expect(result.conditions.some((c) => !c.met)).toBe(true);
	});

	it('niveau hors de ]0 ; 1[ refusé', () => {
		expect(() => proportionInterval(5, 10, 95)).toThrow(RangeError);
		expect(() => meanIntervalKnownSigma({ count: 10, mean: 3 }, 1, 1)).toThrow(RangeError);
	});

	it('moyenne : valeurs toutes égales refusées', () => {
		expect(meanInterval(sampleSummary([2, 2, 2]), 0.95).ok).toBe(false);
	});

	it('moyenne, σ connu : x̄ ± 1,96 σ/√n', () => {
		const result = meanIntervalKnownSigma({ count: 25, mean: 10 }, 2, 0.95);
		expect(result.margin).toBeCloseTo(1.959964 * 0.4, 6);
		expect(result.df).toBeNull();
	});
});

describe('région de la p-valeur exacte (L2d-bis)', () => {
	/** P(X = k), X ~ B(n ; p), par la formule */
	function mass(n: number, p: number, k: number): number {
		let c = 1;
		for (let i = 0; i < k; i++) c = (c * (n - i)) / (i + 1);
		return c * p ** k * (1 - p) ** (n - k);
	}

	it('unilatérale : une queue, du côté de H₁', () => {
		expect(exactBinomialRegion(3, 20, 0.1, 'greater')).toEqual({ below: null, above: 3 });
		expect(exactBinomialRegion(3, 20, 0.1, 'less')).toEqual({ below: 3, above: null });
	});

	it('bilatérale, deux morceaux non symétriques : X ⩽ 0 et X ⩾ 3 pour 3 sur 20, p₀ = 0,1', () => {
		expect(exactBinomialRegion(3, 20, 0.1, 'two-sided')).toEqual({ below: 0, above: 3 });
	});

	it('bilatérale, k sous le mode ; queue opposée vide', () => {
		expect(exactBinomialRegion(1, 30, 0.3, 'two-sided').below).toBe(1);
		// P(X = 0) de B(5 ; 0,5) : seule X = 5 est aussi peu probable
		expect(exactBinomialRegion(0, 5, 0.5, 'two-sided')).toEqual({ below: 0, above: 5 });
		// 0 sur 2, p₀ = 0,6 : P(X = 2) = 0,36 > P(X = 0) = 0,16, rien de l'autre côté
		expect(exactBinomialRegion(0, 2, 0.6, 'two-sided')).toEqual({ below: 0, above: null });
	});

	it('k aussi probable que le mode : toutes les valeurs', () => {
		expect(exactBinomialRegion(5, 10, 0.5, 'two-sided')).toEqual({ below: 10, above: null });
	});

	it('la p-valeur exacte est la somme des P(X = j) de la région', () => {
		const cases: [number, number, number][] = [
			[3, 20, 0.1],
			[7, 20, 0.1],
			[12, 25, 0.3],
			[1, 40, 0.08],
			[18, 20, 0.7]
		];
		for (const [k, n, p] of cases) {
			for (const side of ['two-sided', 'greater', 'less'] as const) {
				const { below, above } = exactBinomialRegion(k, n, p, side);
				let sum = 0;
				for (let j = 0; j <= n; j++) {
					if ((below !== null && j <= below) || (above !== null && j >= above)) {
						sum += mass(n, p, j);
					}
				}
				expect(exactBinomialPValue(k, n, p, side)).toBeCloseTo(Math.min(1, sum), 12);
			}
		}
	});
});
