/**
 * `.test` — tests d'une proportion, de deux proportions, d'une moyenne à σ
 * connu (chantier lois-post-bac, PR L2b) et de Student (PR L2c ; phase 0 :
 * `docs/wip/lois-post-bac-phase0-lot2.md` § 1, Q-L2-1 et Q-L2-3), et s dans
 * `.stats` (§ 7, Q-L2-8).
 *
 * Valeurs de référence : SciPy (`norm.sf`, `binom.sf`), calculées à part.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';
import { commandCatalog } from '../commands';

// =============================================================================
// Helpers
// =============================================================================

function session(lists: Record<string, string> = {}): CalcSession {
	const atelier = new Atelier();
	for (const [name, definition] of Object.entries(lists)) {
		atelier.create({ kind: 'list', name, definition });
	}
	return { atelier, engine: new WebReplEngine() };
}

/** La réponse d'une ligne réussie */
function answer(input: string, s: CalcSession = session()): string {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.output ?? '';
}

/** Le message d'une ligne refusée */
function refusal(input: string, s: CalcSession = session()): string {
	const result = runInput(s, input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

/** Dix mesures, de moyenne 12,26 */
const MESURES = { L: '12,1 ; 11,8 ; 12,6 ; 12,4 ; 11,9 ; 12,2 ; 12,8 ; 12 ; 12,5 ; 12,3' };

// =============================================================================
// Cas nominal
// =============================================================================

describe('la commande se découvre', () => {
	it('« test » au catalogue, avec son exemple', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'test');
		expect(entry?.example).toBe('.test p > 0,5 ; 58 sur 100');
		expect(entry?.section).toBe('statistiques');
	});
});

describe('une proportion', () => {
	it('la réponse bâtie pareil, sans seuil : une lecture, pas de conclusion (D2, D8)', () => {
		expect(answer('.test p > 0,5 ; 58 sur 100')).toBe(
			[
				'Test d’une proportion, unilatéral à droite',
				'H₀ : p = 0,5    H₁ : p > 0,5',
				'Conditions : n = 100 ⩾ 30 ; n × p₀ = 50 ⩾ 5 ; n × (1 − p₀) = 50 ⩾ 5 : remplies.',
				'f = 0,58   erreur-type √(p₀(1 − p₀)/n) = 0,05',
				'Statistique : z = (f − p₀) / erreur-type = 1,6 ; sous H₀, Z suit N(0 ; 1).',
				'p-valeur : P(Z ⩾ 1,6) ≈ 0,055',
				'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 5,5 % des cas environ.'
			].join('\n')
		);
	});

	it('au seuil 5 % : la région de rejet, puis « on ne rejette pas H₀ » (jamais « on accepte »)', () => {
		const text = answer('.test p > 0,5 ; 58 sur 100 au seuil 5 %');
		const lines = text.split('\n');
		expect(lines.at(-2)).toBe('Région de rejet au seuil 5 % : z > 1,645.');
		expect(lines.at(-1)).toBe('p ≈ 0,055 ⩾ 0,05 : au seuil de 5 %, on ne rejette pas H₀.');
		expect(text).not.toMatch(/accepte|Lecture/);
	});

	it('au seuil 10 % : on rejette H₀', () => {
		const lines = answer('.test p > 0,5 ; 58 sur 100 au seuil 10 %').split('\n');
		expect(lines.at(-2)).toBe('Région de rejet au seuil 10 % : z > 1,282.');
		expect(lines.at(-1)).toBe('p ≈ 0,055 < 0,1 : au seuil de 10 %, on rejette H₀.');
	});

	it('bilatéral : ≠, et ses graphies sans symbole (!=, <>)', () => {
		for (const sign of ['≠', '!=', '<>']) {
			const text = answer(`.test p ${sign} 0,5 ; 58 sur 100 au seuil 5 %`);
			expect(text).toContain('Test d’une proportion, bilatéral');
			expect(text).toContain('H₀ : p = 0,5    H₁ : p ≠ 0,5');
			expect(text).toContain('p-valeur : P(|Z| ⩾ 1,6) ≈ 0,11');
			expect(text).toContain('Région de rejet au seuil 5 % : |z| > 1,96.');
		}
	});

	it('unilatéral à gauche : <', () => {
		const text = answer('.test p < 0,5 ; 42 sur 100');
		expect(text).toContain('Test d’une proportion, unilatéral à gauche');
		expect(text).toContain('p-valeur : P(Z ⩽ −1,6) ≈ 0,055');
	});

	it('le seuil n’importe où, en pourcentage, en décimal, « au risque »', () => {
		const end = 'p ≈ 0,055 ⩾ 0,05 : au seuil de 5 %, on ne rejette pas H₀.';
		for (const input of [
			'.test au seuil 5 % p > 0,5 ; 58 sur 100',
			'.test p > 0,5 au seuil de 5 % ; 58 sur 100',
			'.test p > 0,5 ; 58 sur 100 ; au seuil 0,05',
			'.test p > 0,5 ; 58 sur 100 au risque 5 %'
		]) {
			expect(answer(input).split('\n').at(-1), input).toBe(end);
		}
	});

	it('p₀ en fraction (un dé) et des milliers avec espace', () => {
		const text = answer('.test p ≠ 1/6 ; 1 200 sur 6 000');
		expect(text).toContain('H₀ : p = 1/6    H₁ : p ≠ 1/6');
		expect(text).toContain('f = 0,2');
	});
});

