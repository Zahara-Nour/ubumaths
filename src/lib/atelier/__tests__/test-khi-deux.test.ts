/**
 * `.test adéquation`, `.test indépendance` — les tests du khi-deux (chantier
 * lois-post-bac, PR L2e ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 1 et § 4, Q-L2-4), le tableau observé / attendu / contributions, et le
 * bouton « Tester l'indépendance » sous `.croiser`.
 *
 * Valeurs de référence : `tests/fixtures/lois/tests-reference.json` (mpmath à
 * 50 chiffres, SciPy en contre-vérification, L2a), sauf mention.
 */

import { describe, it, expect } from 'vitest';
import { readFileSync } from 'node:fs';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import type {
	ChiSquaredTableScene,
	CrossTableScene,
	DensityScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';

// =============================================================================
// Helpers
// =============================================================================

interface Reference {
	goodnessOfFit: { observed: number[]; statistic: number; df: number; pValue: number }[];
	independence: { table: number[][]; statistic: number; df: number; pValue: number }[];
}

const REFERENCE = JSON.parse(
	readFileSync('tests/fixtures/lois/tests-reference.json', 'utf8')
) as Reference;

function session(lists: Record<string, string> = {}, lines: readonly string[] = []): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	const s = { atelier, engine: new WebReplEngine() };
	for (const line of lines) runInput(s, line);
	return s;
}

function answer(input: string, s: CalcSession): string {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.output ?? '';
}

