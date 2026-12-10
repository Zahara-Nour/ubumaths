import { describe, expect, it } from 'vitest';

import {
	executerProgramme,
	LIMITE_PAS_PROGRAMME,
	LONGUEUR_TEXTE_MAX,
	messageErreurProgramme,
	CARACTERES_SORTIES_MAX,
	SORTIES_MAX,
	TAILLE_LISTE_MAX,
	type ResultatProgramme
} from '../interpreteur';

// Blocs sérialisés comme les rend `Blockly.serialization.workspaces.save`.

type Bloc = Record<string, unknown>;

let prochainId = 0;

/** Bloc avec un identifiant, comme Blockly les sauve. */
function bloc(type: string, reste: Bloc = {}): Bloc {
	prochainId++;
	return { type, id: `b${prochainId}`, ...reste };
}

function nombre(n: number): Bloc {
	return bloc('math_number', { fields: { NUM: n } });
}

function texte(t: string): Bloc {
	return bloc('text', { fields: { TEXT: t } });
}

function booleen(b: boolean): Bloc {
	return bloc('logic_boolean', { fields: { BOOL: b ? 'TRUE' : 'FALSE' } });
}

function entree(valeur: Bloc | undefined) {
	if (valeur === undefined) return undefined;
	return valeur.type === 'math_number' || valeur.type === 'text'
		? { shadow: valeur }
		: { block: valeur };
}

/** Entrées sans les vides (Blockly ne sauve pas une entrée vide). */
function entrees(liste: Record<string, Bloc | undefined>) {
	const rendu: Record<string, unknown> = {};
	for (const [nom, valeur] of Object.entries(liste)) {
		const e = entree(valeur);
		if (e) rendu[nom] = e;
	}
	return rendu;
}

function corps(blocs: Bloc[]) {
	const pile = enchainer(blocs);
	return pile ? { block: pile } : undefined;
}

function enchainer(blocs: Bloc[]): Bloc | undefined {
	for (let i = blocs.length - 2; i >= 0; i--) blocs[i].next = { block: blocs[i + 1] };
	return blocs[0];
}

const VARIABLES = [
	{ name: 'x', id: 'vx' },
	{ name: 'i', id: 'vi' },
	{ name: 'liste', id: 'vl' },
	{ name: 'Côté', id: 'vc1' },
	{ name: 'cote', id: 'vc2' }
];

function espace(...piles: Bloc[]) {
	return { blocks: { languageVersion: 0, blocks: piles }, variables: VARIABLES };
}

function programme(...blocs: Bloc[]) {
	const pile = enchainer(blocs);
	return espace(...(pile ? [pile] : []));
}

function afficher(valeur?: Bloc): Bloc {
	return bloc('text_print', { inputs: entrees({ TEXT: valeur }) });
}

function operation(OP: string, a?: Bloc, b?: Bloc): Bloc {
	return bloc('math_arithmetic', { fields: { OP }, inputs: entrees({ A: a, B: b }) });
}

function comparer(OP: string, a?: Bloc, b?: Bloc): Bloc {
	return bloc('logic_compare', { fields: { OP }, inputs: entrees({ A: a, B: b }) });
}

function lire(id: string): Bloc {
	return bloc('variables_get', { fields: { VAR: { id } } });
}

function mettre(id: string, valeur?: Bloc): Bloc {
	return bloc('variables_set', { fields: { VAR: { id } }, inputs: entrees({ VALUE: valeur }) });
}

function augmenter(id: string, valeur: Bloc): Bloc {
	return bloc('math_change', { fields: { VAR: { id } }, inputs: entrees({ DELTA: valeur }) });
}

function pour(id: string, de: Bloc, a: Bloc, par: Bloc, blocs: Bloc[]): Bloc {
	return bloc('controls_for', {
		fields: { VAR: { id } },
		inputs: { ...entrees({ FROM: de, TO: a, BY: par }), ...(blocs.length && { DO: corps(blocs) }) }
	});
}

function repeter(fois: Bloc, blocs: Bloc[]): Bloc {
	return bloc('controls_repeat_ext', {
		inputs: { ...entrees({ TIMES: fois }), ...(blocs.length && { DO: corps(blocs) }) }
	});
}