describe('une proportion, conditions non remplies (Q-L2-3 (a))', () => {
	it('le test se fait, la condition manquante dite en tête, la p-valeur exacte donnée', () => {
		const lines = answer('.test p > 0,1 ; 3 sur 20').split('\n');
		expect(lines[0]).toBe(
			'Attention : n = 20 < 30 ; n × p₀ = 2 < 5 : la loi normale approche mal z, la décision se prend avec la p-valeur exacte, donnée plus bas.'
		);
		expect(lines).toContain(
			'Conditions : n = 20 < 30 ; n × p₀ = 2 < 5 ; n × (1 − p₀) = 18 ⩾ 5 : non remplies.'
		);
		// SciPy : binom.sf(2, 20, 0.1) = 0,3231 ; norm.sf(0,745) = 0,228
		expect(lines).toContain('p-valeur : P(Z ⩾ 0,75) ≈ 0,228 (approximation peu fiable ici)');
		expect(lines).toContain('p-valeur exacte (loi binomiale B(20 ; 0,1)) ≈ 0,323');
		// Sans seuil : la lecture de l'EXACTE (David, 2026-12-07, (b))
		expect(lines.at(-1)).toBe(
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 32 % des cas environ.'
		);
	});

	it('conditions remplies : pas de p-valeur exacte, pas d’avertissement', () => {
		const text = answer('.test p > 0,5 ; 58 sur 100');
		expect(text).not.toMatch(/Attention|exacte/);
	});
});

describe('deux proportions', () => {
	it('proportion commune, z et p-valeur (SciPy : p = 0,01335)', () => {
		const text = answer('.test p1 ≠ p2 ; 58 sur 100 ; 45 sur 110');
		expect(text.split('\n')).toEqual([
			'Test de comparaison de deux proportions, bilatéral',
			'H₀ : p₁ = p₂    H₁ : p₁ ≠ p₂',
			'Conditions : n₁ = 100 ⩾ 30 ; n₂ = 110 ⩾ 30 ; n₁ × f ≈ 49,05 ⩾ 5 ; n₁ × (1 − f) ≈ 50,95 ⩾ 5 ; n₂ × f ≈ 53,95 ⩾ 5 ; n₂ × (1 − f) ≈ 56,05 ⩾ 5 : remplies.',
			'f₁ = 0,58   f₂ ≈ 0,409   proportion commune f = (k₁ + k₂)/(n₁ + n₂) ≈ 0,49   erreur-type √(f(1 − f)(1/n₁ + 1/n₂)) ≈ 0,0691',
			'Statistique : z = (f₁ − f₂) / erreur-type ≈ 2,47 ; sous H₀, Z suit N(0 ; 1).',
			'p-valeur : P(|Z| ⩾ 2,47) ≈ 0,013',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 1,3 % des cas environ.'
		]);
	});

	it('p₁, p_1 et p1 > p2 se lisent', () => {
		expect(answer('.test p₁ > p₂ ; 58 sur 100 ; 45 sur 110')).toContain(
			'H₀ : p₁ = p₂    H₁ : p₁ > p₂'
		);
		expect(answer('.test p_1 < p_2 ; 58 sur 100 ; 45 sur 110')).toContain('unilatéral à gauche');
	});
});

describe('une moyenne, σ connu (test z)', () => {
	it('d’une liste (SciPy : z = 2,7406, p = 0,00613)', () => {
		const text = answer('.test μ ≠ 12 ; L ; σ = 0,3', session(MESURES));
		expect(text.split('\n')).toEqual([
			'Test d’une moyenne, σ connu (test z), bilatéral',
			'H₀ : μ = 12    H₁ : μ ≠ 12',
			'Conditions : 10 valeurs ; le test suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).',
			'x̄ = 12,26   σ = 0,3   erreur-type σ/√n ≈ 0,0949',
			'Statistique : z = (x̄ − μ₀) / erreur-type ≈ 2,74 ; sous H₀, Z suit N(0 ; 1).',
			'p-valeur : P(|Z| ⩾ 2,74) ≈ 0,0061',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 0,61 % des cas environ.'
		]);
	});

	it('de données résumées (SciPy : z = −1,8257, p = 0,03394)', () => {
		const text = answer('.test μ < 12 ; moyenne 11,6 ; n 30 ; σ = 1,2 au seuil 5 %');
		expect(text).toContain('Conditions : 30 valeurs.');
		expect(text).toContain('p-valeur : P(Z ⩽ −1,83) ≈ 0,034');
		expect(text).toContain('Région de rejet au seuil 5 % : z < −1,645.');
		expect(text).toContain('p ≈ 0,034 < 0,05 : au seuil de 5 %, on rejette H₀.');
	});

	it('sans symboles : mu', () => {
		expect(answer('.test mu != 12 ; L ; sigma = 0,3', session(MESURES))).toContain(
			'H₀ : μ = 12    H₁ : μ ≠ 12'
		);
	});
});

