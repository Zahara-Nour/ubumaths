/**
 * Synchronisation des deux calculateurs de formules de tableur
 * =============================================================
 *
 * Le bloc ```tableur a son propre calculateur (`ubumark/utils/tableur-calcul.ts`, décision C de
 * David, 2026-11-30 : le tableur de l'Atelier pesait 120 Ko dans le code de correction). Ce test
 * passe chaque cas (une feuille, une formule) dans les DEUX — le bloc et le tableur de l'Atelier
 * (`computeGrid` de `atelier/formula.ts`) — et échoue dès qu'ils ne donnent plus la même valeur
 * exacte, le même mot, ou le même genre d'erreur. Si l'un des deux change, la CI le signale.
 *
 * Le test importe l'Atelier : il n'entre pas dans le paquet. La garde du poids
 * (`tableur-sans-atelier.test.ts`) ne lit que le graphe de `answer-validator.ts`.
 *
 * Cas exclus (`it.todo`), écarts connus : voir la liste `ECARTS` en bas.
 */
import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { computeGrid, type CellValue as ValeurAtelier } from '#lib/atelier/formula.ts';
import {
	calculerCellules,
	type CellValue as ValeurBloc
} from '#lib/ubumark/utils/tableur-calcul.ts';

/** Ce qu'on compare : la valeur (nombre exact ou approché, mot) ou le genre d'erreur */
type Comparable =
	| { genre: 'nombre'; valeur: number; exact: boolean }
	| { genre: 'mot'; texte: string }
	| { genre: 'vide' }
	| { genre: 'division par zéro' }
	| { genre: 'cycle' }
	| { genre: 'erreur' };

const NOTES: Record<string, string> = {
	A1: 'Élève',
	B1: 'Note',
	A2: 'Ana',
	B2: '12',
	A3: 'Bilal',
	B3: '9',
	A4: 'Chloé',
	B4: '15',
	A5: 'Dylan',
	B5: '8',
	A6: 'Emma',
	B6: '14',
	A7: 'Farid',
	B7: 'absent',
	A8: 'Gaël',
	B8: '13',
	C2: '7',
	C3: '2,5',
	C4: '-3',
	C5: '1/4',
	C6: '0'
};

