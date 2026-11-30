/**
 * Bloc ```tableur : le juge d'une formule (chantier `outil-formule-tableur`, phase 0 validée
 * le 2026-11-30) — la formule de l'élève et celle de l'auteur calculées par le tableur de
 * l'Atelier sur la grille affichée puis sur 5 grilles d'essai.
 */

import { describe, it, expect } from 'vitest';
import { parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
import {
	expectedTableurAnswer,
	formuleAttendueTableur,
	readExpectedTableurAnswer,
	tableurAnswerVerdict,
	TABLEUR_AUCUNE_FORMULE,
	TABLEUR_PROPRE_CELLULE,
	TABLEUR_SANS_EGAL
} from '#lib/ubumark/utils/tableur-answer.ts';
import { grillesEssais } from '#lib/ubumark/utils/tableur-moteur.ts';

/** L'attendu de la case `cible` d'un bloc */
function attenduDe(source: string, cible: string): string {
	const node = parseTableurContent(source);
	if (node.spec === null) throw new Error(node.errors.map((e) => e.message).join(' ; '));
	return expectedTableurAnswer(node.spec, cible);
}

const DOUBLE = [
	'  | A      | B',
	'1 | Nombre | Double',
	'2 | 7      | ?',
	'attendu B2: =A2*2'
].join('\n');

const NOTES = [
	'  | A       | B',
	'1 | Élève   | Note',
	'2 | Ana     | 12',
	'3 | Bilal   | 9',
	'4 | Chloé   | 15',
	'5 | Dylan   | 8',
	'6 | Emma    | 14',
	'7 | Farid   | 11',
	'8 | Gaël    | 13',
	'9 | Moyenne | ?',
	'attendu B9: =MOYENNE(B2:B8)'
].join('\n');

const TIERS = ['  | A | B', '1 | 7 | ?', 'attendu B1: =A1/3'].join('\n');

/** Chaîne d'opérations (6I1B-4) : B1 depuis A1, C1 depuis B1 */
const CHAINE = ['  | A | B | C', '1 | 5 | ? | ?', 'attendu B1: =A1+4', 'attendu C1: =B1*3'].join(
	'\n'
);

const juge = (reponse: string, source = DOUBLE, cible = 'B2') =>
	tableurAnswerVerdict(reponse, attenduDe(source, cible));

describe('formules justes', () => {
	it.each(['=A2*2', '=2*A2', '=A2+A2', '=$A$2*2', '=(A2)*2'])('%s → juste', (formule) => {
		expect(juge(formule).juste).toBe(true);
	});

	it('minuscules, espaces, ×, ÷, virgule décimale', () => {
		expect(juge('=a2*2').juste).toBe(true);
		expect(juge('= A2 * 2').juste).toBe(true);
		expect(juge('=A2×2').juste).toBe(true);
		expect(juge('=A2÷0,5').juste).toBe(true);
		expect(juge('  =A2*2  ').juste).toBe(true);
	});

	it('moyenne : MOYENNE, SOMME/7 et la somme écrite sont justes', () => {
		expect(juge('=MOYENNE(B2:B8)', NOTES, 'B9').juste).toBe(true);
		expect(juge('=moyenne(b2:b8)', NOTES, 'B9').juste).toBe(true);
		expect(juge('=SOMME(B2:B8)/7', NOTES, 'B9').juste).toBe(true);
		expect(juge('=(B2+B3+B4+B5+B6+B7+B8)/7', NOTES, 'B9').juste).toBe(true);
	});

	it('division : =A1/3 juste, valeur exacte (7/3)', () => {
		expect(juge('=A1/3', TIERS, 'B1').juste).toBe(true);
		expect(juge('=A1*(1/3)', TIERS, 'B1').juste).toBe(true);
	});
});

describe('formules fausses', () => {
	it('=14 : juste ici, constante ailleurs → le message nomme A2 et deux valeurs', () => {
		const v = juge('=14');
		expect(v.juste).toBe(false);
		expect(v.message).toMatch(
			/^Ta formule donne 14 ici, mais si A2 vaut (\d+), elle donne encore 14 au lieu de (\d+)\. Une formule doit utiliser les cellules\.$/
		);
		const [, a2, attendu] =
			/si A2 vaut (\d+), elle donne encore 14 au lieu de (\d+)/.exec(v.message ?? '') ?? [];
		expect(Number(attendu)).toBe(Number(a2) * 2);
	});

	it('=A2+7 : juste ici, faux ailleurs → « Si A2 vaut …, ta formule donne … au lieu de … »', () => {
		const v = juge('=A2+7');
		expect(v.juste).toBe(false);
		expect(v.message).toMatch(/^Si A2 vaut \d+, ta formule donne \d+ au lieu de \d+\.$/);
	});

	it('=A2*3 : faux dès la grille affichée', () => {
		expect(juge('=A2*3').message).toBe('Ta formule donne 21 au lieu de 14.');
	});

	it('=MOYENNE(B2;B8) : deux notes seulement → faux, « si les nombres changent »', () => {
		const v = juge('=MOYENNE(B2;B8)', NOTES, 'B9');
		expect(v.juste).toBe(false);
		// Ici : (12 + 13) / 2 = 12,5 au lieu de 82/7
		expect(v.message).toBe('Ta formule donne 12,5 au lieu de 82/7.');
	});

	it('=A1*0,33 au lieu de =A1/3 : faux (valeurs exactes)', () => {
		const v = juge('=A1*0,33', TIERS, 'B1');
		expect(v.juste).toBe(false);
		expect(v.message).toBe('Ta formule donne 2,31 au lieu de 7/3.');
	});
});

describe('messages', () => {
	it('case vide', () => {
		expect(juge('').message).toBe(TABLEUR_AUCUNE_FORMULE);
		expect(juge('   ').juste).toBe(false);
	});

	it('sans = : « Une formule commence par =. »', () => {
		expect(juge('14').message).toBe(TABLEUR_SANS_EGAL);
		expect(juge('A2*2').message).toBe(TABLEUR_SANS_EGAL);
	});

	it('illisible ou fonction inconnue : le message du tableur de l’Atelier', () => {
		expect(juge('=A2**2').message).toBe('Je n’ai pas su lire cette formule.');
		expect(juge('=MOYEN(B2:B8)', NOTES, 'B9').message).toMatch(
			/^MOYEN n’est pas une fonction de la grille/
		);
	});

	it('sa propre cellule', () => {
		expect(juge('=B2+1').message).toBe(TABLEUR_PROPRE_CELLULE);
		expect(juge('=SOMME(B2:B9)', NOTES, 'B9').message).toBe(TABLEUR_PROPRE_CELLULE);
	});

	it('cellule vide citée', () => {
		expect(juge('=C2*2').message).toBe('La cellule C2 est vide.');
	});

	it('cellule qui contient un mot : le message du tableur', () => {
		expect(juge('=A1*2').message).toBe(
			'A1 contient un mot (Nombre) : une formule calcule avec des nombres.'
		);
	});
});

describe('plusieurs cellules ?', () => {
	it('chacune jugée seule ; les cellules ? citées prennent les valeurs justes', () => {
		expect(juge('=A1+4', CHAINE, 'B1').juste).toBe(true);
		expect(juge('=B1*3', CHAINE, 'C1').juste).toBe(true);
		expect(juge('=(A1+4)*3', CHAINE, 'C1').juste).toBe(true);
		// C1 juste même si l'élève s'est trompé en B1 : la case B1 seule est fausse
		expect(juge('=A1+5', CHAINE, 'B1').juste).toBe(false);
	});

	it('C1 : le message nomme A1, dont dépend la formule de l’auteur', () => {
		expect(juge('=B1*2', CHAINE, 'C1').message).toBe('Ta formule donne 18 au lieu de 27.');
		expect(juge('=27', CHAINE, 'C1').message).toMatch(/si A1 vaut \d+, elle donne encore 27/);
	});
});

describe('réponse attendue', () => {
	it('JSON relu ; formule de l’auteur de la case', () => {
		const attendu = attenduDe(CHAINE, 'C1');
		expect(readExpectedTableurAnswer(attendu)).toEqual({
			cible: 'C1',
			cellules: { A1: '5' },
			attendus: { B1: '=A1+4', C1: '=B1*3' }
		});
		expect(formuleAttendueTableur(attendu)).toBe('=B1*3');
	});

	it('attendu illisible : jamais juste', () => {
		expect(tableurAnswerVerdict('=A2*2', 'n’importe quoi').juste).toBe(false);
		expect(readExpectedTableurAnswer('{"cible":"B2"}')).toBeNull();
	});

	it('essais : 5 grilles, même grille → mêmes nombres, même genre, même signe', () => {
		const grille = { A1: 'Prix', A2: '7', A3: '2,5', A4: '-3' };
		const essais = grillesEssais(grille);
		expect(essais).toHaveLength(5);
		expect(grillesEssais(grille)).toEqual(essais);
		for (const essai of essais) {
			expect(essai.A1).toBe('Prix');
			expect(essai.A2).toMatch(/^\d+$/);
			expect(essai.A2).not.toBe('7');
			expect(essai.A3).toMatch(/^\d+,\d$/);
			expect(essai.A4).toMatch(/^-\d+$/);
		}
	});

	it('le corrigé : la grille affichée puis les essais, cellules utiles nommées', () => {
		const v = juge('=A2+7');
		expect(v.essais[0]).toEqual({
			rang: 0,
			cellules: [{ adresse: 'A2', texte: '7' }],
			eleve: '14',
			attendu: '14',
			juste: true
		});
		expect(v.essais.length).toBe(6);
	});
});