// =============================================================================
// Student (PR L2c) — valeurs de référence : `tests/fixtures/lois/tests-reference.json`
// (mpmath à 50 chiffres, SciPy en contre-vérification, PR L2a)
// =============================================================================

/** Huit mesures (x̄ = 5,4375, s ≈ 0,5069) et onze (x̄ ≈ 6,4455, s ≈ 0,4719) */
const DEUX_GROUPES = {
	A: '5,1 ; 4,8 ; 6,2 ; 5,5 ; 4,9 ; 5,7 ; 6 ; 5,3',
	B: '5,9 ; 6,4 ; 6,1 ; 7 ; 6,6 ; 5,8 ; 6,9 ; 6,3 ; 6,7 ; 7,2 ; 6'
};

/** Dix paires avant / après */
const AVANT_APRES = {
	L: '72 ; 80 ; 65 ; 91 ; 77 ; 84 ; 69 ; 75 ; 88 ; 70',
	M: '70 ; 76 ; 66 ; 85 ; 74 ; 79 ; 69 ; 71 ; 83 ; 68'
};

describe('Student à un échantillon', () => {
	it('d’une liste, sans σ (référence : t = 2,4411, ν = 7, p = 0,04469)', () => {
		expect(answer('.test μ ≠ 5 ; A', session(DEUX_GROUPES)).split('\n')).toEqual([
			'Test de Student à un échantillon, bilatéral',
			'H₀ : μ = 5    H₁ : μ ≠ 5',
			'Conditions : 8 valeurs ; le test suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).',
			'x̄ ≈ 5,44   s ≈ 0,507   erreur-type s/√n ≈ 0,179',
			'Statistique : t = (x̄ − μ₀) / erreur-type ≈ 2,44 ; sous H₀, T suit T(7).',
			'p-valeur : P(|T| ⩾ 2,44) ≈ 0,045',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 4,5 % des cas environ.'
		]);
	});

	it('au seuil 5 % : région de rejet de T(7) (t₀,₉₇₅ = 2,365), décision', () => {
		const lines = answer('.test μ ≠ 5 ; A au seuil 5 %', session(DEUX_GROUPES)).split('\n');
		expect(lines.at(-2)).toBe('Région de rejet au seuil 5 % : |t| > 2,365.');
		expect(lines.at(-1)).toBe('p ≈ 0,045 < 0,05 : au seuil de 5 %, on rejette H₀.');
	});

	it('unilatéral à gauche (référence : t = −3,8971, ν = 10, p = 0,001487)', () => {
		const text = answer('.test μ < 7 ; B au seuil 1 %', session(DEUX_GROUPES));
		expect(text).toContain('Test de Student à un échantillon, unilatéral à gauche');
		expect(text).toContain('p-valeur : P(T ⩽ −3,9) ≈ 0,0015');
		expect(text).toContain('Région de rejet au seuil 1 % : t < −2,764.');
	});

	it('30 valeurs et plus : pas de condition de normalité', () => {
		const L = Array.from({ length: 30 }, (_, i) => String(10 + (i % 7))).join(' ; ');
		expect(answer('.test μ > 12 ; L', session({ L }))).toContain('Conditions : 30 valeurs.');
	});

	it('de données résumées : moyenne ; s ; n, dans n’importe quel ordre', () => {
		const text = answer('.test μ ≠ 5 ; moyenne 5,4375 ; s 0,5069164484550543 ; n 8');
		expect(text).toContain('Test de Student à un échantillon, bilatéral');
		expect(text).toContain(
			'Statistique : t = (x̄ − μ₀) / erreur-type ≈ 2,44 ; sous H₀, T suit T(7).'
		);
		expect(text).toContain('p-valeur : P(|T| ⩾ 2,44) ≈ 0,045');
		expect(answer('.test μ ≠ 5 ; n 8 ; s = 0,5069164484550543 ; moyenne 5,4375')).toBe(text);
	});

	it('s minuscule : écrit en écriture scientifique, jamais « s = 0 » (revue)', () => {
		const text = answer('.test μ ≠ 3 ; moyenne 3,5 ; s 0,0000000000000000000001 ; n 30');
		expect(text).toContain('s ≈ 1,0 × 10⁻²²   erreur-type s/√n ≈ 1,8 × 10⁻²³');
		expect(text).toContain('t = (x̄ − μ₀) / erreur-type ≈ 2,7 × 10²² ;');
		expect(text).toContain('P(|T| ⩾ 2,7 × 10²²) < 10⁻³⁰⁰');
		expect(text).not.toMatch(/s = 0/);
	});

	it('σ écrit : c’est toujours le test z', () => {
		expect(answer('.test μ ≠ 5 ; A ; σ = 0,5', session(DEUX_GROUPES))).toContain(
			'Test d’une moyenne, σ connu (test z)'
		);
	});
});