/** Les cas : formule écrite en D1, sur la feuille NOTES (ou une autre) */
const CAS: { formule: string; feuille?: Record<string, string> }[] = [
	// Exemples de la spec
	{ formule: '=C2*2' },
	{ formule: '=MOYENNE(B2:B8)' },
	{ formule: '=SI(B2>=10;"admis";"refusé")' },
	{ formule: '=SI(B3>=10;"admis";"refusé")' },
	{ formule: '=C2/3' },
	{ formule: '=C2*0,33' },
	// Priorités, puissances, moins unaire
	{ formule: '=2+3*4' },
	{ formule: '=(2+3)*4' },
	{ formule: '=10-4-3' },
	{ formule: '=24/4/2' },
	{ formule: '=2*3^2' },
	{ formule: '=C2^2' },
	{ formule: '=(-C2)^2' },
	{ formule: '=-C2+10' },
	{ formule: '=2^-1' },
	{ formule: '=C4^3' },
	// Moins unaire moins fort que `^` : −49 dans les deux (sens des maths ; Excel donnerait 49)
	{ formule: '=-C2^2' },
	{ formule: '=-2^2' },
	// Références, décimaux, fractions
	{ formule: '=$C$2+C$2+$C2' },
	{ formule: '=c2*0,5' },
	{ formule: '=C3*4' },
	{ formule: '=C5*8' },
	{ formule: '=C2/3+1/6' },
	{ formule: '=(C2/3)*3' },
	{ formule: '=C3+C4' },
	// Fonctions, plages avec mots et vides
	{ formule: '=SOMME(B2:B8)' },
	{ formule: '=SOMME(B2:B8;10)' },
	{ formule: '=SOMME(B2;B3;1)' },
	{ formule: '=SOMME(B2:B8)/6' },
	{ formule: '=MEDIANE(B2:B8)' },
	{ formule: '=MEDIANE(B2:B4)' },
	{ formule: '=MIN(B2:B8)' },
	{ formule: '=MAX(B2:B8;20)' },
	{ formule: '=MOYENNE(C2:C6)' },
	{ formule: '=SOMME(E1:E5)' },
	// SI : nombres, mots, imbriqué
	{ formule: '=SI(C2<>7;1;2)' },
	{ formule: '=SI(C2>=10;"bien";SI(C2>=5;"moyen";"faible"))' },
	{ formule: '=SI(C4<0;-C4;C4)' },
	{ formule: '=SI(A2="Ana";1;0)' },
	// ARRONDI : moitiés, négatifs
	{ formule: '=ARRONDI(C2/3;2)' },
	{ formule: '=ARRONDI(2,5;0)' },
	{ formule: '=ARRONDI(-2,5;0)' },
	{ formule: '=ARRONDI(0,125;2)' },
	{ formule: '=ARRONDI(-0,125;2)' },
	{ formule: '=ARRONDI(1234;-2)' },
	// Erreurs du même genre
	{ formule: '=C2/0' },
	{ formule: '=C2/C6' },
	{ formule: '=E9*2' },
	{ formule: '=D1+1' },
	// Pourcentages (suffixe sur le terme qui précède, comme l'Atelier)
	{ formule: '=C2%' },
	{ formule: '=B2*20%' },
	{ formule: '=20%^2' },
	{ formule: '=-C2%' },
	{ formule: '=(C2)%' },
	{ formule: '=C2%%' },
	// Mots : seulement d'un texte écrit dans SI, comparés avec = ou <> (comme l'Atelier)
	{ formule: '=SI(C2;1;0)' },
	{ formule: '=SI(A2<"b";1;0)' },
	{ formule: '=SI(A2>3;1;0)' },
	{ formule: '=A2' },
	{ formule: '=A$2' },
	{ formule: '=$A$2*2' },
	{ formule: '="a"' },
	{ formule: '=SI(C2>0;A2;0)' },
	{ formule: '=SI(A2="ana";1;0)' },
	{ formule: '=SI(A2=1;1;0)' },
	{ formule: '=SI(C2="7";1;0)' },
	{ formule: '=SI(E1="";1;0)' },
	// Autres feuilles : décimaux et négatifs, une colonne de notes avec trous et mots
	{ formule: '=MOYENNE(A1:A4)', feuille: { A1: '2,5', A2: '-1,25', A3: '0,75', A4: '4' } },
	{ formule: '=A1*A2-A3/A4', feuille: { A1: '2,5', A2: '-1,25', A3: '0,75', A4: '4' } },
	{ formule: '=ARRONDI(A1*A2;1)', feuille: { A1: '2,5', A2: '-1,25' } },
	{
		formule: '=SI(MOYENNE(A1:A6)>=10;"reçu";"recalé")',
		feuille: { A1: '9', A2: '', A3: 'abs', A4: '11,5', A5: '10', A6: '8' }
	},
	{ formule: '=SOMME(A1:A6)/3', feuille: { A1: '9', A2: '', A3: 'abs', A4: '11,5', A5: '10' } },
	{ formule: '=MEDIANE(A1:A5)', feuille: { A1: '9', A2: '', A3: 'abs', A4: '11,5', A5: '10' } },
	{ formule: '=MIN(A1:A3)', feuille: { A1: 'abs', A2: '', A3: 'abs' } },
	{ formule: '=SOMME(A1:A3)', feuille: { A1: 'abs', A2: '', A3: 'abs' } },
	{ formule: '=A1/A2', feuille: { A1: '1/4', A2: '3/8' } }
];

