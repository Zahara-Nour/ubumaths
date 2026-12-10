/**
 * Fonctions de la page « Blocs » (journal `blockly-suites`, phase 0 validée le 2026-12-10) :
 * « pour … » (sans résultat), « pour … retourner » (avec résultat), appels, « si … retourner ».
 * Paramètres propres à l'appel ; les autres variables, communes au programme.
 */

import { describe, expect, it } from 'vitest';

import {
	APPELS_IMBRIQUES_MAX,
	BLOCS_PROGRAMME,
	executerProgramme,
	LIMITE_PAS_PROGRAMME,
	messageErreurProgramme
} from '../interpreteur';

// Blocs sérialisés comme les rend `Blockly.serialization.workspaces.save` (Blockly 13).

type Bloc = Record<string, unknown>;

let prochainId = 0;

function bloc(type: string, reste: Bloc = {}): Bloc {
	prochainId++;
	return { type, id: `f${prochainId}`, ...reste };
}

function nombre(n: number): Bloc {
	return bloc('math_number', { fields: { NUM: n } });
}

function entree(valeur: Bloc | undefined) {
	if (valeur === undefined) return undefined;
	return valeur.type === 'math_number' ? { shadow: valeur } : { block: valeur };
}

function entrees(liste: Record<string, Bloc | undefined>) {
	const rendu: Record<string, unknown> = {};
	for (const [nom, valeur] of Object.entries(liste)) {
		const e = entree(valeur);
		if (e) rendu[nom] = e;
	}
	return rendu;
}

function enchainer(blocs: Bloc[]): Bloc | undefined {
	for (let i = blocs.length - 2; i >= 0; i--) blocs[i].next = { block: blocs[i + 1] };
	return blocs[0];
}

function corps(blocs: Bloc[]) {
	const pile = enchainer(blocs);
	return pile ? { block: pile } : undefined;
}

const VARIABLES = [
	{ name: 'x', id: 'vx' },
	{ name: 'n', id: 'vn' },
	{ name: 'total', id: 'vt' }
];

let y = 0;

/** Espace de travail ; les piles sont placées de haut en bas dans l'ordre donné. */
function espace(...piles: Bloc[]) {
	for (const pile of piles) pile.y = y += 100;
	return { blocks: { languageVersion: 0, blocks: piles }, variables: VARIABLES };
}

function afficher(valeur?: Bloc): Bloc {
	return bloc('text_print', { inputs: entrees({ TEXT: valeur }) });
}

function lire(id: string): Bloc {
	return bloc('variables_get', { fields: { VAR: { id } } });
}

function mettre(id: string, valeur?: Bloc): Bloc {
	return bloc('variables_set', { fields: { VAR: { id } }, inputs: entrees({ VALUE: valeur }) });
}

function operation(OP: string, a?: Bloc, b?: Bloc): Bloc {
	return bloc('math_arithmetic', { fields: { OP }, inputs: entrees({ A: a, B: b }) });
}

function comparer(OP: string, a?: Bloc, b?: Bloc): Bloc {
	return bloc('logic_compare', { fields: { OP }, inputs: entrees({ A: a, B: b }) });
}

interface Parametre {
	name: string;
	id: string;
}

/** « pour nom(paramètres) » ; avec `retour`, « … rendre retour ». */
function definir(
	nom: string,
	parametres: Parametre[],
	blocs: Bloc[],
	retour?: Bloc | 'vide'
): Bloc {
	const avecResultat = retour !== undefined;
	return bloc(avecResultat ? 'procedures_defreturn' : 'procedures_defnoreturn', {
		...(parametres.length > 0 && { extraState: { params: parametres } }),
		fields: { NAME: nom },
		inputs: {
			...(blocs.length > 0 && { STACK: corps(blocs) }),
			...(retour !== undefined && retour !== 'vide' && { RETURN: entree(retour) })
		}
	});
}

function appel(type: 'procedures_callnoreturn' | 'procedures_callreturn') {
	return (nom: string, parametres: string[], args: (Bloc | undefined)[]): Bloc => {
		const inputs: Record<string, Bloc | undefined> = {};
		args.forEach((a, k) => (inputs[`ARG${k}`] = a));
		return bloc(type, {
			extraState: { name: nom, ...(parametres.length > 0 && { params: parametres }) },
			inputs: entrees(inputs)
		});
	};
}

