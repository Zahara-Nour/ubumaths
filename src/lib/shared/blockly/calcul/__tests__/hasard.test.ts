import { describe, expect, it } from 'vitest';

import {
	branchesNonParcourues,
	executerCalcul,
	messageErreurCalcul,
	niveauDuBloc,
	verifierNomDeVariable
} from '../interpreteur';
import {
	HASARD_EN_TROP,
	jugerProgrammeCalcul,
	MANQUE_LE_HASARD,
	PROGRAMME_CONSTANT,
	RIEN_AFFICHE,
	TOUJOURS_PAREIL,
	TROP_DE_CAS
} from '../jugement';
import { comparerBilans, bilanDuTexte, ecrireChances, type Bilan } from '../bilan';
import { etatVersTexteCalcul, messageNiveau, texteVersEtatCalcul } from '../notation';

// Outil 125 (phase 0 validée par David le 2026-12-24) : « nombre aléatoire entre a et b ». Pour
// juger, rien n'est tiré : tous les cas sont examinés, et les bilans (résultats, chances) comparés.

// =============================================================================
// Aides
// =============================================================================

const DE = 'nombre aléatoire entre 1 et 6';
const SOMME = `afficher ${DE} + ${DE}`;

function etat(texte: string) {
	const lu = texteVersEtatCalcul(texte);
	if (!lu.ok) throw new Error(lu.message);
	return lu.etat;
}

function allerRetour(texte: string): string {
	const ecrit = etatVersTexteCalcul(etat(texte));
	if (!ecrit.ok) throw new Error(ecrit.message);
	return ecrit.texte;
}

function message(texte: string): string {
	const lu = texteVersEtatCalcul(texte);
	if (lu.ok) throw new Error('lisible');
	return lu.message;
}

/** Un hasard décidé : les rangs tirés, dans l'ordre. */
const rangs = (...suite: number[]) => {
	let i = 0;
	return () => suite[i++];
};

const juger = (reponse: string, attendu: string, essais: number[] = [0]) =>
	jugerProgrammeCalcul(reponse, attendu, essais, '3e');

function bilan(texte: string, nombre = 0): Bilan {
	const b = bilanDuTexte(texte, nombre, '3e');
	if (!b.ok) throw new Error(b.message);
	return b.bilan;
}

/** « affichages : chances » du bilan d'un programme. */
const lignes = (texte: string, nombre = 0) => {
	const b = bilan(texte, nombre);
	return comparerBilans(b, b).map(
		(l) => `${l.affichages.join(' ')} : ${ecrireChances(l.a, b.cas)}`
	);
};

// =============================================================================
// Notation
// =============================================================================

describe('notation', () => {
	it('se lit et se réécrit, accents et « nombre » choisi compris', () => {
		expect(allerRetour(SOMME)).toBe(SOMME);
		expect(allerRetour('AFFICHER Nombre Aleatoire entre 1 et 6')).toBe(`afficher ${DE}`);
		expect(allerRetour('afficher nombre aléatoire entre 1 et nombre')).toBe(
			'afficher nombre aléatoire entre 1 et nombre'
		);
		expect(allerRetour('afficher nombre + 1 ; afficher nombre choisi')).toBe(
			'afficher nombre + 1 ; afficher nombre'
		);
	});

	it('borne calculée entre parenthèses, borne négative', () => {
		const texte = 'afficher nombre aléatoire entre −3 et (nombre × 2)';
		expect(allerRetour(texte)).toBe(texte);
	});

	it('le « et » des bornes n’est pas celui des conditions', () => {
		const texte = `si ${DE} = 6 et ${DE} > 2 alors [ afficher 1 ] sinon [ afficher 0 ]`;
		expect(allerRetour(texte)).toBe(texte);
	});

	it('mal écrit : le message montre la forme', () => {
		expect(message('afficher nombre aléatoire')).toContain('nombre aléatoire entre 1 et 6');
		expect(message('afficher nombre aléatoire entre 1')).toContain('nombre aléatoire entre 1 et 6');
		expect(message('afficher nombre aléatoire de 1 et 6')).toContain(
			'nombre aléatoire entre 1 et 6'
		);
	});

	it('refusé à la tortue', () => {
		const lu = texteVersEtatCalcul('avancer nombre aléatoire entre 1 et 6', { tortue: true });
		expect(lu.ok).toBe(false);
	});

	it('bloc de 3e ; une variable peut toujours s’appeler « aléatoire »', () => {
		expect(niveauDuBloc('calcul_nombre_aleatoire')).toBe('3e');
		expect(messageNiveau(SOMME, '4e')).toMatch(/« nombre aléatoire .* » est un bloc de 3e/);
		expect(messageNiveau(SOMME, '3e')).toBeNull();
		expect(verifierNomDeVariable('aléatoire')).toBeNull();
		const texte = `mettre aléatoire à ${DE} ; afficher aléatoire + nombre`;
		expect(allerRetour(texte)).toBe(texte);
	});
});