function refusal(input: string, s: CalcSession): string {
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

/** Le dessin du test et son tableau */
function drawing(
	input: string,
	s: CalcSession
): { scene: DensityScene; table: ChiSquaredTableScene } {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	const chart = result.chart;
	if (chart?.kind !== 'densite' || chart.test?.chiTable === undefined) {
		throw new Error('pas de dessin de khi-deux');
	}
	return { scene: chart, table: chart.test.chiTable };
}

/** La valeur écrite après `prefix` dans la réponse (« ≈ 3,04 » → 3,04) */
function numberAfter(text: string, prefix: string): number {
	const line = text.split('\n').find((l) => l.startsWith(prefix));
	const match = line && /[≈=] (−?[\d,]+)/.exec(line.slice(prefix.length));
	if (!match) throw new Error(`« ${prefix} » introuvable dans :\n${text}`);
	return Number(match[1].replace(',', '.').replace('−', '-'));
}

/** Une liste de mots, une entrée par individu, depuis un tableau d'effectifs */
function surveyFrom(
	table: readonly (readonly number[])[],
	rows: readonly string[],
	columns: readonly string[]
): Record<string, string> {
	const L: string[] = [];
	const M: string[] = [];
	table.forEach((line, i) =>
		line.forEach((count, j) => {
			for (let k = 0; k < count; k++) {
				L.push(rows[i]);
				M.push(columns[j]);
			}
		})
	);
	return { L: L.join(' ; '), M: M.join(' ; ') };
}

/** Vingt valeurs de 0 à 4 */
const DONNEES = {
	D: '0 ; 1 ; 1 ; 2 ; 2 ; 2 ; 3 ; 1 ; 0 ; 4 ; 2 ; 1 ; 1 ; 2 ; 3 ; 2 ; 1 ; 2 ; 0 ; 2'
};

/** Dix élèves : fille ou garçon, oui ou non */
const ENQUETE = {
	L: 'fille ; garçon ; fille ; garçon ; fille ; fille ; garçon ; garçon ; fille ; garçon',
	M: 'oui ; non ; oui ; oui ; non ; oui ; non ; non ; oui ; non'
};

// =============================================================================
// Adéquation à des probabilités
// =============================================================================

describe('adéquation à des probabilités', () => {
	it('la réponse bâtie pareil (D8), au seuil 5 % (référence : χ² = 3,04, p = 0,2187)', () => {
		const s = session({ O: '30 ; 52 ; 18' });
		expect(answer('.test adéquation ; O ; 1/4 ; 1/2 ; 1/4 au seuil 5 %', s).split('\n')).toEqual([
			'Test du khi-deux d’adéquation',
			'H₀ : les classes de O ont pour probabilités 1/4 ; 1/2 ; 1/4    H₁ : elles ne les ont pas',
			'Conditions : 100 observations, 3 classes ; effectifs attendus tous ⩾ 5 : remplies.',
			'Effectifs observés : 30 ; 52 ; 18   attendus sous H₀ : 25 ; 50 ; 25',
			'Plus grande contribution : classe 3, (O − E)²/E = 1,96',
			'Statistique : χ² = Σ (O − E)²/E = 3,04 ; sous H₀, K suit χ²(2).',
			'p-valeur : P(K ⩾ 3,04) ≈ 0,219',
			'Région de rejet au seuil 5 % : χ² > 5,991.',
			'p ≈ 0,219 ⩾ 0,05 : au seuil de 5 %, on ne rejette pas H₀.'
		]);
	});

	it('les cas de référence : statistique et p-valeur', () => {
		const cases: [string, string][] = [
			['18 ; 22 ; 16 ; 25 ; 19 ; 20', '1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6 ; 1/6'],
			['30 ; 52 ; 18', '0,25 ; 0,5 ; 0,25'],
			['3 ; 8 ; 9', '0,2 ; 0,4 ; 0,4'],
			['80 ; 10 ; 10', '25 % ; 50 % ; 25 %']
		];
		cases.forEach(([observed, probabilities], i) => {
			const reference = REFERENCE.goodnessOfFit[i];
			expect(observed.split(' ; ').map(Number)).toEqual(reference.observed);
			const text = answer(`.test adéquation ; O ; ${probabilities}`, session({ O: observed }));
			// Écrite à deux décimales : l'écart d'arrondi au plus (la valeur exacte : le dessin)
			expect(
				Math.abs(numberAfter(text, 'Statistique : χ² = Σ (O − E)²/E ') - reference.statistic)
			).toBeLessThanOrEqual(0.005 + 1e-12);
			expect(text).toContain(`K suit χ²(${reference.df})`);
			const { scene } = drawing(
				`.test adéquation ; O ; ${probabilities}`,
				session({ O: observed })
			);
			expect(scene.test!.observed.x).toBeCloseTo(reference.statistic, 9);
		});
	});

	it('p-valeur minuscule (référence : 80 ; 10 ; 10, p ≈ 4,6 × 10⁻²⁴) : jamais « = 0 »', () => {
		const reference = REFERENCE.goodnessOfFit[3];
		const text = answer('.test adéquation ; O ; 1/4 ; 1/2 ; 1/4', session({ O: '80 ; 10 ; 10' }));
		const p = text.split('\n').find((l) => l.startsWith('p-valeur'))!;
		const shown = reference.pValue.toPrecision(2).replace('.', ',').split('e')[0];
		expect(p).toContain(shown);
		expect(p).not.toMatch(/= 0\b/);
	});

	it('le tableau : une colonne par classe, la plus grande contribution marquée', () => {
		const { table } = drawing(
			'.test adéquation ; O ; 1/4 ; 1/2 ; 1/4',
			session({ O: '30 ; 52 ; 18' })
		);
		expect(table.layout).toBe('classes');
		expect(table.columnHeaders).toEqual(['classe 1', 'classe 2', 'classe 3']);
		expect(table.cells[0].map((c) => [c.observed, c.expected, c.contribution])).toEqual([
			['30', '25', '1'],
			['52', '50', '0,08'],
			['18', '25', '1,96']
		]);
		expect(table.cells[0].map((c) => c.largest)).toEqual([false, false, true]);
		expect(table.note).toBeNull();
	});

	it('le dessin : χ²(2), « Ouvrir la loi » sur K', () => {
		const { scene } = drawing(
			'.test adéquation ; O ; 1/4 ; 1/2 ; 1/4 au seuil 5 %',
			session({ O: '30 ; 52 ; 18' })
		);
		expect(scene.test!.observed.text).toBe('χ² = 3,04');
		expect(scene.test!.rejection!.bounds.map((b) => b.text)).toEqual(['5,991']);
		expect(scene.test!.openLine).toBe('.khideux K 2 P(K ⩾ 3,04)');
		expect(scene.description).toContain('χ²(2)');
	});

	it('sans accent, et le premier « ; » oublié', () => {
		const s = session({ O: '30 ; 52 ; 18' });
		const expected = answer('.test adéquation ; O ; 1/4 ; 1/2 ; 1/4', s);
		expect(answer('.test adequation ; O ; 1/4 ; 1/2 ; 1/4', s)).toBe(expected);
		expect(answer('.test adéquation O ; 1/4 ; 1/2 ; 1/4', s)).toBe(expected);
	});
});

// =============================================================================
// Adéquation à une loi
// =============================================================================

describe('adéquation à une loi retenue', () => {
	it('binomiale : les classes 0 à n, effectifs attendus sous 5 dits en tête (Q-L2-4)', () => {
		const s = session(DONNEES, ['.binomiale X 4 0,5']);
		const lines = answer('.test adéquation ; D ; X', s).split('\n');
		expect(lines.slice(0, 7)).toEqual([
			'Attention : 2 effectifs attendus sont inférieurs à 5 (1,25 et 1,25) ; le khi-deux est alors peu fiable. Regroupe des classes.',
			'Test du khi-deux d’adéquation',
			'H₀ : les valeurs de D suivent la loi de X, B(4 ; 0,5)    H₁ : elles ne la suivent pas',
			'Conditions : 20 valeurs, 5 classes ; 2 effectifs attendus < 5 : non remplies.',
			'Classes : 0 ; 1 ; 2 ; 3 ; 4',
			'Effectifs observés : 3 ; 6 ; 8 ; 2 ; 1   attendus sous H₀ : 1,25 ; 5 ; 7,5 ; 5 ; 1,25',
			'Plus grande contribution : classe 0, (O − E)²/E = 2,45'
		]);
		// χ² = 2,45 + 0,2 + 1/30 + 1,8 + 0,05 (calcul à la main)
		expect(lines[7]).toBe('Statistique : χ² = Σ (O − E)²/E ≈ 4,53 ; sous H₀, K suit χ²(4).');
	});

	it('le tableau marque d’un astérisque les effectifs attendus sous 5', () => {
		const s = session(DONNEES, ['.binomiale X 4 0,5']);
		const { table } = drawing('.test adéquation ; D ; X', s);
		expect(table.cells[0].map((c) => c.small)).toEqual([true, false, false, false, true]);
		expect(table.note).toBe('* effectif attendu inférieur à 5.');
	});

	it('Poisson : la dernière classe réunit les valeurs d’au-delà (« 4 et plus »)', () => {
		const s = session(DONNEES, ['.poisson Y 1,5']);
		const text = answer('.test adéquation ; D ; Y', s);
		expect(text).toContain('Classes : 0 ; 1 ; 2 ; 3 ; 4 et plus');
		// P(Y ⩾ 4) = 1 − e^(−1,5)(1 + 1,5 + 1,125 + 0,5625) ≈ 0,0656 → 20 × 0,0656 ≈ 1,31
		expect(text).toContain('attendus sous H₀ : 4,46 ; 6,69 ; 5,02 ; 2,51 ; 1,31');
		expect(text).toContain('K suit χ²(4)');
	});

	it('géométrique : classes à partir de 1, la dernière réunie', () => {
		const s = session({ G: '1 ; 1 ; 2 ; 1 ; 3 ; 1 ; 2 ; 5 ; 1 ; 2' }, ['.geometrique Z 0,5']);
		const text = answer('.test adéquation ; G ; Z', s);
		expect(text).toContain('Classes : 1 ; 2 ; 3 ; 4 ; 5 et plus');
		// 10 × (1/2, 1/4, 1/8, 1/16, 1/16)
		expect(text).toContain('attendus sous H₀ : 5 ; 2,5 ; 1,25 ; 0,63 ; 0,63');
	});

	it('loi donnée par un tableau, uniforme discrète', () => {
		const table = session({ T: '1 ; 2 ; 2 ; 3 ; 3 ; 3' }, ['.loi X 1 ; 2 ; 3 : 1/6 ; 1/3 ; 1/2']);
		const text = answer('.test adéquation ; T ; X', table);
		expect(text).toContain('Effectifs observés : 1 ; 2 ; 3   attendus sous H₀ : 1 ; 2 ; 3');
		expect(text).toContain('χ² = Σ (O − E)²/E = 0 ;');
		const uniform = session({ T: '1 ; 2 ; 2 ; 3 ; 3 ; 3' }, ['.uniforme U 1 3']);
		expect(answer('.test adéquation ; T ; U', uniform)).toContain('attendus sous H₀ : 2 ; 2 ; 2');
	});
});

// =============================================================================
// Indépendance
// =============================================================================

describe('indépendance', () => {
	it('la réponse bâtie pareil, sans seuil : une lecture', () => {
		expect(answer('.test indépendance ; L ; M', session(ENQUETE)).split('\n')).toEqual([
			'Attention : 4 effectifs attendus sont inférieurs à 5 (2,5 ; 2,5 ; 2,5 et 2,5) ; le khi-deux est alors peu fiable. Regroupe des modalités.',
			'Test du khi-deux d’indépendance',
			'H₀ : L et M sont indépendantes    H₁ : L et M ne sont pas indépendantes',
			'Conditions : 10 individus ; 4 effectifs attendus < 5 : non remplies.',
			'Plus grande contribution : case (fille ; oui), (O − E)²/E = 0,9',
			'Statistique : χ² = Σ (O − E)²/E = 3,6 ; sous H₀, K suit χ²(1).',
			'p-valeur : P(K ⩾ 3,6) ≈ 0,058',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 5,8 % des cas environ.'
		]);
	});

	it('les tableaux de référence : statistique, ν et p-valeur', () => {
		const rows = ['a', 'b', 'c'];
		const columns = ['x', 'y', 'z'];
		for (const reference of REFERENCE.independence) {
			const s = session(surveyFrom(reference.table, rows, columns));
			const text = answer('.test indépendance ; L ; M', s);
			// Écrite à deux décimales : l'écart d'arrondi au plus (la valeur exacte : le dessin)
			expect(
				Math.abs(numberAfter(text, 'Statistique : χ² = Σ (O − E)²/E ') - reference.statistic)
			).toBeLessThanOrEqual(0.005 + 1e-12);
			expect(text).toContain(`K suit χ²(${reference.df})`);
			const { scene } = drawing('.test indépendance ; L ; M', s);
			expect(scene.test!.observed.x).toBeCloseTo(reference.statistic, 9);
		}
		// Le second : p = 0,02537
		const s = session(surveyFrom(REFERENCE.independence[1].table, rows, columns));
		expect(answer('.test indépendance ; L ; M au seuil 5 %', s).split('\n').slice(-2)).toEqual([
			'Région de rejet au seuil 5 % : χ² > 9,488.',
			'p ≈ 0,025 < 0,05 : au seuil de 5 %, on rejette H₀.'
		]);
	});

	it('le tableau croisé : observé, attendu, contribution dans chaque case', () => {
		const { table } = drawing('.test indépendance ; L ; M', session(ENQUETE));
		expect(table.layout).toBe('croise');
		expect(table.corner).toBe('L \\ M');
		expect(table.rowHeaders).toEqual(['fille', 'garçon']);
		expect(table.columnHeaders).toEqual(['oui', 'non']);
		expect(table.cells.map((row) => row.map((c) => c.observed))).toEqual([
			['4', '1'],
			['1', '4']
		]);
		expect(table.cells.flat().every((c) => c.expected === '2,5' && c.small)).toBe(true);
		// Égalité : la première case seulement
		expect(table.cells.flat().filter((c) => c.largest)).toHaveLength(1);
		expect(table.legend).toContain('entre parenthèses');
	});

	it('lignes incomplètes écartées, et dites', () => {
		const s = session({ L: 'fille ; garçon ; fille ; ; garçon', M: 'oui ; non ; non ; oui ; oui' });
		expect(answer('.test indépendance ; L ; M', s)).toMatch(/Conditions : 4 individus \(1 ligne/);
	});

	it('sans accent', () => {
		expect(answer('.test independance ; L ; M', session(ENQUETE))).toContain(
			'Test du khi-deux d’indépendance'
		);
	});
});

// =============================================================================
// « Tester l'indépendance » sous `.croiser`
// =============================================================================

describe('« Tester l’indépendance » sous .croiser', () => {
	it('le tableau croisé porte la ligne du bouton', () => {
		const result = runInput(session(ENQUETE), '.croiser L M lignes');
		if (result.kind !== 'commande') throw new Error('refus');
		expect((result.chart as CrossTableScene).independenceLine).toBe('.test indépendance ; L ; M');
	});
});

// =============================================================================
// La mosaïque (L2f, Q-L2-7) : sous `.croiser`, et d'office sous l'indépendance
// =============================================================================

describe('la mosaïque', () => {
	/** fille : oui 4, non 1 ; garçon : oui 1, non 4 */
	const DESCRIPTION =
		'Diagramme en mosaïque de L selon M : oui, 5 individus — fille 80 %, garçon 20 % ; non, 5 individus — fille 20 %, garçon 80 %.';

	it('sous .croiser, quel que soit l’affichage choisi', () => {
		for (const option of ['', ' lignes', ' fréquences']) {
			const result = runInput(session(ENQUETE), `.croiser L M${option}`);
			if (result.kind !== 'commande') throw new Error('refus');
			expect((result.chart as CrossTableScene).mosaic?.chart.description).toBe(DESCRIPTION);
		}
	});

	it('sous un test d’indépendance', () => {
		const { scene } = drawing('.test indépendance ; L ; M', session(ENQUETE));
		expect(scene.test?.mosaic?.chart.description).toBe(DESCRIPTION);
		expect(scene.test?.mosaic?.reading).toBe(
			'Si L et M étaient indépendantes, les découpes seraient à la même hauteur dans toutes les colonnes.'
		);
	});

	it('les lignes incomplètes écartées, comme le tableau', () => {
		const s = session({ L: 'fille ; garçon ; fille ; ; garçon', M: 'oui ; non ; non ; oui ; oui' });
		const { scene } = drawing('.test indépendance ; L ; M', s);
		expect(scene.test?.mosaic?.chart.labels.map((label) => label.text)).toEqual([
			'oui (2)',
			'non (2)'
		]);
	});

	it('pas sous un test d’adéquation', () => {
		const { scene } = drawing(
			'.test adéquation ; O ; 1/4 ; 1/2 ; 1/4',
			session({ O: '30 ; 52 ; 18' })
		);
		expect(scene.test?.mosaic).toBeUndefined();
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('refus qui disent quoi taper', () => {
	it('adéquation : la somme des probabilités, leur nombre, une probabilité nulle', () => {
		const s = session({ O: '30 ; 52 ; 18' });
		expect(refusal('.test adéquation ; O ; 0,3 ; 0,3 ; 0,3', s)).toBe(
			'La somme des probabilités fait 0,9 : elle doit faire 1.'
		);
		expect(refusal('.test adéquation ; O ; 1/2 ; 1/2', s)).toBe(
			'O a 3 classes et tu donnes 2 probabilités : il en faut une par classe.'
		);
		expect(refusal('.test adéquation ; O ; 0 ; 1/2 ; 1/2', s)).toContain('strictement positive');
		expect(refusal('.test adéquation ; O ; 1/4 ; un demi ; 1/4', s)).toContain(
			'.test adéquation ; L ; X'
		);
		expect(refusal('.test adéquation ; O', s)).toContain('.test adéquation ; L ; X');
	});

	it('adéquation : des effectifs non entiers, une liste de mots', () => {
		expect(refusal('.test adéquation ; O ; 1/2 ; 1/2', session({ O: '2,5 ; 3' }))).toContain(
			'des entiers positifs ou nuls (2,5 n’en est pas un)'
		);
		expect(refusal('.test adéquation ; L ; 1/2 ; 1/2', session(ENQUETE))).toContain(
			'L est une liste de mots'
		);
	});

	it('adéquation à une loi : trop de valeurs, somme d’un tableau (revue)', () => {
		const s = session(DONNEES, ['.uniforme U 1 500']);
		expect(refusal('.test adéquation ; D ; U', s)).toContain('plus de 100 valeurs');
		// Le bloc refuse une loi en tableau de somme ≠ 1 : Y n'a pas de loi retenue
		const y = session({ T: '1 ; 2' }, ['.loi Y 1 ; 2 : 0,5 ; 0,4']);
		expect(refusal('.test adéquation ; T ; Y', y)).toContain('Y n’a pas de loi');
		const t = session({ T: '1 ; 2' }, ['.loi X 1 ; 2 ; 3 : 0,5 ; 0,5 ; 0']);
		expect(answer('.test adéquation ; T ; X', t)).toContain(
			'Valeur de probabilité nulle, sans observation, retirée des classes : 3.'
		);
	});

	it('adéquation à une loi : variable sans loi, valeur que la loi ne prend pas, loi à densité', () => {
		const s = session(DONNEES, ['.binomiale X 3 0,5', '.normale N 0 1']);
		expect(refusal('.test adéquation ; D ; Z', s)).toContain('Z n’a pas de loi');
		expect(refusal('.test adéquation ; D ; X', s)).toBe(
			'D contient 4, que X ne prend pas : l’adéquation range chaque valeur observée dans une valeur de la loi.'
		);
		expect(refusal('.test adéquation ; D ; N', s)).toContain('loi à densité');
	});

	it('indépendance : liste de nombres, une seule modalité, la même liste deux fois', () => {
		expect(
			refusal('.test indépendance ; O ; P', session({ O: '1 ; 2 ; 3', P: '4 ; 5 ; 6' }))
		).toContain('.test μ1 ≠ μ2 ; O ; P');
		const one = refusal('.test indépendance ; O ; M', session({ O: '1 ; 2 ; 3', M: 'a ; b ; a' }));
		expect(one).toContain('O est une liste de nombres');
		expect(one).not.toContain('μ1');
		expect(
			refusal('.test indépendance ; L ; M', session({ L: 'a ; a ; a', M: 'x ; y ; x' }))
		).toContain('L n’a qu’une modalité (a)');
		expect(refusal('.test indépendance ; L ; L', session(ENQUETE))).toContain(
			'deux listes différentes'
		);
		expect(refusal('.test indépendance ; L', session(ENQUETE))).toContain(
			'.test indépendance ; L ; M'
		);
	});
});