/**
 * Écarts connus entre le bloc et l'Atelier : exclus de la comparaison, décrits ici.
 * - `=2^3^2` : décidé le 2026-11-30 : sens des maths (2^(3^2) = 512 dans le bloc) ;
 *   l'Atelier ne lit pas deux `^` de suite (« Je n'ai pas su lire cette formule. ») ;
 *   Excel/LibreOffice donnent (2^3)^2 = 64.
 * - `=2^50%` : le `%` du bloc porte sur le terme qui précède (l'exposant, 2^0,5) ; l'Atelier
 *   l'applique à la puissance entière. Cas rare, laissé tel quel.
 */
const ECARTS: { formule: string; raison: string }[] = [
	{
		formule: '=2^3^2',
		raison: 'décidé le 2026-11-30 : sens des maths ; l’Atelier ne lit pas deux ^'
	},
	{
		formule: '=2^50%',
		raison:
			'le bloc lit 2^(50 %) ≈ 1,41 (le % sur le terme qui précède) ; l’Atelier (2^50) % ≈ 1,13 × 10^13'
	}
];

function feuille(formule: string, cellules: Record<string, string>): Map<string, string> {
	return new Map(Object.entries({ ...cellules, D1: formule }));
}

function duBloc(v: ValeurBloc | undefined): Comparable {
	if (v === undefined || v.kind === 'empty') return { genre: 'vide' };
	if (v.kind === 'word') return { genre: 'mot', texte: v.text };
	if (v.kind === 'number') return { genre: 'nombre', valeur: v.value, exact: v.exact !== null };
	if (v.label === 'cycle') return { genre: 'cycle' };
	if (/zéro/.test(v.message)) return { genre: 'division par zéro' };
	return { genre: 'erreur' };
}

function deLAtelier(v: ValeurAtelier | undefined): Comparable {
	if (v === undefined || v.kind === 'empty') return { genre: 'vide' };
	if (v.kind === 'word') return { genre: 'mot', texte: v.text };
	if (v.kind === 'number') return { genre: 'nombre', valeur: v.value, exact: v.exact };
	if (v.label === 'cycle') return { genre: 'cycle' };
	if (/zéro/i.test(v.message)) return { genre: 'division par zéro' };
	return { genre: 'erreur' };
}

const atelier = new Atelier();

function lesDeux(formule: string, cellules: Record<string, string>) {
	const textes = feuille(formule, cellules);
	return {
		bloc: duBloc(calculerCellules(textes).get('D1')),
		atelier: deLAtelier(computeGrid(textes, atelier.memory).values.get('D1'))
	};
}

/** Même valeur (à l'écart du flottant près), même exactitude ; même mot ; même genre d'erreur */
function memes(a: Comparable, b: Comparable): boolean {
	if (a.genre === 'nombre' && b.genre === 'nombre') {
		const echelle = Math.max(1, Math.abs(a.valeur), Math.abs(b.valeur));
		return a.exact === b.exact && Math.abs(a.valeur - b.valeur) <= 1e-12 * echelle;
	}
	if (a.genre === 'mot' && b.genre === 'mot') return a.texte === b.texte;
	return a.genre === b.genre;
}

describe('le calculateur du bloc et le tableur de l’Atelier donnent la même chose', () => {
	for (const { formule, feuille: cellules } of CAS) {
		it(formule, () => {
			const { bloc, atelier: lAtelier } = lesDeux(formule, cellules ?? NOTES);
			expect(memes(bloc, lAtelier), JSON.stringify({ bloc, atelier: lAtelier })).toBe(true);
		});
	}
	for (const { formule, raison } of ECARTS) it.todo(`${formule} — ${raison}`);
});

describe('puissance et moins unaire : sens des maths (décidé le 2026-11-30)', () => {
	it.each([
		['=-C2^2', -49],
		['=2^3^2', 512]
	])('%s : le bloc donne %d', (formule, attendu) => {
		expect(lesDeux(formule, NOTES).bloc).toEqual({ genre: 'nombre', valeur: attendu, exact: true });
	});
});