// =============================================================================
// Lancer
// =============================================================================

describe('lancer', () => {
	const lancer = (texte: string, ...suite: number[]) =>
		executerCalcul(etat(texte), 0, '3e', rangs(...suite));

	it('bornes comprises, ordre des bornes indifférent', () => {
		expect(lancer(`afficher ${DE}`, 0).affichages).toEqual([1]);
		expect(lancer(`afficher ${DE}`, 5).affichages).toEqual([6]);
		expect(lancer('afficher nombre aléatoire entre 6 et 1', 5).affichages).toEqual([6]);
		expect(lancer('afficher nombre aléatoire entre −2 et 2', 0).affichages).toEqual([-2]);
	});

	it('sans hasard fourni : de 1 à 6, entiers, pas toujours le même', () => {
		const r = executerCalcul(etat(`répéter 200 [ afficher ${DE} ]`), 0, '3e');
		expect(new Set(r.affichages)).toEqual(new Set([1, 2, 3, 4, 5, 6]));
	});

	it('borne non entière : arrêt, avec un message', () => {
		const r = lancer('afficher nombre aléatoire entre 1 et 2,5', 0);
		if (r.ok) throw new Error('pas d’erreur');
		expect(messageErreurCalcul(r.erreur)).toContain('il faut deux nombres entiers');
	});

	it('borne entière à l’arrondi du calcul près', () => {
		expect(lancer('afficher nombre aléatoire entre 1 et (0,1 × 30)', 2).affichages).toEqual([3]);
	});

	it('refusé en 4e', () => {
		expect(executerCalcul(etat(SOMME), 0, '4e').ok).toBe(false);
	});
});

// =============================================================================
// Bilan
// =============================================================================

describe('bilan de tous les cas', () => {
	it('un dé, deux dés', () => {
		expect(lignes(`si ${DE} = 6 alors [ afficher 1 ] sinon [ afficher 0 ]`)).toEqual([
			'0 : 5 sur 6',
			'1 : 1 sur 6'
		]);
		expect(bilan(SOMME).cas).toBe(36);
		expect(lignes(SOMME)).toHaveLength(11);
		expect(lignes(SOMME)).toContain('7 : 6 sur 36');
	});

	it('cas de chances inégales : fraction réduite', () => {
		// Pile (1) : on s'arrête ; face (2) : on relance. 3 cas : 1/2, 1/4, 1/4
		const relance =
			'mettre p à nombre aléatoire entre 1 et 2 ; si p = 2 alors [ mettre p à 2 + nombre aléatoire entre 1 et 2 ] ; afficher p';
		expect(lignes(relance)).toEqual(['1 : 1 sur 2', '3 : 1 sur 4', '4 : 1 sur 4']);
	});

	it('toujours, jamais', () => {
		expect(lignes('afficher nombre aléatoire entre 5 et 5')).toEqual(['5 : toujours']);
		const comparaison = comparerBilans(bilan(`afficher ${DE}`), bilan('afficher 7'));
		expect(ecrireChances(comparaison.at(-1)!.a, 6)).toBe('jamais');
	});
});