describe('Student à deux échantillons', () => {
	it('Welch par défaut, ν non entier (référence : t = −4,4046, ν = 14,5575, p = 0,000548)', () => {
		expect(answer('.test μ1 ≠ μ2 ; A ; B', session(DEUX_GROUPES)).split('\n')).toEqual([
			'Test de Welch (comparaison de deux moyennes), bilatéral',
			'H₀ : μ₁ = μ₂    H₁ : μ₁ ≠ μ₂',
			'Conditions : 8 et 11 valeurs ; le test suppose deux populations de loi normale, ou des échantillons assez grands (n ⩾ 30 chacun).',
			'x̄₁ ≈ 5,44   s₁ ≈ 0,507   x̄₂ ≈ 6,45   s₂ ≈ 0,472   erreur-type √(s₁²/n₁ + s₂²/n₂) ≈ 0,229',
			'Statistique : t = (x̄₁ − x̄₂) / erreur-type ≈ −4,4 ; sous H₀, T suit à peu près T(ν), ν ≈ 14,6 (Welch).',
			'p-valeur : P(|T| ⩾ 4,4) ≈ 0,00055',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans moins de 0,1 % des cas.'
		]);
	});

	it('Welch au seuil 5 % : la valeur critique de T(14,56)', () => {
		const lines = answer('.test μ1 ≠ μ2 ; A ; B au seuil 5 %', session(DEUX_GROUPES)).split('\n');
		expect(lines.at(-2)).toMatch(/^Région de rejet au seuil 5 % : \|t\| > 2,1\d\d\.$/);
		expect(lines.at(-1)).toBe('p ≈ 0,00055 < 0,05 : au seuil de 5 %, on rejette H₀.');
	});

	it('variances égales : variance commune, T(n₁ + n₂ − 2) (référence : t = −4,4575, p = 0,000346)', () => {
		const text = answer('.test μ1 ≠ μ2 ; A ; B ; variances égales', session(DEUX_GROUPES));
		expect(text).toContain(
			'Test de Student de comparaison de deux moyennes (variances égales), bilatéral'
		);
		expect(text).toContain('il suppose aussi les deux variances égales.');
		expect(text).toContain('erreur-type s√(1/n₁ + 1/n₂) ≈ 0,226');
		expect(text).toContain(
			'Statistique : t = (x̄₁ − x̄₂) / erreur-type ≈ −4,46 ; sous H₀, T suit T(17).'
		);
		expect(text).toContain('p-valeur : P(|T| ⩾ 4,46) ≈ 0,00035');
		// Sans accents
		expect(answer('.test mu1 != mu2 ; A ; B ; variances egales', session(DEUX_GROUPES))).toBe(text);
		expect(answer('.test μ1 ≠ μ2 ; A ; B ; variance égale', session(DEUX_GROUPES))).toBe(text);
	});

	it('unilatéral : μ1 < μ2 (référence Welch : p = 0,000274)', () => {
		expect(answer('.test μ1 < μ2 ; A ; B', session(DEUX_GROUPES))).toContain(
			'p-valeur : P(T ⩽ −4,4) ≈ 0,00027'
		);
	});
});