function tantQue(mode: 'WHILE' | 'UNTIL', condition: Bloc | undefined, blocs: Bloc[]): Bloc {
	return bloc('controls_whileUntil', {
		fields: { MODE: mode },
		inputs: { ...entrees({ BOOL: condition }), ...(blocs.length && { DO: corps(blocs) }) }
	});
}

/** « si » avec ses « sinon si » ([condition, corps]) et son « sinon » éventuel. */
function si(branches: [Bloc | undefined, Bloc[]][], sinon?: Bloc[]): Bloc {
	const inputs: Record<string, unknown> = {};
	branches.forEach(([condition, blocs], k) => {
		if (condition) inputs[`IF${k}`] = entree(condition);
		const c = corps(blocs);
		if (c) inputs[`DO${k}`] = c;
	});
	if (sinon) {
		const c = corps(sinon);
		if (c) inputs.ELSE = c;
	}
	return bloc('controls_if', {
		...((branches.length > 1 || sinon) && {
			extraState: {
				...(branches.length > 1 && { elseIfCount: branches.length - 1 }),
				...(sinon && { hasElse: true })
			}
		}),
		inputs
	});
}

function joindre(...morceaux: (Bloc | undefined)[]): Bloc {
	const inputs: Record<string, unknown> = {};
	morceaux.forEach((m, k) => {
		const e = entree(m);
		if (e) inputs[`ADD${k}`] = e;
	});
	return bloc('text_join', { extraState: { itemCount: morceaux.length }, inputs });
}

function creerListe(...elements: (Bloc | undefined)[]): Bloc {
	const inputs: Record<string, unknown> = {};
	elements.forEach((m, k) => {
		const e = entree(m);
		if (e) inputs[`ADD${k}`] = e;
	});
	return bloc('lists_create_with', { extraState: { itemCount: elements.length }, inputs });
}

function ajouter(element: Bloc, liste: Bloc): Bloc {
	return bloc('liste_ajouter', { inputs: entrees({ ELEMENT: element, LISTE: liste }) });
}

function element(rang: Bloc, liste: Bloc): Bloc {
	return bloc('liste_element', { inputs: entrees({ RANG: rang, LISTE: liste }) });
}

function avancer(n: Bloc): Bloc {
	return bloc('tortue_avancer', { inputs: entrees({ VALEUR: n }) });
}

function tourner(sens: 'gauche' | 'droite', angle: Bloc): Bloc {
	return bloc(`tortue_${sens}`, { inputs: entrees({ ANGLE: angle }) });
}

function sorties(r: ResultatProgramme): string[] {
	return r.sorties;
}

// =============================================================================

