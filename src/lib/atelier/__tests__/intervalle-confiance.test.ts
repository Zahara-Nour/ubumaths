/**
 * `.confiance` — intervalles de confiance d'une proportion et d'une moyenne
 * (chantier lois-post-bac, PR L2g ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 2, Q-L2-5).
 *
 * Le calcul est comparé à SciPy dans `statistics/__tests__/tests-reference.test.ts`
 * (L2a) ; ici, la lecture de la ligne et le texte de la réponse. Bornes vérifiées
 * à la main : 0,58 ± 1,95996 × 0,049356 = [0,48326 ; 0,67674] ;
 * 12,26 ± 2,26216 × 0,10132 = [12,0308 ; 12,4892] ; 12,26 ± 1,64485 × 0,094868 =
 * [12,1040 ; 12,4160] ; 11,6 ± 2,04523 × 0,20083 = [11,1893 ; 12,0107].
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

/** Dix mesures, de moyenne 12,26 et d'écart type s ≈ 0,320 */
const MESURES = '12,1 ; 11,8 ; 12,6 ; 12,4 ; 11,9 ; 12,2 ; 12,8 ; 12 ; 12,5 ; 12,3';

function session(): CalcSession {
	const atelier = new Atelier();
	atelier.create({ kind: 'list', name: 'L', definition: MESURES });
	atelier.create({ kind: 'list', name: 'C', definition: 'fille ; garçon ; fille' });
	atelier.create({ kind: 'list', name: 'U', definition: '3' });
	atelier.create({ kind: 'list', name: 'E', definition: '4 ; 4 ; 4' });
	return { atelier, engine: new WebReplEngine() };
}

/** La réponse d'une ligne réussie */
function answer(input: string): string {
	const result = runInput(session(), input);
	if (result.kind !== 'commande') throw new Error(`refus : ${JSON.stringify(result)}`);
	return result.output ?? '';
}

/** Le message d'une ligne refusée */
function refusal(input: string): string {
	const result = runInput(session(), input);
	expect(result.kind, JSON.stringify(result)).toBe('refus');
	return result.kind === 'refus' ? result.message : '';
}

// =============================================================================
// Cas nominal
// =============================================================================

describe('la commande se découvre', () => {
	it('« confiance » au catalogue, avec son exemple', () => {
		const entry = commandCatalog(new WebReplEngine()).find((c) => c.french === 'confiance');
		expect(entry?.example).toBe('.confiance p ; 58 sur 100');
		expect(entry?.section).toBe('statistiques');
	});
});

describe('une proportion (Q-L2-5 : f ± z √(f(1 − f)/n))', () => {
	it('la réponse de la phase 0, bornes arrondies vers l’extérieur', () => {
		expect(answer('.confiance p ; 58 sur 100 ; 95 %')).toBe(
			[
				'Intervalle de confiance de p au niveau 95 %',
				'f = 0,58   erreur-type √(f(1 − f)/n) ≈ 0,0494   marge d’erreur 1,96 × 0,0494 ≈ 0,0967',
				'[0,483 ; 0,677]',
				'Conditions : n = 100 ⩾ 30 ; n × f = 58 ⩾ 5 ; n × (1 − f) = 42 ⩾ 5 : remplies.',
				'Lecture : 95 % des intervalles construits ainsi contiennent p.'
			].join('\n')
		);
	});

	it('niveau 95 % sans niveau écrit', () => {
		expect(answer('.confiance p ; 58 sur 100')).toBe(answer('.confiance p ; 58 sur 100 ; 95 %'));
	});

	it('le niveau s’écrit aussi « niveau 90 % », « au niveau de 90 % », « 0,9 »', () => {
		const expected = answer('.confiance p ; 58 sur 100 ; 90 %');
		expect(expected).toContain('au niveau 90 %');
		expect(expected).toContain('1,645 × 0,0494');
		expect(expected).toContain('[0,498 ; 0,662]');
		for (const level of ['niveau 90 %', 'au niveau de 90 %', '0,9', 'niveau 90']) {
			expect(answer(`.confiance p ; 58 sur 100 ; ${level}`), level).toBe(expected);
		}
	});

	it('le niveau peut venir avant les données', () => {
		expect(answer('.confiance p ; 99 % ; 58 sur 100')).toBe(
			answer('.confiance p ; 58 sur 100 ; 99 %')
		);
	});
});