describe('Student apparié', () => {
	it('sur les différences, écrites (référence : t = 4,1963, ν = 9, p = 0,002319)', () => {
		expect(answer('.test μ1 ≠ μ2 ; L ; M ; apparié', session(AVANT_APRES)).split('\n')).toEqual([
			'Test de Student apparié (sur les différences d = L − M), bilatéral',
			'H₀ : μ₁ = μ₂    H₁ : μ₁ ≠ μ₂',
			'Conditions : 10 paires ; le test suppose des différences de loi normale, ou assez de paires (n ⩾ 30).',
			'd = L − M : 2 ; 4 ; −1 ; 6 ; 3 ; 5 ; 0 ; 4 ; 5 ; 2',
			'd̄ = 3   s ≈ 2,26   erreur-type s/√n ≈ 0,715',
			'Statistique : t = d̄ / erreur-type ≈ 4,2 ; sous H₀, T suit T(9).',
			'p-valeur : P(|T| ⩾ 4,2) ≈ 0,0023',
			'Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans 0,23 % des cas environ.'
		]);
	});

	it('différences sans erreur d’arrondi : 12,1 − 11,8 s’écrit 0,3', () => {
		const text = answer(
			'.test μ1 > μ2 ; L ; M ; apparie',
			session({ L: '12,1 ; 5,2 ; 3', M: '11,8 ; 5 ; 2,9' })
		);
		expect(text).toContain('d = L − M : 0,3 ; 0,2 ; 0,1');
		const big = session({ L: '1000000000,1 ; 1000000000,7', M: '1000000000 ; 1000000000,2' });
		expect(answer('.test μ1 ≠ μ2 ; L ; M ; apparié', big)).toContain('d = L − M : 0,1 ; 0,5');
	});

	it('« appariées » se lit aussi', () => {
		const s = session(AVANT_APRES);
		expect(answer('.test μ1 ≠ μ2 ; L ; M ; appariées', s)).toBe(
			answer('.test μ1 ≠ μ2 ; L ; M ; apparié', s)
		);
	});

	it('lignes incomplètes écartées, et dites', () => {
		const s = session({ L: '72 ; 80 ; 65 ; 91', M: '70 ; 76 ; 66' });
		expect(answer('.test μ1 ≠ μ2 ; L ; M ; apparié', s)).toContain(
			'Conditions : 3 paires (1 ligne incomplète écartée) ;'
		);
	});

	it('plus de 20 différences : les 20 premières, puis leur nombre', () => {
		const L = Array.from({ length: 25 }, (_, i) => String(i + 3)).join(' ; ');
		const M = Array.from({ length: 25 }, (_, i) => String(i * 2)).join(' ; ');
		const line = answer('.test μ1 ≠ μ2 ; L ; M ; apparié', session({ L, M }))
			.split('\n')
			.find((l) => l.startsWith('d = '));
		expect(line).toMatch(/ ; … \(25 différences\)$/);
		expect(line?.split(' ; ').length).toBe(21);
	});
});