// =============================================================================
// Jugement
// =============================================================================

describe('jugement', () => {
	it('mêmes chances, écrit autrement : juste', () => {
		for (const reponse of [
			SOMME,
			`mettre a à ${DE} ; mettre b à ${DE} ; afficher b + a`,
			`répéter 2 [ ajouter ${DE} à s ] ; afficher s`,
			'afficher 14 − (nombre aléatoire entre 6 et 1 + nombre aléatoire entre 1 et 6)'
		]) {
			expect(juger(reponse, SOMME)).toEqual({ juste: true });
		}
	});

	it('pièce : gagner sur 1 ou gagner sur 2, c’est la même expérience', () => {
		const gagne = (n: number) =>
			`si nombre aléatoire entre 1 et 2 = ${n} alors [ afficher 1 ] sinon [ afficher 0 ]`;
		expect(juger(gagne(2), gagne(1))).toEqual({ juste: true });
	});

	it('un tirage de plus, sans effet, ne change rien', () => {
		expect(juger(`mettre x à ${DE} ; ${SOMME}`, SOMME)).toEqual({ juste: true });
	});

	it('mêmes résultats, autres chances : faux', () => {
		expect(juger('afficher nombre aléatoire entre 2 et 12', SOMME)).toEqual({ juste: false });
	});

	it('le double d’un dé, une borne fausse : faux', () => {
		expect(juger(`mettre a à ${DE} ; afficher a + a`, SOMME).juste).toBe(false);
		expect(juger('afficher nombre aléatoire entre 0 et 6', `afficher ${DE}`).juste).toBe(false);
	});

	it('l’ordre et le nombre des affichages comptent', () => {
		const deux = `mettre a à ${DE} ; afficher a ; afficher a × 10`;
		expect(juger(`mettre a à ${DE} ; afficher a × 10 ; afficher a`, deux).juste).toBe(false);
		expect(juger(`mettre a à ${DE} ; afficher a`, deux).juste).toBe(false);
	});

	it('fréquence calculée par deux chemins : égale à la marge près', () => {
		expect(juger(`afficher ${DE} × 0,1 + 0,2`, `afficher (${DE} + 2) ÷ 10`)).toEqual({
			juste: true
		});
	});

	it('le hasard manque, ou il est en trop : le dire', () => {
		expect(juger('afficher 7', SOMME)).toEqual({ juste: false, message: MANQUE_LE_HASARD });
		expect(juger(`afficher nombre + ${DE}`, 'afficher nombre + 1', [0, 1])).toEqual({
			juste: false,
			message: HASARD_EN_TROP
		});
	});

	it('hasard sans effet sur l’affichage : juste pour un attendu sans hasard', () => {
		expect(juger(`mettre x à ${DE} ; afficher nombre + 1`, 'afficher nombre + 1', [0, 1])).toEqual({
			juste: true
		});
	});

	it('rien d’affiché, erreur dans un seul cas', () => {
		expect(juger(`mettre a à ${DE}`, SOMME)).toEqual({ juste: false, message: RIEN_AFFICHE });
		expect(juger(`afficher 1 ÷ (${DE} − 6)`, SOMME).message).toContain('Division par zéro');
	});
});

describe('jugement avec un nombre de lancers choisi', () => {
	const COMPTE = `mettre c à 0 ; répéter nombre [ si ${DE} = 6 alors [ ajouter 1 à c ] ] ; afficher c`;

	it('juste sur 1 et 2 lancers', () => {
		expect(
			juger(
				`répéter nombre [ si ${DE} > 5 alors [ ajouter 1 à total ] ] ; afficher total`,
				COMPTE,
				[1, 2]
			)
		).toEqual({ juste: true });
	});

	it('nombre de lancers écrit en dur : faux, même quand il coïncide', () => {
		const deux = COMPTE.replace('répéter nombre', 'répéter 2');
		expect(juger(deux, COMPTE, [1, 2]).juste).toBe(false);
		expect(juger(deux, COMPTE, [2])).toEqual({ juste: false, message: PROGRAMME_CONSTANT });
	});
});