describe('executerProgramme — cas nominaux', () => {
	it('affiche un nombre, un texte, un booléen', () => {
		const r = executerProgramme(
			programme(afficher(nombre(3)), afficher(texte('bonjour')), afficher(booleen(true)))
		);
		expect(r.ok).toBe(true);
		expect(sorties(r)).toEqual(['3', 'bonjour', 'vrai']);
	});

	it('écrit les nombres à la française, sans le bruit de la machine', () => {
		const r = executerProgramme(
			programme(
				afficher(operation('ADD', nombre(0.1), nombre(0.2))),
				afficher(nombre(2.5)),
				afficher(nombre(-3)),
				afficher(operation('POWER', nombre(2), nombre(10))),
				afficher(operation('DIVIDE', nombre(1), nombre(3)))
			)
		);
		expect(sorties(r)).toEqual(['0,3', '2,5', '-3', '1024', '0,333333333333']);
	});

	it('variables : mettre, ajouter à', () => {
		const r = executerProgramme(
			programme(mettre('vx', nombre(2)), augmenter('vx', nombre(3)), afficher(lire('vx')))
		);
		expect(sorties(r)).toEqual(['5']);
	});

	it('deux variables aux noms proches restent distinctes (« Côté » et « cote »)', () => {
		const r = executerProgramme(
			programme(
				mettre('vc1', nombre(1)),
				mettre('vc2', nombre(2)),
				afficher(lire('vc1')),
				afficher(lire('vc2'))
			)
		);
		expect(sorties(r)).toEqual(['1', '2']);
	});

	it('pour i allant de 1 à 3, de 3 à 1, de 1 à 5 par 2', () => {
		const r = executerProgramme(
			programme(
				pour('vi', nombre(1), nombre(3), nombre(1), [afficher(lire('vi'))]),
				pour('vi', nombre(3), nombre(1), nombre(1), [afficher(lire('vi'))]),
				pour('vi', nombre(1), nombre(5), nombre(2), [afficher(lire('vi'))])
			)
		);
		expect(sorties(r)).toEqual(['1', '2', '3', '3', '2', '1', '1', '3', '5']);
	});

	it('pour i de 0 à 1 par 0,1 va jusqu’à 1 malgré les arrondis', () => {
		const r = executerProgramme(
			programme(pour('vi', nombre(0), nombre(1), nombre(0.1), [afficher(lire('vi'))]))
		);
		expect(sorties(r)).toHaveLength(11);
		expect(sorties(r).at(-1)).toBe('1');
	});

	it('répéter n fois', () => {
		const r = executerProgramme(programme(repeter(nombre(3), [afficher(texte('a'))])));
		expect(sorties(r)).toEqual(['a', 'a', 'a']);
	});

	it('si / sinon si / sinon', () => {
		const prog = (n: number) =>
			programme(
				mettre('vx', nombre(n)),
				si(
					[
						[comparer('LT', lire('vx'), nombre(0)), [afficher(texte('négatif'))]],
						[comparer('EQ', lire('vx'), nombre(0)), [afficher(texte('nul'))]]
					],
					[afficher(texte('positif'))]
				)
			);
		expect(sorties(executerProgramme(prog(-2)))).toEqual(['négatif']);
		expect(sorties(executerProgramme(prog(0)))).toEqual(['nul']);
		expect(sorties(executerProgramme(prog(5)))).toEqual(['positif']);
	});

	it('tant que / jusqu’à', () => {
		const r = executerProgramme(
			programme(
				mettre('vx', nombre(1)),
				tantQue('WHILE', comparer('LT', lire('vx'), nombre(10)), [
					mettre('vx', operation('MULTIPLY', lire('vx'), nombre(2)))
				]),
				afficher(lire('vx')),
				tantQue('UNTIL', comparer('LTE', lire('vx'), nombre(1)), [augmenter('vx', nombre(-5))]),
				afficher(lire('vx'))
			)
		);
		expect(sorties(r)).toEqual(['16', '1']);
	});

	it('ET / OU / NON, égalité des textes', () => {
		const r = executerProgramme(
			programme(
				afficher(
					bloc('logic_operation', {
						fields: { OP: 'AND' },
						inputs: entrees({ A: booleen(true), B: booleen(false) })
					})
				),
				afficher(bloc('logic_negate', { inputs: entrees({ BOOL: booleen(false) }) })),
				afficher(comparer('EQ', texte('a'), texte('a'))),
				afficher(comparer('EQ', nombre(1), texte('1')))
			)
		);
		expect(sorties(r)).toEqual(['faux', 'vrai', 'vrai', 'faux']);
	});

	it('reste de la division : euclidien', () => {
		const r = executerProgramme(
			programme(
				afficher(
					bloc('math_modulo', { inputs: entrees({ DIVIDEND: nombre(-7), DIVISOR: nombre(3) }) })
				)
			)
		);
		expect(sorties(r)).toEqual(['2']);
	});

	it('texte : joindre, longueur', () => {
		const r = executerProgramme(
			programme(
				mettre('vx', nombre(2.5)),
				afficher(joindre(texte('x = '), lire('vx'))),
				afficher(bloc('text_length', { inputs: entrees({ VALUE: texte('abc') }) }))
			)
		);
		expect(sorties(r)).toEqual(['x = 2,5', '3']);
	});

	it('listes : créer, ajouter, élément n° k (à partir de 1), longueur, affichage', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe(nombre(1), nombre(2), nombre(3))),
				ajouter(nombre(4.5), lire('vl')),
				afficher(element(nombre(1), lire('vl'))),
				afficher(element(nombre(4), lire('vl'))),
				afficher(bloc('lists_length', { inputs: entrees({ VALUE: lire('vl') }) })),
				afficher(lire('vl')),
				afficher(creerListe())
			)
		);
		expect(r.ok).toBe(true);
		expect(sorties(r)).toEqual(['1', '4,5', '4', '[1 ; 2 ; 3 ; 4,5]', '[]']);
	});

	it('nombre au hasard entre a et b : bornes comprises, ordre indifférent', () => {
		const hasard = (a: number, b: number) =>
			bloc('math_random_int', { inputs: entrees({ FROM: nombre(a), TO: nombre(b) }) });
		const prog = programme(afficher(hasard(1, 6)), afficher(hasard(6, 1)));
		expect(sorties(executerProgramme(prog, { alea: () => 0 }))).toEqual(['1', '1']);
		expect(sorties(executerProgramme(prog, { alea: () => 0.9999 }))).toEqual(['6', '6']);
	});

	it('les piles s’exécutent de haut en bas ; un bloc valeur posé seul est ignoré', () => {
		const haut = afficher(texte('haut'));
		haut.y = 0;
		const bas = afficher(texte('bas'));
		bas.y = 100;
		const seul = nombre(7);
		const r = executerProgramme(espace(bas, seul, haut));
		expect(sorties(r)).toEqual(['haut', 'bas']);
	});

	it('un bloc désactivé ne s’exécute pas', () => {
		const muet = afficher(texte('non'));
		muet.enabled = false;
		const r = executerProgramme(programme(muet, afficher(texte('oui'))));
		expect(sorties(r)).toEqual(['oui']);
	});

	it('tortue : trace, et dit si le programme s’en sert', () => {
		const carre = programme(
			repeter(nombre(4), [avancer(nombre(10)), tourner('gauche', nombre(90))])
		);
		const r = executerProgramme(carre);
		expect(r.ok).toBe(true);
		expect(r.utiliseTortue).toBe(true);
		expect(r.segments).toHaveLength(4);
		expect(r.tortue).toMatchObject({ x: 0, y: 0, cap: 0 });
		expect(executerProgramme(programme(afficher(nombre(1)))).utiliseTortue).toBe(false);
	});

	it('tortue et console ensemble', () => {
		const r = executerProgramme(
			programme(
				pour('vi', nombre(1), nombre(3), nombre(1), [avancer(lire('vi')), afficher(lire('vi'))])
			)
		);
		expect(sorties(r)).toEqual(['1', '2', '3']);
		expect(r.segments).toHaveLength(3);
	});
});