const faire = appel('procedures_callnoreturn');
const valeurDe = appel('procedures_callreturn');

/** « si condition, rendre valeur » (`valeur` absente : fonction sans résultat). */
function siRendre(condition: Bloc, valeur?: Bloc): Bloc {
	return bloc('procedures_ifreturn', {
		extraState: `<mutation value="${valeur === undefined ? 0 : 1}"></mutation>`,
		inputs: entrees({ CONDITION: condition, VALUE: valeur })
	});
}

function vrai(): Bloc {
	return bloc('logic_boolean', { fields: { BOOL: 'TRUE' } });
}

const N: Parametre = { name: 'n', id: 'vn' };

// =============================================================================

describe('fonctions — cas nominaux', () => {
	it('les blocs des fonctions sont connus du moteur', () => {
		for (const type of [
			'procedures_defnoreturn',
			'procedures_defreturn',
			'procedures_callnoreturn',
			'procedures_callreturn',
			'procedures_ifreturn'
		]) {
			expect(BLOCS_PROGRAMME.has(type), type).toBe(true);
		}
	});

	it('carré(7) rend 49 ; la définition, placée n’importe où, ne s’exécute pas seule', () => {
		const r = executerProgramme(
			espace(
				afficher(valeurDe('carré', ['n'], [nombre(7)])),
				definir('carré', [N], [afficher(nombre(0))], operation('MULTIPLY', lire('vn'), lire('vn')))
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['0', '49'] });
	});

	it('une fonction sans résultat, appelée deux fois', () => {
		const r = executerProgramme(
			espace(
				definir('dire', [], [afficher(nombre(1)), afficher(nombre(2))]),
				enchainer([faire('dire', [], []), faire('dire', [], [])])!
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['1', '2', '1', '2'] });
	});

	it('le nom de la fonction se retrouve sans tenir compte des majuscules (comme Blockly)', () => {
		const r = executerProgramme(
			espace(definir('Dire', [], [afficher(nombre(1))]), faire('dire', [], []))
		);
		expect(r).toMatchObject({ ok: true, sorties: ['1'] });
	});

	it('le paramètre ne vit que dans l’appel : la variable du même nom retrouve sa valeur', () => {
		const r = executerProgramme(
			espace(
				definir('f', [N], [mettre('vn', nombre(100)), afficher(lire('vn'))]),
				enchainer([mettre('vn', nombre(5)), faire('f', ['n'], [nombre(1)]), afficher(lire('vn'))])!
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['100', '5'] });
	});

	it('un paramètre sans valeur avant l’appel n’en a toujours pas après', () => {
		const get = lire('vn');
		const r = executerProgramme(
			espace(definir('f', [N], []), enchainer([faire('f', ['n'], [nombre(1)]), afficher(get)])!)
		);
		expect(r.erreur).toEqual({ type: 'variable-sans-valeur', nom: 'n', blocId: get.id });
	});

	it('les autres variables sont communes : la fonction change « total » pour tout le programme', () => {
		const r = executerProgramme(
			espace(
				definir('ajouter', [N], [mettre('vt', operation('ADD', lire('vt'), lire('vn')))]),
				enchainer([
					mettre('vt', nombre(0)),
					faire('ajouter', ['n'], [nombre(3)]),
					faire('ajouter', ['n'], [nombre(4)]),
					afficher(lire('vt'))
				])!
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['7'] });
	});

	it('les arguments sont calculés avant l’appel, avec les valeurs de l’appelant', () => {
		// f(n + 1) depuis f : n de l'appelant
		const r = executerProgramme(
			espace(
				definir(
					'compter',
					[N],
					[
						siRendre(comparer('GT', lire('vn'), nombre(3))),
						afficher(lire('vn')),
						faire('compter', ['n'], [operation('ADD', lire('vn'), nombre(1))])
					]
				),
				faire('compter', ['n'], [nombre(1)])
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['1', '2', '3'] });
	});

	it('récursion : factorielle de 10', () => {
		const fact = definir(
			'fact',
			[N],
			[siRendre(comparer('LTE', lire('vn'), nombre(1)), nombre(1))],
			operation(
				'MULTIPLY',
				lire('vn'),
				valeurDe('fact', ['n'], [operation('MINUS', lire('vn'), nombre(1))])
			)
		);
		const r = executerProgramme(espace(fact, afficher(valeurDe('fact', ['n'], [nombre(10)]))));
		expect(r).toMatchObject({ ok: true, sorties: ['3628800'] });
	});

	it('« si … retourner » arrête la fonction sans résultat, au milieu d’une boucle', () => {
		const boucle = bloc('controls_repeat_ext', {
			inputs: {
				...entrees({ TIMES: nombre(5) }),
				DO: corps([afficher(nombre(1)), siRendre(vrai())])
			}
		});
		const r = executerProgramme(
			espace(
				definir('f', [], [boucle, afficher(nombre(9))]),
				enchainer([faire('f', [], []), afficher(nombre(2))])!
			)
		);
		expect(r).toMatchObject({ ok: true, sorties: ['1', '2'] });
	});

	it('une fonction qui rend un résultat peut être appelée comme instruction (résultat ignoré)', () => {
		const r = executerProgramme(
			espace(definir('f', [], [afficher(nombre(1))], nombre(2)), faire('f', [], []))
		);
		expect(r).toMatchObject({ ok: true, sorties: ['1'] });
	});

	it('les pas faits dans la fonction comptent : une boucle sans fin dedans est arrêtée', () => {
		const sansFin = bloc('controls_whileUntil', {
			fields: { MODE: 'WHILE' },
			inputs: entrees({ BOOL: vrai() })
		});
		const r = executerProgramme(espace(definir('f', [], [sansFin]), faire('f', [], [])));
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-long' } });
		expect(r.pas).toBe(LIMITE_PAS_PROGRAMME);
	});
});