describe('Student : erreurs, le message dit quoi taper', () => {
	it('résumé sans écart type : s ou σ', () => {
		expect(refusal('.test μ ≠ 12 ; moyenne 11,6 ; n 30')).toContain('s 1,1');
	});

	it('s et σ ensemble : l’un ou l’autre', () => {
		expect(refusal('.test μ ≠ 12 ; moyenne 11,6 ; s 1,1 ; n 30 ; σ = 1')).toContain('pas les deux');
	});

	it('une liste et s : la liste donne déjà s', () => {
		expect(refusal('.test μ ≠ 5 ; A ; s 1', session(DEUX_GROUPES))).toContain('donne déjà s');
	});

	it('valeurs toutes égales, une seule valeur', () => {
		expect(refusal('.test μ ≠ 5 ; C', session({ C: '4 ; 4 ; 4' }))).toBe(
			'Les valeurs de C sont toutes égales (s = 0) : la statistique t n’existe pas.'
		);
		expect(refusal('.test μ ≠ 5 ; C', session({ C: '4' }))).toBe(
			'C n’a qu’une valeur : il en faut au moins deux pour calculer l’écart type s.'
		);
		expect(refusal('.test μ ≠ 5 ; moyenne 4 ; s 0 ; n 10')).toBe(
			's = 0 : la statistique t n’existe pas.'
		);
		expect(refusal('.test μ ≠ 5 ; moyenne 4 ; s 1 ; n 1')).toContain('au moins deux');
		expect(refusal('.test μ ≠ 5 ; moyenne 4 ; s −1 ; n 10')).toContain('positif');
	});

	it('deux moyennes : deux listes attendues', () => {
		const s = session(DEUX_GROUPES);
		expect(refusal('.test μ1 ≠ μ2 ; A', s)).toContain('.test μ1 ≠ μ2 ; L ; M');
		expect(refusal('.test μ1 ≠ μ2 ; A ; B ; C', s)).toContain('.test μ1 ≠ μ2 ; L ; M');
		expect(refusal('.test μ1 ≠ μ2 ; moyenne 4 ; B', s)).toContain('.test μ1 ≠ μ2 ; L ; M');
		expect(refusal('.test μ1 ≠ μ2 ; A ; K', s)).toBe('« K » n’est pas une liste de l’atelier.');
	});

	it('deux moyennes : une liste qualitative, une liste d’une valeur, des valeurs toutes égales', () => {
		const s = session({ ...DEUX_GROUPES, Q: 'oui ; non', C: '4', E: '3 ; 3', F: '2 ; 2' });
		expect(refusal('.test μ1 ≠ μ2 ; A ; Q', s)).toContain('qualitative');
		expect(refusal('.test μ1 ≠ μ2 ; A ; C', s)).toBe(
			'C n’a qu’une valeur : il en faut au moins deux pour calculer l’écart type s.'
		);
		expect(refusal('.test μ1 ≠ μ2 ; E ; F', s)).toContain('toutes égales');
	});

	it('apparié : aucune ligne commune, différences toutes égales, avec « variances égales »', () => {
		const s = session({ L: '1 ; 2', M: ' ; ; 3 ; 4', P: '2 ; 3' });
		expect(refusal('.test μ1 ≠ μ2 ; L ; M ; apparié', s)).toBe(
			'L et M n’ont aucune ligne remplie en commun.'
		);
		expect(refusal('.test μ1 ≠ μ2 ; L ; P ; apparié', s)).toBe(
			'Les différences L − P sont toutes égales (s = 0) : la statistique t n’existe pas.'
		);
		expect(refusal('.test μ1 ≠ μ2 ; L ; P ; apparié ; variances égales', s)).toContain('apparié');
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('cas limites', () => {
	it('p-valeur minuscule : jamais « = 0 »', () => {
		const text = answer('.test p > 0,5 ; 9 000 sur 10 000');
		expect(text).toContain('p-valeur : P(Z ⩾ 80) < 10⁻³⁰⁰');
		expect(text).toContain('dans moins de 0,1 % des cas');
		expect(text).not.toMatch(/= 0(?![,\d])/);
	});

	it('p-valeur proche de 1', () => {
		expect(answer('.test p > 0,5 ; 20 sur 100')).toContain('p-valeur : P(Z ⩾ −6) ≈ 1');
	});
});

describe('cas limites relevés par la revue', () => {
	it('σ minuscule : un refus, jamais une exception (statistique infinie)', () => {
		const tiny = `0,${'0'.repeat(320)}1`;
		expect(refusal(`.test μ ≠ 5 ; moyenne 4 ; n 30 ; σ = ${tiny}`)).toContain('hors de portée');
	});

	it('nombres hors de portée : refusés avant le calcul', () => {
		expect(refusal('.test μ ≠ 1e300 ; moyenne 4 ; n 30 ; σ = 1')).toBeTruthy();
		expect(refusal('.test μ ≠ 10000000000000 ; moyenne 4 ; n 30 ; σ = 1')).toContain(
			'hors de portée'
		);
		expect(refusal('.test p > 0,5 ; 1 sur 9007199254740991')).toContain('hors de portée');
	});

	it('conditions non remplies et seuil : l’exacte décide seule (David, 2026-12-07, (b))', () => {
		// z : p ≈ 0,029 (rejet) ; exacte : P(X ⩽ 2) = 0,0547 (pas de rejet)
		const text = answer('.test p < 0,5 ; 2 sur 10 au seuil 5 %');
		expect(text.split('\n').at(-1)).toBe(
			'p exacte ≈ 0,055 ⩾ 0,05 : au seuil de 5 %, on ne rejette pas H₀.'
		);
		// Une seule décision ; pas de région de rejet en z, peu fiable ici
		expect(text).not.toMatch(/on rejette H₀|rejetterait|Région de rejet/);
	});

	it('p tout près de α : assez de chiffres pour que la comparaison soit vraie', () => {
		// SciPy : z = 1,6449 → p = 0,0499952 ; z = 1,645 → p = 0,0499849
		expect(answer('.test μ > 0 ; moyenne 1,6449 ; n 1 ; σ = 1 au seuil 5 %')).toContain(
			'p ≈ 0,049995 < 0,05 : au seuil de 5 %, on rejette H₀.'
		);
		expect(answer('.test μ > 0 ; moyenne 1,645 ; n 1 ; σ = 1 au seuil 5 %')).toContain(
			'p ≈ 0,04998 < 0,05 : au seuil de 5 %, on rejette H₀.'
		);
	});

	it('deux seuils, deux σ : refusés', () => {
		expect(refusal('.test p ≠ 0,5 ; 3 sur 10 au seuil 5 % au seuil 1 %')).toBe(
			'Écris un seul seuil, par exemple au seuil 5 %.'
		);
		expect(refusal('.test μ ≠ 12 ; moyenne 11 ; n 30 ; σ = 1 ; σ = 2')).toBe(
			'σ est écrit deux fois.'
		);
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('erreurs : le message dit quoi taper', () => {
	const HYPOTHESIS = 'Écris l’hypothèse H₁, par exemple p > 0,5, μ ≠ 12 ou p1 ≠ p2.';

	it('hypothèse sans signe, sans valeur, ou avec ⩾', () => {
		expect(refusal('.test p 0,5 ; 58 sur 100')).toBe(HYPOTHESIS);
		expect(refusal('.test p > ; 58 sur 100')).toBe(HYPOTHESIS);
		expect(refusal('.test 58 sur 100')).toBe(HYPOTHESIS);
		expect(refusal('.test p >= 0,5 ; 58 sur 100')).toContain('H₁ s’écrit avec >, < ou ≠');
		expect(refusal('.test')).toBe(HYPOTHESIS);
	});

	it('plus de réussites que de tirages', () => {
		expect(refusal('.test p > 0,5 ; 58 sur 40')).toBe(
			'58 réussites sur 40 : il ne peut pas y en avoir plus que de tirages.'
		);
	});

	it('données d’une proportion absentes ou mal écrites', () => {
		expect(refusal('.test p > 0,5')).toContain('58 sur 100');
		expect(refusal('.test p > 0,5 ; 58 / 100')).toContain('58 sur 100');
		expect(refusal('.test p > 0,5 ; 5,5 sur 100')).toContain('58 sur 100');
	});

	it('p₀ hors de ]0 ; 1[', () => {
		expect(refusal('.test p > 1,5 ; 58 sur 100')).toBe(
			'p₀ = 1,5 : une proportion se teste strictement entre 0 et 1.'
		);
		expect(refusal('.test p > 0 ; 58 sur 100')).toContain('strictement entre 0 et 1');
	});

	it('seuil hors de ]0 % ; 100 %[', () => {
		expect(refusal('.test p > 0,5 ; 58 sur 100 au seuil 150 %')).toBe(
			'Le seuil est strictement entre 0 % et 100 %, par exemple au seuil 5 %.'
		);
		expect(refusal('.test p > 0,5 ; 58 sur 100 au seuil 0 %')).toContain('strictement');
	});

	it('σ ⩽ 0', () => {
		expect(refusal('.test μ ≠ 12 ; L ; σ = 0', session(MESURES))).toBe(
			'σ = 0 : l’écart type σ doit être strictement positif.'
		);
	});

	it('liste inconnue, liste qualitative', () => {
		expect(refusal('.test μ ≠ 12 ; K ; σ = 1')).toBe('« K » n’est pas une liste de l’atelier.');
		const words = session({ Q: 'oui ; non ; oui' });
		expect(refusal('.test μ ≠ 12 ; Q ; σ = 1', words)).toContain('qualitative');
		expect(refusal('.test μ ≠ 12 ; Q ; σ = 1', words)).toContain('.croiser');
	});

	it('deux proportions : deux données attendues', () => {
		expect(refusal('.test p1 ≠ p2 ; 58 sur 100')).toContain('58 sur 100 ; 45 sur 110');
	});

	it('le khi-deux n’est pas encore là : le refus le dit', () => {
		expect(refusal('.test adéquation ; L', session(MESURES))).toContain('pas encore');
		expect(refusal('.test independance ; L ; M', session(MESURES))).toContain('pas encore');
	});
});

// =============================================================================
// s dans `.stats` (§ 7, Q-L2-8)
// =============================================================================

describe('.stats écrit σ puis s', () => {
	it('σ (division par n) puis s (division par n − 1)', () => {
		const lines = answer('.stats 1 ; 2 ; 3 ; 4 ; 5 ; 6').split('\n');
		expect(lines.at(-2)).toBe('Écart type σ ≈ 1,71 (division par n)');
		expect(lines.at(-1)).toBe('Écart type d’échantillon s ≈ 1,87 (division par n − 1)');
	});

	it('une seule valeur : pas de s', () => {
		const text = answer('.stats 4 : 1');
		expect(text).not.toContain('d’échantillon');
	});

	it('effectifs entiers : s sur l’effectif total', () => {
		// 1, 1, 3 : σ = √(8/9) ≈ 0,94, s = √(4/3) ≈ 1,15
		expect(answer('.stats 1 ; 3 : 2 ; 1')).toContain(
			'Écart type d’échantillon s ≈ 1,15 (division par n − 1)'
		);
	});
});

// =============================================================================
// Le dessin du test (L2d, phase 0 du lot 2 § 3)
// =============================================================================

/** Le dessin sous la réponse d'une ligne réussie ; null sans dessin */
function drawing(input: string, s: CalcSession = session()) {
	const result = runInput(s, input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	if (result.chart === undefined) return null;
	if (result.chart.kind !== 'densite' || result.chart.test === undefined) {
		throw new Error(`pas un dessin de test : ${result.chart.kind}`);
	}
	return result.chart;
}

describe('le dessin du test (L2d)', () => {
	it('Student, au seuil 5 % : t observée, p-valeur, bornes ±2,045, « Ouvrir la loi »', () => {
		const scene = drawing('.test μ ≠ 12 ; moyenne 12,43 ; s 1,07 ; n 30 au seuil 5 %')!;
		const test = scene.test!;
		expect(test.observed.text).toBe('t ≈ 2,2');
		expect(test.observed.x).toBeCloseTo(2.2011, 3);
		expect(test.pText).toBe('p-valeur ≈ 0,036');
		expect(test.rejection!.bounds.map((b) => b.text)).toEqual(['−2,045', '2,045']);
		expect(test.rejection!.text).toBe('Région de rejet au seuil 5 % : |t| > 2,045');
		expect(test.openLine).toBe('.student T 29 P(|T| ⩾ 2,2)');
		expect(scene.description).toContain('T(29)');
	});

	it('sans seuil : pas de région de rejet', () => {
		const scene = drawing('.test p > 0,5 ; 58 sur 100')!;
		expect(scene.test!.rejection).toBeNull();
		expect(scene.test!.observed.text).toBe('z = 1,6');
		expect(scene.test!.pText).toBe('p-valeur ≈ 0,055');
		expect(scene.test!.openLine).toBe('.normale Z 0 1 P(Z ⩾ 1,6)');
	});

	it('unilatéral à gauche : une borne, négative', () => {
		const scene = drawing('.test μ < 12 ; moyenne 11,6 ; s 1,1 ; n 30 au seuil 5 %')!;
		expect(scene.test!.rejection!.bounds).toHaveLength(1);
		expect(scene.test!.rejection!.bounds[0].x).toBeLessThan(0);
		expect(scene.test!.openLine).toMatch(/^\.student T 29 P\(T ⩽ −1,99\)$/);
	});

	it('Welch : la loi T(ν) à ν non entier, ν à deux décimales dans « Ouvrir la loi »', () => {
		const scene = drawing('.test μ1 ≠ μ2 ; A ; B', session(DEUX_GROUPES))!;
		expect(scene.test!.openLine).toBe('.student T 14,56 P(|T| ⩾ 4,4)');
		expect(scene.description).toContain('T(14,6)');
	});

	it('statistique en écriture scientifique : « Ouvrir la loi » sans probabilité', () => {
		const scene = drawing('.test μ > 0 ; moyenne 5 ; s 0,0000001 ; n 30')!;
		expect(scene.test!.observed.beyond).toBe('right');
		expect(scene.test!.openLine).toBe('.student T 29');
	});
});

/** Le dessin du test exact d'une proportion (L2d-bis) : les bâtons de B(n ; p₀) */
function binomialDrawing(input: string) {
	const result = runInput(session(), input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	const chart = result.chart;
	if (chart?.kind !== 'barres' || chart.test === undefined) {
		throw new Error(`pas les bâtons d'un test exact : ${chart?.kind}`);
	}
	return chart;
}

describe('le dessin du test exact d’une proportion (L2d-bis)', () => {
	it('bilatéral : les bâtons de X = 0 et X ⩾ 3 en couleur, deux morceaux non symétriques', () => {
		const scene = binomialDrawing('.test p ≠ 0,1 ; 3 sur 20');
		const colored = scene.bars.filter((bar) => bar.highlighted).map((bar) => bar.label);
		expect(colored[0]).toBe('0');
		expect(colored.slice(1)).toEqual(
			scene.bars.map((bar) => bar.label).filter((label) => Number(label) >= 3)
		);
		expect(scene.bars.find((bar) => bar.mark !== undefined)?.label).toBe('3');
		expect(scene.test!.pText).toBe('p-valeur exacte ≈ 0,445 : P(X ⩽ 0) + P(X ⩾ 3)');
		// Le morceau de la valeur observée d'abord : la loi ouverte le colorie, poignée sur k
		expect(scene.test!.openLine).toBe('.binomiale X 20 0,1 P(X ⩾ 3) ; P(X ⩽ 0)');
	});

	it('unilatéral à droite : P(X ⩾ 3), comme la ligne de la p-valeur exacte', () => {
		const scene = binomialDrawing('.test p > 0,1 ; 3 sur 20 au seuil 5 %');
		expect(scene.test!.pText).toBe('p-valeur exacte ≈ 0,323 : P(X ⩾ 3)');
		expect(scene.test!.openLine).toBe('.binomiale X 20 0,1 P(X ⩾ 3)');
		expect(scene.bars.filter((bar) => bar.highlighted === false).map((bar) => bar.label)).toEqual([
			'0',
			'1',
			'2'
		]);
	});

	it('la réponse écrite ne change pas', () => {
		const lines = answer('.test p > 0,1 ; 3 sur 20').split('\n');
		expect(lines).toContain('p-valeur exacte (loi binomiale B(20 ; 0,1)) ≈ 0,323');
	});

	it('conditions remplies : le dessin de z, pas de bâtons', () => {
		expect(drawing('.test p > 0,5 ; 58 sur 100')?.kind).toBe('densite');
	});
});