describe('executerProgramme — limites', () => {
	it('programme vide : erreur « vide »', () => {
		const r = executerProgramme(programme());
		expect(r).toMatchObject({ ok: false, erreur: { type: 'vide' } });
		expect(messageErreurProgramme({ type: 'vide' })).toMatch(/Ajoute des blocs/);
	});

	it('boucle sans fin : arrêtée, les affichages d’avant restent', () => {
		const r = executerProgramme(
			programme(afficher(texte('avant')), tantQue('WHILE', booleen(true), []))
		);
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-long' } });
		expect(sorties(r)).toEqual(['avant']);
		expect(r.pas).toBe(LIMITE_PAS_PROGRAMME);
	});

	it('console bornée : au-delà, plus rien n’est gardé, et c’est signalé', () => {
		const r = executerProgramme(
			programme(repeter(nombre(SORTIES_MAX + 5), [afficher(texte('a'))]))
		);
		expect(r.ok).toBe(true);
		expect(sorties(r)).toHaveLength(SORTIES_MAX);
		expect(r.sortiesTronquees).toBe(true);
	});

	it('console bornée en caractères : de longues lignes s’arrêtent avant 1 000 lignes', () => {
		// 1 000 lignes de 1 000 caractères = 1 000 000 caractères : bien au-delà du plafond
		const r = executerProgramme(
			programme(
				mettre('vx', texte('x'.repeat(1_000))),
				repeter(nombre(SORTIES_MAX), [afficher(lire('vx'))])
			)
		);
		expect(r.ok).toBe(true);
		expect(r.sortiesTronquees).toBe(true);
		const total = sorties(r).reduce((somme, ligne) => somme + ligne.length, 0);
		expect(total).toBeLessThanOrEqual(CARACTERES_SORTIES_MAX);
		expect(sorties(r).length).toBeLessThan(SORTIES_MAX);
	});

	it('liste trop grande : refusée', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe()),
				repeter(nombre(TAILLE_LISTE_MAX + 1), [ajouter(nombre(0), lire('vl'))])
			)
		);
		expect(r).toMatchObject({ ok: false, erreur: { type: 'liste-trop-grande' } });
	});

	it('texte trop long : refusé', () => {
		const r = executerProgramme(
			programme(
				mettre('vx', texte('aaaaaaaaaa')),
				repeter(nombre(LONGUEUR_TEXTE_MAX), [mettre('vx', joindre(lire('vx'), lire('vx')))])
			)
		);
		expect(r).toMatchObject({ ok: false, erreur: { type: 'texte-trop-long' } });
	});

	it('une liste qui se contient elle-même s’affiche sans boucler', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe(nombre(1))),
				ajouter(lire('vl'), lire('vl')),
				afficher(lire('vl')),
				afficher(comparer('EQ', lire('vl'), lire('vl')))
			)
		);
		expect(r.ok).toBe(true);
		expect(sorties(r)).toEqual(['[1 ; […]]', 'vrai']);
	});

	it('deux listes distinctes de même contenu sont égales', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe(nombre(1), creerListe(texte('a')))),
				mettre('vx', creerListe(nombre(1), creerListe(texte('a')))),
				afficher(comparer('EQ', lire('vl'), lire('vx'))),
				ajouter(nombre(2), lire('vx')),
				afficher(comparer('EQ', lire('vl'), lire('vx')))
			)
		);
		expect(sorties(r)).toEqual(['vrai', 'faux']);
	});

	it('listes faites de morceaux partagés (a = [a, a] × 40) : comparaison arrêtée au nombre de pas', () => {
		// 2⁴⁰ comparaisons sans borne (revue de la PR 1a) ; arrêt rapide attendu
		const doubler = (id: string) =>
			repeter(nombre(40), [mettre(id, creerListe(lire(id), lire(id)))]);
		const debut = performance.now();
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe()),
				mettre('vx', creerListe()),
				doubler('vl'),
				doubler('vx'),
				afficher(comparer('EQ', lire('vl'), lire('vx')))
			)
		);
		expect(r).toMatchObject({ ok: false, erreur: { type: 'trop-long' } });
		expect(performance.now() - debut).toBeLessThan(2_000);
	});

	it('deux listes qui se contiennent chacune : différentes au-delà de 50 niveaux, sans blocage', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe()),
				ajouter(lire('vl'), lire('vl')),
				ajouter(lire('vl'), lire('vl')),
				mettre('vx', creerListe()),
				ajouter(lire('vx'), lire('vx')),
				ajouter(lire('vx'), lire('vx')),
				afficher(comparer('EQ', lire('vl'), lire('vx')))
			)
		);
		expect(r.ok).toBe(true);
		expect(sorties(r)).toEqual(['faux']);
	});

	it('créer une liste de plus de TAILLE_LISTE_MAX éléments : refusé avant de rien évaluer', () => {
		const grande = bloc('lists_create_with', {
			extraState: { itemCount: TAILLE_LISTE_MAX + 1 },
			inputs: {}
		});
		const r = executerProgramme(programme(afficher(grande)));
		expect(r.erreur).toEqual({ type: 'liste-trop-grande', blocId: grande.id });
	});

	it('comparer en boucle deux grandes listes reste borné en pas', () => {
		const r = executerProgramme(
			programme(
				mettre('vl', creerListe()),
				repeter(nombre(5_000), [ajouter(nombre(1), lire('vl'))]),
				mettre('vx', creerListe()),
				repeter(nombre(5_000), [ajouter(nombre(1), lire('vx'))]),
				tantQue('WHILE', comparer('EQ', lire('vl'), lire('vx')), [])
			)
		);
		expect(r.erreur?.type).toBe('trop-long');
		expect(r.pas).toBe(LIMITE_PAS_PROGRAMME);
	});

	it('longueur de : texte ou liste, dans les deux blocs', () => {
		const r = executerProgramme(
			programme(
				afficher(bloc('text_length', { inputs: entrees({ VALUE: creerListe(nombre(1)) }) })),
				afficher(bloc('lists_length', { inputs: entrees({ VALUE: texte('ab') }) }))
			)
		);
		expect(sorties(r)).toEqual(['1', '2']);
	});

	it('champ de nombre vide ou illisible : programme illisible ; « 1e400 » : trop grand', () => {
		const champ = (NUM: unknown) => ({ type: 'math_number', id: 'n', fields: { NUM } });
		for (const NUM of ['', ' ', null, 'abc']) {
			const r = executerProgramme(programme(afficher(champ(NUM))));
			expect(r.erreur, String(NUM)).toEqual({ type: 'programme-illisible' });
		}
		expect(executerProgramme(programme(afficher(champ('1e400')))).erreur?.type).toBe(
			'nombre-trop-grand'
		);
	});

	it('puissance sans résultat : (−8) ^ 0,5 impossible, 0 ^ (−1) division par zéro', () => {
		const p1 = operation('POWER', nombre(-8), nombre(0.5));
		expect(executerProgramme(programme(afficher(p1))).erreur).toEqual({
			type: 'calcul-impossible',
			blocId: p1.id
		});
		const p2 = operation('POWER', nombre(0), nombre(-1));
		expect(executerProgramme(programme(afficher(p2))).erreur).toEqual({
			type: 'division-par-zero',
			blocId: p2.id
		});
	});

	it('nombre devenu infini : erreur', () => {
		const r = executerProgramme(programme(afficher(operation('POWER', nombre(10), nombre(400)))));
		expect(r).toMatchObject({ ok: false, erreur: { type: 'nombre-trop-grand' } });
	});
});