// =============================================================================
// Trop de cas
// =============================================================================

describe('trop de cas', () => {
	const CENT = `répéter 100 [ ajouter ${DE} à s ] ; afficher s`;

	it('programme de l’élève : faux, avec le message ; jamais juste comme attendu', () => {
		expect(juger(CENT, SOMME)).toEqual({ juste: false, message: TROP_DE_CAS });
		expect(juger(CENT, CENT).juste).toBe(false);
	});

	it('« jusqu’à obtenir un 6 » et bornes énormes : trop de cas', () => {
		const jusqua = `répéter jusqu’à d = 6 [ mettre d à ${DE} ] ; afficher d`;
		expect(juger(jusqua, SOMME).message).toBe(TROP_DE_CAS);
		expect(juger('afficher nombre aléatoire entre 1 et 1000000000', SOMME).message).toBe(
			TROP_DE_CAS
		);
	});

	it('borné en temps : le pire programme rend vite', () => {
		// 20 essais, un long calcul dans chaque cas
		const lourd = `répéter nombre [ répéter 90 [ ajouter 1 à s ] ] ; afficher s + ${DE} + ${DE} + ${DE} + ${DE}`;
		const essais = Array.from({ length: 20 }, (_, i) => 80 + i);
		const debut = performance.now();
		juger(lourd, 'afficher nombre', essais);
		juger(CENT, 'afficher nombre', essais);
		expect(performance.now() - debut).toBeLessThan(3000);
	});
});

describe('branchesNonParcourues avec du hasard', () => {
	it('les deux branches vues parmi tous les cas', () => {
		const si = (n: number) => `si ${DE} = ${n} alors [ afficher 1 ] sinon [ afficher 0 ]`;
		expect(branchesNonParcourues(etat(si(6)), [0], '3e')).toBeNull();
		expect(branchesNonParcourues(etat(si(7)), [0], '3e')).toEqual({ index: 0, jamais: 'vrai' });
	});
});

describe('revue de la PR', () => {
	it('dépendance au nombre non mesurable (trop de cas aux témoins) : rien de refusé', () => {
		const pieces = (corps: string, sortie: string) =>
			`répéter nombre [ répéter 12 [ ${corps} ] ] ; afficher ${sortie}`;
		const attendu = pieces('ajouter nombre aléatoire entre 0 et 1 à c', 'c');
		const eleve = pieces(
			'mettre x à nombre aléatoire entre 0 et 1 ; si x = 1 alors [ ajouter 1 à pile ] sinon [ ajouter 1 à face ]',
			'pile'
		);
		expect(juger(eleve, attendu, [1])).toEqual({ juste: true });
	});

	it('simulation plus fine que l’attendu : 30 sur 100 pour 3 sur 10, deux fois', () => {
		const deux = (n: number, k: number) =>
			`répéter 2 [ si nombre aléatoire entre 1 et ${n} ≤ ${k} alors [ ajouter 1 à c ] ] ; afficher c`;
		expect(juger(deux(100, 30), deux(10, 3))).toEqual({ juste: true });
		expect(juger(deux(100, 31), deux(10, 3))).toEqual({ juste: false });
	});

	it('tirage présent mais sans effet : on ne dit pas de tirer un nombre', () => {
		const si = (n: number) => `si ${DE} = ${n} alors [ afficher 1 ] sinon [ afficher 0 ]`;
		expect(juger(si(7), si(6))).toEqual({ juste: false, message: TOUJOURS_PAREIL });
	});

	it('boucle sans fin après un tirage : « ne s’arrête pas », pas « trop de tirages »', () => {
		const sansFin = `mettre x à ${DE} ; répéter jusqu’à x = 7 [ ajouter 0 à x ] ; afficher x`;
		expect(juger(sansFin, SOMME).message).toContain('ne s’arrête pas');
	});
});
