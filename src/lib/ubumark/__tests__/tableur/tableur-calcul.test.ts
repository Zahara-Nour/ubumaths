/**
 * Bloc ```tableur : le calculateur propre au bloc (décision C, 2026-11-30)
 *
 * Priorités, puissance à droite, moins unaire moins fort que `^`, valeurs exactes, fonctions,
 * plages, textes, erreurs ; jamais d'exception.
 */

import { describe, it, expect } from 'vitest';
import { calculerCellules, type CellValue } from '#lib/ubumark/utils/tableur-calcul.ts';

/** La valeur de B1 quand la feuille a ces cellules (A1 = 7 par défaut) */
function valeur(formule: string, cellules: Record<string, string> = { A1: '7' }): CellValue {
	const textes = new Map(Object.entries({ ...cellules, B1: formule }));
	const v = calculerCellules(textes).get('B1');
	if (v === undefined) throw new Error('B1 non calculée');
	return v;
}

/** Ce que montre B1, ou sa phrase d'erreur */
function montre(formule: string, cellules?: Record<string, string>): string {
	const v = valeur(formule, cellules);
	if (v.kind === 'number') return v.shown;
	if (v.kind === 'word') return `mot ${v.text}`;
	if (v.kind === 'empty') return `vide ${v.message ?? ''}`;
	return `${v.label} ${v.message}`;
}

const NOTES = { A1: '12', A2: '9', A3: '15', A4: 'absent', A5: '' };

describe('opérations et priorités', () => {
	it.each([
		['=2+3*4', '14'],
		['=(2+3)*4', '20'],
		['=10-4-3', '3'],
		['=24/4/2', '3'],
		['=2*3^2', '18'],
		['=2^3^2', '512'],
		['=-A1^2', '-49'],
		['=(-A1)^2', '49'],
		['=-A1+10', '3'],
		['=--A1', '7'],
		['=2^-1', '0,5'],
		['=A1×2÷4', '3,5'],
		['=a1*0,5', '3,5'],
		['=A1*0.5', '3,5'],
		['=$A$1+A$1+$A1', '21'],
		['= A1 * 2 ', '14']
	])('%s → %s', (formule, attendu) => {
		expect(montre(formule)).toBe(attendu);
	});

	it('valeurs exactes : 7/3 n’est pas 7 × 0,33 ; (A1/3)*3 vaut 7', () => {
		expect(montre('=A1/3')).toBe('7/3');
		expect(montre('=A1*0,33')).toBe('2,31');
		expect(montre('=(A1/3)*3')).toBe('7');
		expect(montre('=1/3+1/6')).toBe('0,5');
	});

	it('puissance d’exposant non entier : approchée ; négatif → pas un réel', () => {
		expect(montre('=2^0,5')).toBe('≈ 1,4142');
		expect(montre('=(-8)^0,5')).toBe('erreur Le résultat n’est pas un nombre réel.');
	});

	it('division par zéro', () => {
		expect(montre('=A1/0')).toBe('erreur Division par zéro.');
		expect(montre('=A1/(A1-7)')).toBe('erreur Division par zéro.');
		expect(montre('=0^-1')).toBe('erreur Division par zéro.');
	});
});

describe('fonctions', () => {
	it('SOMME, MOYENNE, MEDIANE, MIN, MAX : mots et cellules vides des plages ignorés', () => {
		expect(montre('=SOMME(A1:A5)', NOTES)).toBe('36');
		expect(montre('=MOYENNE(A1:A5)', NOTES)).toBe('12');
		expect(montre('=MEDIANE(A1:A5)', NOTES)).toBe('12');
		expect(montre('=médiane(A1:A2)', NOTES)).toBe('10,5');
		expect(montre('=MIN(A1:A5)', NOTES)).toBe('9');
		expect(montre('=MAX(A1:A5;20)', NOTES)).toBe('20');
		expect(montre('=SOMME(A1;A2;1)', NOTES)).toBe('22');
		expect(montre('=SOMME(A:A)', NOTES)).toBe('36');
	});

	it('plage sans nombre : SOMME vaut 0, MOYENNE le dit', () => {
		expect(montre('=SOMME(A4:A5)', NOTES)).toBe('0');
		expect(montre('=MOYENNE(A4:A5)', NOTES)).toBe(
			'erreur MOYENNE ne trouve aucun nombre dans ses cellules.'
		);
	});

	it('texte dans une somme : écrit en argument, refusé ; cité seul dans un calcul, refusé', () => {
		expect(montre('=SOMME(A1;"douze")', NOTES)).toBe('erreur SOMME calcule avec des nombres.');
		expect(montre('=A4+1', NOTES)).toBe(
			'erreur A4 contient un mot (absent) : une formule calcule avec des nombres.'
		);
	});

	it('SI : nombres ou textes, comparaisons, SI imbriqué', () => {
		expect(montre('=SI(A1>=10;"admis";"refusé")')).toBe('mot refusé');
		expect(montre('=SI(A1<>7;1;2)')).toBe('2');
		expect(montre('=SI(A1="absent";0;A1)', { A1: 'absent' })).toBe('0');
		expect(montre('=SI(A1="ABSENT";0;1)', { A1: 'absent' })).toBe('0');
		expect(montre('=SI(A1>=10;"bien";SI(A1>=5;"moyen";"faible"))')).toBe('mot moyen');
		expect(montre('=SI(A1>=10;"a")')).toBe(
			'erreur SI attend trois parties : =SI(A2>=10;"admis";"refusé").'
		);
	});

	it('ARRONDI(x;n) : la moitié loin de zéro, exact', () => {
		expect(montre('=ARRONDI(A1/3;2)')).toBe('2,33');
		expect(montre('=ARRONDI(2,5;0)')).toBe('3');
		expect(montre('=ARRONDI(-2,5;0)')).toBe('-3');
		expect(montre('=ARRONDI(1234;-2)')).toBe('1200');
	});
});