describe('executerProgramme — erreurs, avec le bloc fautif', () => {
	it('division par zéro', () => {
		const div = operation('DIVIDE', nombre(1), nombre(0));
		const r = executerProgramme(programme(afficher(div)));
		expect(r).toMatchObject({ ok: false, erreur: { type: 'division-par-zero', blocId: div.id } });
	});

	it('variable utilisée avant d’avoir une valeur, avec son nom', () => {
		const get = lire('vx');
		const r = executerProgramme(programme(afficher(get)));
		expect(r.erreur).toEqual({ type: 'variable-sans-valeur', nom: 'x', blocId: get.id });
		expect(messageErreurProgramme(r.erreur!)).toMatch(/« x »/);
	});

	it('« ajouter à » une variable sans valeur', () => {
		const r = executerProgramme(programme(augmenter('vx', nombre(1))));
		expect(r.erreur).toMatchObject({ type: 'variable-sans-valeur', nom: 'x' });
	});

	it('élément hors de la liste (0, 4 sur 3, 1,5)', () => {
		for (const rang of [0, 4]) {
			const el = element(nombre(rang), creerListe(nombre(1), nombre(2), nombre(3)));
			const r = executerProgramme(programme(afficher(el)));
			expect(r.erreur).toEqual({ type: 'hors-liste', rang, longueur: 3, blocId: el.id });
		}
		const el = element(nombre(1.5), creerListe(nombre(1)));
		const r = executerProgramme(programme(afficher(el)));
		expect(r.erreur).toMatchObject({ type: 'entier-attendu', blocId: el.id });
	});

	it('texte + nombre : refusé, avec un conseil', () => {
		const plus = operation('ADD', texte('bonjour'), nombre(3));
		const r = executerProgramme(programme(afficher(plus)));
		expect(r.erreur).toMatchObject({
			type: 'type',
			blocId: plus.id,
			attendu: 'nombre',
			recu: 'texte'
		});
		expect(messageErreurProgramme(r.erreur!)).toMatch(/joindre/);
	});

	it('un nombre à la place d’une condition', () => {
		const test = si([[nombre(1), [afficher(texte('a'))]]]);
		const r = executerProgramme(programme(test));
		expect(r.erreur).toMatchObject({ type: 'type', attendu: 'condition', recu: 'nombre' });
	});

	it('entrée vide : afficher, opération, condition du si, morceau de « joindre »', () => {
		const vides = [
			afficher(),
			afficher(operation('ADD', nombre(1))),
			si([[undefined, [afficher(texte('a'))]]]),
			afficher(joindre(texte('a'), undefined)),
			afficher(creerListe(nombre(1), undefined)),
			mettre('vx')
		];
		for (const b of vides) {
			const r = executerProgramme(programme(b));
			expect(r.erreur?.type, JSON.stringify(b)).toBe('entree-vide');
			expect(r.erreur && 'blocId' in r.erreur && r.erreur.blocId).toBeTruthy();
		}
	});

	it('« sinon si » sans condition : entrée vide', () => {
		const test = si([
			[booleen(false), [afficher(texte('a'))]],
			[undefined, [afficher(texte('b'))]]
		]);
		expect(executerProgramme(programme(test)).erreur?.type).toBe('entree-vide');
	});

	it('pour avec un pas de 0 : refusé', () => {
		const p = pour('vi', nombre(1), nombre(3), nombre(0), [afficher(lire('vi'))]);
		expect(executerProgramme(programme(p)).erreur).toEqual({ type: 'pas-nul', blocId: p.id });
	});

	it('répéter 2,5 fois : refusé', () => {
		const r = executerProgramme(programme(repeter(nombre(2.5), [])));
		expect(r.erreur).toMatchObject({ type: 'entier-attendu', valeur: 2.5 });
	});

	it('bloc inconnu : refusé avant de rien exécuter', () => {
		const inconnu = bloc('controls_flow_statements');
		const r = executerProgramme(programme(afficher(texte('a')), inconnu));
		expect(r).toMatchObject({
			ok: false,
			erreur: { type: 'bloc-inconnu', typeBloc: 'controls_flow_statements', blocId: inconnu.id }
		});
		expect(sorties(r)).toEqual([]);
	});

	it('bloc inconnu caché dans une entrée', () => {
		const r = executerProgramme(programme(afficher(bloc('math_trig'))));
		expect(r.erreur).toMatchObject({ type: 'bloc-inconnu', typeBloc: 'math_trig' });
	});

	it('état illisible', () => {
		expect(executerProgramme(null).erreur).toEqual({ type: 'programme-illisible' });
		expect(executerProgramme({ blocks: { blocks: 3 } }).erreur).toEqual({
			type: 'programme-illisible'
		});
	});

	it('variable inconnue de l’état : illisible', () => {
		expect(executerProgramme(programme(afficher(lire('absente')))).erreur).toEqual({
			type: 'programme-illisible'
		});
	});

	it('tortue : un texte à la place d’une distance', () => {
		const r = executerProgramme(programme(avancer(texte('loin'))));
		expect(r.erreur).toMatchObject({ type: 'type', attendu: 'nombre', recu: 'texte' });
	});

	it('tortue partie trop loin', () => {
		const r = executerProgramme(programme(avancer(nombre(1e7))));
		expect(r.erreur).toEqual({ type: 'trop-loin' });
	});

	it('chaque erreur a un message en français', () => {
		const erreurs = [
			{ type: 'trop-long' },
			{ type: 'nombre-trop-grand' },
			{ type: 'calcul-impossible', blocId: 'a' },
			{ type: 'trop-loin' },
			{ type: 'programme-illisible' },
			{ type: 'trop-de-variables' },
			{ type: 'division-par-zero', blocId: 'a' },
			{ type: 'entree-vide', blocId: 'a' },
			{ type: 'pas-nul', blocId: 'a' },
			{ type: 'liste-trop-grande', blocId: 'a' },
			{ type: 'texte-trop-long', blocId: 'a' },
			{ type: 'hors-liste', rang: 4, longueur: 3, blocId: 'a' },
			{ type: 'entier-attendu', valeur: 2.5, blocId: 'a' },
			{ type: 'bloc-inconnu', typeBloc: 'x', blocId: 'a' },
			{ type: 'type', attendu: 'liste', recu: 'nombre', typeBloc: 'liste_element', blocId: 'a' }
		] as const;
		for (const erreur of erreurs) {
			expect(messageErreurProgramme(erreur).length, erreur.type).toBeGreaterThan(10);
		}
		expect(messageErreurProgramme({ type: 'hors-liste', rang: 4, longueur: 3, blocId: 'a' })).toBe(
			'Élément n° 4 : la liste n’a que 3 éléments.'
		);
	});
});