describe('fonctions — limites et erreurs, avec le bloc fautif', () => {
	it('une fonction qui s’appelle sans fin est arrêtée : trop d’appels imbriqués', () => {
		const r = executerProgramme(espace(definir('f', [], [faire('f', [], [])]), faire('f', [], [])));
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-d-appels' } });
		expect(messageErreurProgramme(r.erreur!)).toBe(
			'Trop d’appels imbriqués : le programme a été arrêté.'
		);
	});

	it(`${APPELS_IMBRIQUES_MAX} appels imbriqués passent, avec des calculs à chaque niveau`, () => {
		// somme(n) = n + somme(n − 1), somme(0) = 0
		const somme = definir(
			'somme',
			[N],
			[siRendre(comparer('EQ', lire('vn'), nombre(0)), nombre(0))],
			operation(
				'ADD',
				lire('vn'),
				valeurDe('somme', ['n'], [operation('MINUS', lire('vn'), nombre(1))])
			)
		);
		const n = APPELS_IMBRIQUES_MAX - 1;
		const r = executerProgramme(espace(somme, afficher(valeurDe('somme', ['n'], [nombre(n)]))));
		expect(r).toMatchObject({ ok: true, sorties: [String((n * (n + 1)) / 2)] });
	});

	it('récursion dont le résultat est une expression imbriquée sur 300 niveaux : trop d’appels, jamais « illisible »', () => {
		// f rend (((f() + 1) + 1) … + 1) : la pile de JavaScript déborderait avant 200 appels
		let expression: Bloc = valeurDe('f', [], []);
		for (let k = 0; k < 300; k++) expression = operation('ADD', expression, nombre(1));
		const r = executerProgramme(
			espace(definir('f', [], [], expression), afficher(valeurDe('f', [], [])))
		);
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-d-appels' } });
	});

	it('même chose avec des « si » imbriqués sur 300 niveaux', () => {
		let corpsF: Bloc = faire('f', [], []);
		for (let k = 0; k < 300; k++) {
			corpsF = bloc('controls_if', {
				inputs: { IF0: { block: vrai() }, DO0: { block: corpsF } }
			});
		}
		const r = executerProgramme(espace(definir('f', [], [corpsF]), faire('f', [], [])));
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-d-appels' } });
	});

	it('un bloc accroché sous une définition est refusé avant toute exécution', () => {
		const def = definir('f', [], []);
		const inconnu = bloc('js_eval');
		def.next = { block: inconnu };
		const r = executerProgramme(espace(afficher(nombre(1)), def));
		expect(r).toMatchObject({ ok: false, sorties: [], erreur: { type: 'bloc-inconnu' } });
	});

	it('appel d’une fonction supprimée, avec son nom', () => {
		const a = faire('disparue', [], []);
		const r = executerProgramme(espace(a));
		expect(r.erreur).toEqual({ type: 'fonction-inconnue', nom: 'disparue', blocId: a.id });
		expect(messageErreurProgramme(r.erreur!)).toMatch(/« disparue »/);
	});

	it('appel d’une fonction désactivée = fonction absente', () => {
		const def = definir('f', [], [afficher(nombre(1))]);
		def.enabled = false;
		const a = faire('f', [], []);
		const r = executerProgramme(espace(def, a));
		expect(r.erreur).toMatchObject({ type: 'fonction-inconnue', blocId: a.id });
	});

	it('paramètre sans valeur dans l’appel, avec son nom et celui de la fonction', () => {
		const a = valeurDe('carré', ['n'], [undefined]);
		const r = executerProgramme(espace(definir('carré', [N], [], lire('vn')), afficher(a)));
		expect(r.erreur).toEqual({
			type: 'parametre-sans-valeur',
			parametre: 'n',
			fonction: 'carré',
			blocId: a.id
		});
		expect(messageErreurProgramme(r.erreur!)).toBe(
			'Il manque la valeur du paramètre « n » dans cet appel de « carré ».'
		);
	});

	it('« si … retourner » hors d’une fonction', () => {
		const rendre = siRendre(vrai());
		const r = executerProgramme(espace(enchainer([afficher(nombre(1)), rendre])!));
		expect(r).toMatchObject({
			ok: false,
			sorties: ['1'],
			erreur: { type: 'rendre-hors-fonction', blocId: rendre.id }
		});
		expect(messageErreurProgramme(r.erreur!).length).toBeGreaterThan(10);
	});

	it('une fonction qui ne rend rien, utilisée comme valeur', () => {
		const a = valeurDe('f', [], []);
		const r = executerProgramme(espace(definir('f', [], [afficher(nombre(1))]), afficher(a)));
		expect(r.erreur).toEqual({ type: 'fonction-sans-resultat', nom: 'f', blocId: a.id });
		expect(messageErreurProgramme(r.erreur!)).toMatch(/« f »/);
	});

	it('« rendre » vide d’une fonction qui rend un résultat : il manque une valeur', () => {
		const def = definir('f', [], [], 'vide');
		const r = executerProgramme(espace(def, afficher(valeurDe('f', [], []))));
		expect(r.erreur).toEqual({ type: 'entree-vide', blocId: def.id });
	});

	it('« si … retourner » sans valeur dans une fonction qui rend un résultat : il manque une valeur', () => {
		const rendre = siRendre(vrai());
		const r = executerProgramme(
			espace(definir('f', [], [rendre], nombre(1)), afficher(valeurDe('f', [], [])))
		);
		expect(r.erreur).toEqual({ type: 'entree-vide', blocId: rendre.id });
	});

	it('deux fonctions du même nom : programme illisible', () => {
		const r = executerProgramme(
			espace(definir('f', [], []), definir('F', [], []), faire('f', [], []))
		);
		expect(r.erreur).toEqual({ type: 'programme-illisible' });
	});

	it('paramètres mal formés : programme illisible', () => {
		const def = definir('f', [], []);
		def.extraState = { params: [{ name: 'n' }] };
		const r = executerProgramme(espace(def, faire('f', ['n'], [nombre(1)])));
		expect(r.erreur).toEqual({ type: 'programme-illisible' });
	});

	it('un bloc inconnu dans le corps d’une fonction est refusé avant toute exécution', () => {
		const inconnu = bloc('js_eval');
		const r = executerProgramme(espace(afficher(nombre(1)), definir('f', [], [inconnu])));
		expect(r).toMatchObject({
			ok: false,
			sorties: [],
			erreur: { type: 'bloc-inconnu', blocId: inconnu.id }
		});
	});
});