describe('une moyenne', () => {
	it('σ inconnu : Student, t quantile de T(n − 1) écrit', () => {
		expect(answer('.confiance μ ; L ; 95 %')).toBe(
			[
				'Intervalle de confiance de μ au niveau 95 % (Student, σ inconnu)',
				'x̄ = 12,26   s ≈ 0,32   erreur-type s/√n ≈ 0,101',
				't ≈ 2,262, quantile de T(9)   marge d’erreur 2,262 × 0,101 ≈ 0,229',
				'[12,03 ; 12,49]',
				'Conditions : 10 valeurs ; l’intervalle suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).',
				'Lecture : 95 % des intervalles construits ainsi contiennent μ.'
			].join('\n')
		);
	});

	it('σ connu : z, et les zéros des bornes gardés (12,10)', () => {
		expect(answer('.confiance mu ; L ; sigma = 0,3 ; niveau 90 %')).toBe(
			[
				'Intervalle de confiance de μ au niveau 90 % (σ connu)',
				'x̄ = 12,26   σ = 0,3   erreur-type σ/√n ≈ 0,0949',
				'z ≈ 1,645, quantile de N(0 ; 1)   marge d’erreur 1,645 × 0,0949 ≈ 0,156',
				'[12,10 ; 12,42]',
				'Conditions : 10 valeurs ; l’intervalle suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).',
				'Lecture : 90 % des intervalles construits ainsi contiennent μ.'
			].join('\n')
		);
	});

	it('données résumées : moyenne, s, n ; n ⩾ 30, pas de normalité rappelée', () => {
		expect(answer('.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30')).toBe(
			[
				'Intervalle de confiance de μ au niveau 95 % (Student, σ inconnu)',
				'x̄ = 11,6   s = 1,1   erreur-type s/√n ≈ 0,201',
				't ≈ 2,045, quantile de T(29)   marge d’erreur 2,045 × 0,201 ≈ 0,411',
				'[11,18 ; 12,02]',
				'Conditions : 30 valeurs.',
				'Lecture : 95 % des intervalles construits ainsi contiennent μ.'
			].join('\n')
		);
	});

	it('données résumées avec σ : l’intervalle z', () => {
		expect(answer('.confiance μ ; moyenne 11,6 ; n 30 ; σ = 1,1')).toContain(
			'(σ connu)\nx̄ = 11,6   σ = 1,1'
		);
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('cas limites', () => {
	it('borne ramenée dans [0 ; 1], dite ; conditions non remplies dites en tête', () => {
		const text = answer('.confiance p ; 3 sur 20 ; 99 %');
		expect(text.split('\n')[0]).toBe(
			'Attention : n = 20 < 30 ; n × f = 3 < 5 : la loi normale approche mal la fréquence, l’intervalle est peu fiable.'
		);
		// 0,15 ± 2,576 × 0,0798 = [−0,0557 ; 0,3557]
		expect(text).toContain('\n[0 ; 0,36] (borne ramenée dans [0 ; 1])\n');
		expect(text).toContain(': non remplies.');
	});

	it('la lecture ne dit jamais que p a 95 % de chances d’être dans l’intervalle', () => {
		for (const line of ['.confiance p ; 58 sur 100', '.confiance μ ; L']) {
			expect(answer(line)).not.toMatch(/chances?|probabilité/);
		}
	});

	it('la réponse est la même dans pnpm math (texte seul, sans dessin)', () => {
		const result = runInput(session(), '.confiance p ; 58 sur 100');
		expect(result.kind).toBe('commande');
		expect(result.kind === 'commande' && result.chart).toBeFalsy();
	});
});

// =============================================================================
// Erreurs : le message dit quoi taper
// =============================================================================

describe('refus', () => {
	it('paramètre absent ou inconnu', () => {
		expect(refusal('.confiance')).toContain('.confiance p ; 58 sur 100');
		expect(refusal('.confiance q ; 1 sur 2')).toContain('.confiance μ ; L');
	});

	it('une hypothèse écrite : le refus dit .test', () => {
		expect(refusal('.confiance p > 0,5 ; 58 sur 100')).toContain(
			'Pour tester une hypothèse : .test p > 0,5 ; 58 sur 100.'
		);
	});

	it('niveau hors de ]0 % ; 100 %[, ou écrit deux fois', () => {
		for (const level of ['100 %', '0 %', 'niveau 120 %']) {
			expect(refusal(`.confiance p ; 58 sur 100 ; ${level}`), level).toBe(
				'Le niveau est strictement entre 0 % et 100 %, par exemple 95 %.'
			);
		}
		expect(refusal('.confiance p ; 58 sur 100 ; 95 % ; 99 %')).toBe(
			'Écris un seul niveau, par exemple 95 %.'
		);
	});

	it('un niveau qui s’écrirait 0 % ou 100 % est refusé (revue)', () => {
		for (const level of ['0,000000001', '99,9999999999 %', '0,999999999']) {
			expect(refusal(`.confiance p ; 58 sur 100 ; ${level}`), level).toBe(
				'Le niveau est strictement entre 0 % et 100 %, par exemple 95 %.'
			);
		}
	});

	it('moyenne trop grande devant la marge : refus, jamais un intervalle réduit à un point (revue)', () => {
		expect(refusal('.confiance μ ; moyenne 1000000000000 ; s 1,1 ; n 30')).toContain(
			'hors de portée du calcul'
		);
	});

	it('un nombre seul n’est pas un niveau : « 12 » reste une donnée, refusée', () => {
		expect(refusal('.confiance μ ; L ; 12')).toContain('Écris les données ainsi');
		expect(refusal('.confiance μ ; L ; 95')).toContain('le niveau s’écrit 95 % ou 0,95');
	});

	it('mêmes refus que les tests pour les données d’une proportion', () => {
		expect(refusal('.confiance p ; 58 sur 40')).toBe(
			'58 réussites sur 40 : il ne peut pas y en avoir plus que de tirages.'
		);
		expect(refusal('.confiance p ; 58')).toContain('58 sur 100');
	});

	it('f = 0 ou f = 1 : l’intervalle réduit à un point est refusé, dit', () => {
		expect(refusal('.confiance p ; 0 sur 50')).toContain('f = 0 (aucune réussite)');
		expect(refusal('.confiance p ; 50 sur 50')).toContain('f = 1 (que des réussites)');
	});

	it('moyenne : liste qualitative, une seule valeur, valeurs égales, s et liste', () => {
		expect(refusal('.confiance μ ; C')).toContain(
			'un intervalle de confiance d’une moyenne demande des nombres'
		);
		expect(refusal('.confiance μ ; U')).toContain('U n’a qu’une valeur');
		expect(refusal('.confiance μ ; E')).toBe(
			'Les valeurs de E sont toutes égales (s = 0) : l’intervalle n’a pas de sens.'
		);
		expect(refusal('.confiance μ ; L ; s 1')).toContain('écris la liste seule (.confiance μ ; L)');
	});

	it('résumé sans écart type, ou σ ⩽ 0', () => {
		expect(refusal('.confiance μ ; moyenne 11,6 ; n 30')).toContain('Il manque l’écart type');
		expect(refusal('.confiance μ ; L ; σ = 0')).toContain('strictement positif');
	});
});