describe('refus et erreurs', () => {
	it.each([
		['=A1**2', 'erreur Je n’ai pas su lire cette formule.'],
		['=(A1+2', 'erreur Je n’ai pas su lire cette formule.'],
		['=A1 2', 'erreur Je n’ai pas su lire cette formule.'],
		['=MOYEN(A1)', 'erreur Je ne connais pas la fonction MOYEN.'],
		['=RACINE(A1)', 'erreur Je ne connais pas la fonction RACINE.'],
		['=A1:A3', 'erreur Une plage s’utilise dans une fonction, par exemple =SOMME(A1:A3).'],
		['=A1>3', 'erreur Une comparaison s’utilise dans SI, par exemple =SI(A2>=10;"oui";"non").'],
		['=C9*2', 'vide C9 est vide.'],
		['=B1+1', 'cycle Cycle : B1 dépend d’elle-même.'],
		['=SOMME(A1:B1)', 'cycle Cycle : B1 dépend d’elle-même.']
	])('%s → %s', (formule, attendu) => {
		expect(montre(formule)).toBe(attendu);
	});

	it('cycle par une autre cellule : les deux le disent ; jamais d’exception', () => {
		const v = calculerCellules(
			new Map([
				['B1', '=C1+1'],
				['C1', '=B1*2']
			])
		);
		expect(v.get('B1')?.kind === 'error' && v.get('B1')).toMatchObject({ label: 'cycle' });
		expect(v.get('C1')).toMatchObject({ kind: 'error', label: 'cycle' });
	});

	it('cellule en erreur citée : l’erreur se dit', () => {
		const v = calculerCellules(
			new Map([
				['A1', '=1/0'],
				['B1', '=A1+1']
			])
		);
		expect(v.get('B1')).toEqual({
			kind: 'error',
			label: 'erreur',
			message: 'A1 est en erreur : Division par zéro.'
		});
	});
});

describe('relecture : nombres démesurés, %, mots alignés sur l’Atelier', () => {
	it.each(['=((0,5^64)^64)^64', '=(((2/3)^64)^64)^64', '=(((9^64)^64)^64)^64'])(
		'%s : « Le résultat est trop grand. » en moins de 200 ms',
		(formule) => {
			const debut = performance.now();
			expect(montre(formule)).toBe('erreur Le résultat est trop grand.');
			expect(performance.now() - debut).toBeLessThan(200);
		}
	);

	it('grand nombre exact : jamais NaN ni Infinity, écrit court en français', () => {
		// Au-delà de 1 000 bits : une erreur (avant : « ≈ NaN ») ; en deçà, un nombre fini
		expect(montre('=(123457/67891)^64')).toBe('erreur Le résultat est trop grand.');
		const v = valeur('=(123457/67891)^50');
		expect(v.kind).toBe('number');
		if (v.kind !== 'number') return;
		expect(Number.isFinite(v.value)).toBe(true);
		expect(v.shown).toMatch(/^≈ \d,\d+ × 10\^\d+$/);
		expect(v.shown.length).toBeLessThanOrEqual(20);
		expect(montre('=2^100')).toBe('≈ 1,27 × 10^30');
		expect(montre('=10^20')).toBe('≈ 1 × 10^20');
		expect(montre('=1/2^40')).toBe('≈ 9,09 × 10^-13');
	});

	it.each([
		['=C2%', '0,07'],
		['=B2*20%', '2,4'],
		['=20%^2', '0,04'],
		['=-C2%', '-0,07'],
		['=(C2)%', '0,07'],
		['=SOMME(B2;C2)%', '0,19'],
		['=C2%%', 'erreur Je n’ai pas su lire cette formule.']
	])('%s → %s', (formule, attendu) => {
		expect(montre(formule, { B2: '12', C2: '7' })).toBe(attendu);
	});

	it.each([
		['=SI(C2;1;0)', 'erreur La condition de SI compare deux choses : A1>=10, B2="fille"…'],
		['=SI(A2<"b";1;0)', 'erreur Un mot se compare avec = ou <> seulement.'],
		['=SI(A2>3;1;0)', 'erreur Un mot se compare avec = ou <> seulement.'],
		['=A2', 'erreur A2 contient un mot (Ana) : une formule calcule avec des nombres.'],
		['=A$2', 'erreur A2 contient un mot (Ana) : une formule calcule avec des nombres.'],
		['=SI(1>0;A2;0)', 'erreur A2 contient un mot (Ana) : une formule calcule avec des nombres.'],
		[
			'="a"',
			'erreur Un texte entre guillemets s’utilise dans SI, par exemple =SI(A2>=10;"admis";"refusé").'
		],
		['=SI(A2="ana";1;0)', '1'],
		['=SI(A2=1;1;0)', '0'],
		['=SI(C2>0;"oui";"non")', 'mot oui']
	])('%s → %s', (formule, attendu) => {
		expect(montre(formule, { A2: 'Ana', C2: '7' })).toBe(attendu);
	});
});
