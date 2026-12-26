import { describe, expect, it } from 'vitest';

import { BLOCS_PROGRAMME, executerProgramme } from '../../programme/interpreteur';
import { configurationSchema, NOMS_DES_BLOCS, type ConfigurationExercice } from '../configuration';
import {
	CARACTERES_LIGNE_MONTREE_MAX,
	exigencesManquantes,
	figesIntacts,
	MESSAGE_FIGES,
	memesAffichages,
	problemesDeLaSolution,
	verifierExercice,
	LIGNES_MONTREES_MAX,
	type ExerciceAVerifier
} from '../verification';

// Blocs sérialisés comme les rend `Blockly.serialization.workspaces.save`.

type Bloc = Record<string, unknown>;

let prochainId = 0;

function bloc(type: string, reste: Bloc = {}): Bloc {
	prochainId++;
	return { type, id: `b${prochainId}`, ...reste };
}

function nombre(n: number): Bloc {
	return bloc('math_number', { fields: { NUM: n } });
}

function lire(id: string): Bloc {
	return bloc('variables_get', { fields: { VAR: { id } } });
}

function afficher(valeur: Bloc): Bloc {
	return bloc('text_print', { inputs: { TEXT: { block: valeur } } });
}

function fois(a: Bloc, b: Bloc): Bloc {
	return bloc('math_arithmetic', {
		fields: { OP: 'MULTIPLY' },
		inputs: { A: { block: a }, B: { block: b } }
	});
}

function enchainer(blocs: Bloc[]): Bloc | undefined {
	for (let i = blocs.length - 2; i >= 0; i--) blocs[i].next = { block: blocs[i + 1] };
	return blocs[0];
}

function pour(id: string, de: Bloc, a: Bloc, corps: Bloc[]): Bloc {
	const premier = enchainer(corps);
	return bloc('controls_for', {
		fields: { VAR: { id } },
		inputs: {
			FROM: { shadow: de },
			TO: { block: a },
			BY: { shadow: nombre(1) },
			...(premier && { DO: { block: premier } })
		}
	});
}

function hasard(): Bloc {
	return bloc('math_random_int', {
		inputs: { FROM: { shadow: nombre(1) }, TO: { shadow: nombre(6) } }
	});
}

function avancer(n: number): Bloc {
	return bloc('tortue_avancer', { inputs: { VALEUR: { shadow: nombre(n) } } });
}

const VARIABLES = [
	{ name: 'n', id: 'vn' },
	{ name: 'i', id: 'vi' }
];

function programme(...blocs: Bloc[]) {
	const pile = enchainer(blocs);
	return { blocks: { languageVersion: 0, blocks: pile ? [pile] : [] }, variables: VARIABLES };
}

/** Fige un bloc comme le formulaire du prof (les trois drapeaux de Blockly). */
function fige(b: Bloc): Bloc {
	return { ...b, deletable: false, movable: false, editable: false };
}

/** Carrés de 1 à n, un par ligne. */
function carres() {
	return programme(pour('vi', nombre(1), lire('vn'), [afficher(fois(lire('vi'), lire('vi')))]));
}

/** Copie JSON (un programme d'élève est un objet neuf reçu par le réseau). */
function copie<T>(valeur: T): T {
	return JSON.parse(JSON.stringify(valeur)) as T;
}

const SANS_EXIGENCE = {
	boucle: false,
	condition: false,
	fonction: false,
	blocsMax: null,
	blocsInterdits: []
};

function exercice(configuration: Partial<ConfigurationExercice> = {}): ExerciceAVerifier {
	return {
		configuration: {
			mode: 'solution',
			cas: [
				{ valeurs: { n: 4 }, cache: false },
				{ valeurs: { n: 10 }, cache: true }
			],
			exigences: SANS_EXIGENCE,
			...configuration
		},
		depart: programme(),
		solution: carres()
	};
}

// =============================================================================

describe('valeurs de départ', () => {
	it('donnent leur valeur aux variables nommées, avant le programme', () => {
		const r = executerProgramme(programme(afficher(lire('vn'))), { valeursDeDepart: { n: 7 } });
		expect(r.sorties).toEqual(['7']);
	});

	it('un nom absent du programme est ignoré ; « constructor » ne lit pas le prototype', () => {
		const r = executerProgramme(
			{
				...programme(afficher(lire('vc'))),
				variables: [{ name: 'constructor', id: 'vc' }]
			},
			{ valeursDeDepart: { absent: 1 } }
		);
		expect(r.ok).toBe(false);
		expect(r.erreur?.type).toBe('variable-sans-valeur');
	});

	it('une liste de départ est copiée : le programme ne change pas celle de l’appelant', () => {
		const depart = [1, 2];
		const ajouter = bloc('liste_ajouter', {
			inputs: { ELEMENT: { shadow: nombre(3) }, LISTE: { block: lire('vn') } }
		});
		executerProgramme(programme(ajouter), { valeursDeDepart: { n: depart } });
		expect(depart).toEqual([1, 2]);
	});
});

describe('comparaison des affichages', () => {
	it('espaces de fin et lignes vides de la fin ignorés', () => {
		expect(memesAffichages(['1  ', '4', ''], ['1', '4'])).toBe(true);
	});

	it('nombres égaux écrits autrement', () => {
		expect(memesAffichages(['4.0', '2,5', '−1'], ['4', '2,5', '-1'])).toBe(true);
	});

	it('majuscules comptées, ordre compté, ligne en trop', () => {
		expect(memesAffichages(['Bonjour'], ['bonjour'])).toBe(false);
		expect(memesAffichages(['1', '4'], ['4', '1'])).toBe(false);
		expect(memesAffichages(['1'], ['1', '4'])).toBe(false);
	});
});

describe('verifierExercice — mode solution', () => {
	it('nominal : le programme de l’élève fait comme la solution', () => {
		const verdict = verifierExercice(exercice(), copie(carres()));
		expect(verdict.reussi).toBe(true);
		expect(verdict.etape).toBe('cas');
	});

	it('cas visible : valeurs, attendu, obtenu ; cas caché : verdict seul', () => {
		// Carrés jusqu’à 4 seulement : juste pour n = 4, faux pour n = 10
		const eleve = programme(
			pour('vi', nombre(1), nombre(4), [afficher(fois(lire('vi'), lire('vi')))])
		);
		const verdict = verifierExercice(exercice(), eleve);
		expect(verdict).toMatchObject({ reussi: false, etape: 'cas' });
		if (verdict.etape !== 'cas') return;
		expect(verdict.cas[0]).toEqual({
			reussi: true,
			cache: false,
			valeurs: { n: 4 },
			attendu: ['1', '4', '9', '16'],
			obtenu: ['1', '4', '9', '16']
		});
		expect(verdict.cas[1]).toEqual({ reussi: false, cache: true });
	});

	it('ce qui est montré est coupé (50 lignes, 200 caractères), la comparaison porte sur tout', () => {
		const eleve = programme(
			pour('vi', nombre(1), nombre(300), [afficher(fois(lire('vi'), lire('vi')))]),
			afficher(bloc('text', { fields: { TEXT: 'x'.repeat(500) } }))
		);
		const verdict = verifierExercice(exercice(), eleve);
		if (verdict.etape !== 'cas') throw new Error('verdict des cas attendu');
		const visible = verdict.cas[0];
		expect(visible.reussi).toBe(false);
		expect(visible.obtenu).toHaveLength(LIGNES_MONTREES_MAX);
		expect(visible.obtenu?.[0]).toBe('1');
		expect(visible.affichagesCoupes).toBe(true);
		expect(verdict.cas[1]).toEqual({ reussi: false, cache: true });

		const longue = verifierExercice(
			exercice(),
			programme(afficher(bloc('text', { fields: { TEXT: 'x'.repeat(500) } })))
		);
		if (longue.etape !== 'cas') throw new Error('verdict des cas attendu');
		expect(longue.cas[0].obtenu?.[0]).toHaveLength(CARACTERES_LIGNE_MONTREE_MAX + 1);
		expect(longue.cas[0].affichagesCoupes).toBe(true);
	});

	it('erreur pendant un cas : message ; bloc surligné seulement si le cas est visible', () => {
		// Lit i avant de lui donner une valeur
		const eleve = programme(afficher(lire('vi')));
		const verdict = verifierExercice(exercice(), eleve);
		if (verdict.etape !== 'cas') throw new Error(verdict.etape);
		expect(verdict.cas[0].message).toMatch(/« i » n’a pas encore de valeur/);
		expect(verdict.cas[0].blocId).toBeDefined();
		expect(verdict.cas[1]).toEqual({
			reussi: false,
			cache: true,
			message: verdict.cas[0].message
		});
	});

	it('hasard : les mêmes tirages pour la solution et pour l’élève', () => {
		const solution = programme(afficher(hasard()), afficher(hasard()));
		const verdict = verifierExercice(
			{ ...exercice(), solution },
			copie(programme(afficher(hasard()), afficher(hasard())))
		);
		expect(verdict.reussi).toBe(true);
	});

	it('dessin : comparé au tracé de la solution', () => {
		const solution = programme(avancer(100));
		const ex = { ...exercice(), solution };
		expect(executerProgramme(solution).segments).toHaveLength(1);
		expect(verifierExercice(ex, programme(avancer(50), avancer(50))).reussi).toBe(true);
		const verdict = verifierExercice(ex, programme(avancer(90)));
		expect(verdict.reussi).toBe(false);
		if (verdict.etape === 'cas') expect(verdict.cas[0].dessinDifferent).toBe(true);
	});

	it('programme vide ou bloc inconnu : un seul message, avant les cas', () => {
		expect(verifierExercice(exercice(), programme())).toMatchObject({
			reussi: false,
			etape: 'programme'
		});
		const inconnu = verifierExercice(exercice(), programme(bloc('controls_flow_statements')));
		expect(inconnu).toMatchObject({ reussi: false, etape: 'programme' });
	});

	it('« demander un nombre » (état forgé) : refusé, un seul message, avant les cas', () => {
		const forge = programme(afficher(bloc('demander_nombre')));
		expect(verifierExercice(exercice(), forge)).toEqual({
			reussi: false,
			etape: 'programme',
			message: 'Ce bloc n’est pas permis ici.'
		});
	});

	it('programme sans fin : arrêté, le cas échoue', () => {
		const boucle = bloc('controls_whileUntil', {
			fields: { MODE: 'WHILE' },
			inputs: { BOOL: { block: bloc('logic_boolean', { fields: { BOOL: 'TRUE' } }) } }
		});
		const verdict = verifierExercice(exercice(), programme(boucle));
		if (verdict.etape !== 'cas') throw new Error(verdict.etape);
		expect(verdict.cas[0].message).toMatch(/Programme trop long/);
	});
});

describe('verifierExercice — mode affichages', () => {
	const ex = exercice({
		mode: 'affichages',
		cas: [{ valeurs: { n: 3 }, cache: false, affichages: ['1', '4', '9'] }]
	});

	it('compare aux lignes tapées par le prof', () => {
		expect(verifierExercice(ex, carres()).reussi).toBe(true);
	});

	it('cas visible : attendu = lignes du prof', () => {
		const verdict = verifierExercice(ex, programme(afficher(nombre(1))));
		if (verdict.etape !== 'cas') throw new Error(verdict.etape);
		expect(verdict.cas[0]).toMatchObject({
			reussi: false,
			attendu: ['1', '4', '9'],
			obtenu: ['1']
		});
	});
});

describe('exigences de structure', () => {
	it('boucle, condition, nombre de blocs, bloc interdit : un message par exigence', () => {
		const messages = exigencesManquantes(
			{
				boucle: true,
				condition: true,
				fonction: false,
				blocsMax: 1,
				blocsInterdits: ['text_print']
			},
			programme(afficher(nombre(1)), afficher(nombre(2)))
		);
		expect(messages).toEqual([
			'Ton programme doit utiliser une boucle (« répéter » ou « pour »).',
			'Ton programme doit utiliser une condition (« si »).',
			'Ton programme utilise 4 blocs ; il en faut au plus 1.',
			'Le bloc « afficher » est interdit dans cet exercice.'
		]);
	});

	it('les ombres (nombres par défaut) ne comptent pas ; un bloc désactivé non plus', () => {
		// Le nombre posé dans le bloc désactivé ne compte pas non plus
		const desactive = { ...afficher(nombre(2)), enabled: false };
		const messages = exigencesManquantes(
			{ boucle: true, condition: false, fonction: false, blocsMax: 3, blocsInterdits: [] },
			programme(carres().blocks.blocks[0] as Bloc, desactive)
		);
		// pour (1) + lire n (1) + afficher (1) + fois (1) + lire i ×2 (2) = 6 > 3
		expect(messages).toEqual(['Ton programme utilise 6 blocs ; il en faut au plus 3.']);
	});

	it('fonction : il faut en définir une ET s’en servir', () => {
		const exigences = { ...SANS_EXIGENCE, fonction: true };
		const message = 'Ton programme doit définir une fonction et s’en servir.';
		const definition = bloc('procedures_defnoreturn', {
			fields: { NAME: 'dire' },
			inputs: { STACK: { block: afficher(nombre(1)) } }
		});
		const appel = bloc('procedures_callnoreturn', { extraState: { name: 'dire' } });
		expect(exigencesManquantes(exigences, programme(afficher(nombre(1))))).toEqual([message]);
		// Définie, jamais appelée
		expect(
			exigencesManquantes(exigences, {
				blocks: { languageVersion: 0, blocks: [definition] },
				variables: []
			})
		).toEqual([message]);
		expect(
			exigencesManquantes(exigences, {
				blocks: { languageVersion: 0, blocks: [definition, { ...appel, y: 200 }] },
				variables: []
			})
		).toEqual([]);
	});

	it('un exercice écrit avant les fonctions (sans « fonction ») se lit : exigence fausse', () => {
		const lue = configurationSchema.parse({
			mode: 'solution',
			cas: [{ valeurs: {}, cache: false }],
			exigences: { boucle: false, condition: false, blocsMax: null, blocsInterdits: [] }
		});
		expect(lue.exigences.fonction).toBe(false);
	});

	it('vérifiées avant les cas', () => {
		const verdict = verifierExercice(
			exercice({ exigences: { ...SANS_EXIGENCE, condition: true } }),
			carres()
		);
		expect(verdict).toMatchObject({ reussi: false, etape: 'exigences' });
	});
});

describe('blocs figés', () => {
	function depart() {
		// « pour i de 1 à n » figé, corps à compléter
		return programme(fige(pour('vi', nombre(1), lire('vn'), [])));
	}

	it('complété dans ses entrées libres : intact', () => {
		const d = depart();
		const eleve = copie(d);
		const boucle = eleve.blocks.blocks[0] as Bloc;
		boucle.inputs = {
			...(boucle.inputs as Bloc),
			DO: { block: afficher(fois(lire('vi'), lire('vi'))) }
		};
		expect(figesIntacts(d, eleve)).toBe(true);
		expect(verifierExercice({ ...exercice(), depart: d }, eleve).reussi).toBe(true);
	});

	it('posé dans un bloc désactivé : refusé', () => {
		// Le figé est dans le corps de la boucle ; désactiver la boucle le désactive
		const d = programme(pour('vi', nombre(1), lire('vn'), [fige(afficher(nombre(1)))]));
		const eleve = copie(d);
		(eleve.blocks.blocks[0] as Bloc).enabled = false;
		expect(figesIntacts(d, eleve)).toBe(false);
		// Le bloc suivant d'un bloc désactivé, lui, reste actif
		const suite = programme(afficher(nombre(0)), fige(afficher(nombre(1))));
		const eleveSuite = copie(suite);
		(eleveSuite.blocks.blocks[0] as Bloc).enabled = false;
		expect(figesIntacts(suite, eleveSuite)).toBe(true);
	});

	it('supprimé, changé de type, champ changé ou désactivé : refusé avec le message', () => {
		const d = depart();
		expect(figesIntacts(d, programme())).toBe(false);

		const autreVariable = copie(d);
		(autreVariable.blocks.blocks[0] as Bloc).fields = { VAR: { id: 'vn' } };
		expect(figesIntacts(d, autreVariable)).toBe(false);

		const desactive = copie(d);
		(desactive.blocks.blocks[0] as Bloc).enabled = false;
		expect(figesIntacts(d, desactive)).toBe(false);

		expect(verifierExercice({ ...exercice(), depart: d }, desactive)).toMatchObject({
			etape: 'figes',
			message: MESSAGE_FIGES
		});
	});

	it('déplacé sous un autre bloc : refusé', () => {
		const d = depart();
		const boucle = copie(d.blocks.blocks[0] as Bloc);
		const eleve = programme(afficher(nombre(0)), boucle);
		expect(figesIntacts(d, eleve)).toBe(false);
	});
});

describe('problemesDeLaSolution', () => {
	it('solution juste : rien', () => {
		expect(problemesDeLaSolution(exercice())).toEqual([]);
	});

	it('solution qui n’affiche ni ne dessine rien : refusée (tout réussirait)', () => {
		const solution = programme(
			bloc('variables_set', {
				fields: { VAR: { id: 'vi' } },
				inputs: { VALUE: { shadow: nombre(1) } }
			})
		);
		expect(problemesDeLaSolution({ ...exercice(), solution })).toEqual([
			'Cas 1 : la solution n’affiche rien et ne dessine rien.',
			'Cas 2 : la solution n’affiche rien et ne dessine rien.'
		]);
	});

	it('solution en erreur, exigence non tenue, affichages qui ne correspondent pas', () => {
		const ex = exercice({
			mode: 'affichages',
			cas: [{ valeurs: { n: 2 }, cache: false, affichages: ['1', '5'] }],
			exigences: { ...SANS_EXIGENCE, condition: true }
		});
		expect(problemesDeLaSolution(ex)).toEqual([
			'Solution : Ton programme doit utiliser une condition (« si »).',
			'Cas 1 : la solution n’affiche pas les lignes attendues.'
		]);
		const enErreur = problemesDeLaSolution({
			...exercice(),
			solution: programme(afficher(lire('vi')))
		});
		expect(enErreur[0]).toMatch(/^Cas 1 : la solution s’arrête sur une erreur/);
	});
});

describe('configurationSchema', () => {
	const base = {
		mode: 'solution',
		cas: [{ valeurs: { n: 4 }, cache: false }],
		exigences: SANS_EXIGENCE
	};

	it('nominal', () => {
		expect(configurationSchema.safeParse(base).success).toBe(true);
	});

	it('refuse : aucun cas, tous cachés, plus de 20 cas, affichages manquants, bloc inconnu', () => {
		const refuse = (c: unknown) => configurationSchema.safeParse(c).success === false;
		expect(refuse({ ...base, cas: [] })).toBe(true);
		expect(refuse({ ...base, cas: [{ valeurs: {}, cache: true }] })).toBe(true);
		expect(refuse({ ...base, cas: Array(21).fill(base.cas[0]) })).toBe(true);
		expect(refuse({ ...base, mode: 'affichages' })).toBe(true);
		expect(
			refuse({
				...base,
				exigences: { ...SANS_EXIGENCE, blocsInterdits: ['controls_flow_statements'] }
			})
		).toBe(true);
	});

	it('refuse une liste de départ imbriquée et plus de 10 variables', () => {
		const refuse = (valeurs: unknown) =>
			!configurationSchema.safeParse({ ...base, cas: [{ valeurs, cache: false }] }).success;
		expect(refuse({ l: [[1]] })).toBe(true);
		expect(refuse(Object.fromEntries(Array.from({ length: 11 }, (_, i) => [`v${i}`, i])))).toBe(
			true
		);
	});
});

describe('NOMS_DES_BLOCS', () => {
	it('chaque bloc du moteur a un nom français, et rien d’autre', () => {
		expect(Object.keys(NOMS_DES_BLOCS).sort()).toEqual([...BLOCS_PROGRAMME].sort());
	});
});

describe('revue de la PR 2a — contournements', () => {
	it('un bloc interdit glissé en ombre reste interdit ; un corps en ombre compte', () => {
		const calculEnOmbre = bloc('text_print', {
			inputs: { TEXT: { shadow: fois(nombre(2), nombre(3)) } }
		});
		expect(executerProgramme(programme(calculEnOmbre)).sorties).toEqual(['6']);
		expect(
			exigencesManquantes(
				{
					boucle: false,
					condition: false,
					fonction: false,
					blocsMax: 1,
					blocsInterdits: ['math_arithmetic']
				},
				programme(calculEnOmbre)
			)
		).toEqual([
			'Ton programme utilise 4 blocs ; il en faut au plus 1.',
			'Le bloc « calcul (+, −, ×, ÷, puissance) » est interdit dans cet exercice.'
		]);
	});

	it('une boucle dans une pile qui commence par une valeur ne compte pas (jamais exécutée)', () => {
		const morte = nombre(1);
		morte.inputs = { X: { block: bloc('controls_repeat', { fields: { TIMES: 2 } }) } };
		const etat = programme(afficher(nombre(1)));
		etat.blocks.blocks.push(morte);
		expect(exigencesManquantes({ ...SANS_EXIGENCE, boucle: true }, etat)).toEqual([
			'Ton programme doit utiliser une boucle (« répéter » ou « pour »).'
		]);
	});

	it('un figé copié sous le même identifiant : refusé', () => {
		const d = programme(fige(afficher(nombre(1))));
		const modifie = copie(d.blocks.blocks[0] as Bloc);
		modifie.inputs = { TEXT: { block: nombre(99) } };
		const eleve = copie(d);
		eleve.blocks.blocks.unshift(modifie);
		expect(figesIntacts(d, eleve)).toBe(false);
	});

	it('un « sinon » ajouté à un « si » figé : refusé', () => {
		const d = programme(fige(bloc('controls_if')));
		const eleve = copie(d);
		(eleve.blocks.blocks[0] as Bloc).extraState = { hasElse: true };
		expect(figesIntacts(d, eleve)).toBe(false);
	});

	it('cas caché : le message d’erreur ne cite pas de nombre calculé', () => {
		// afficher n ÷ 2 en rang de liste : « 2,5 : il faut un entier » trahirait n = 5
		const element = bloc('liste_element', {
			inputs: {
				RANG: {
					block: bloc('math_arithmetic', {
						fields: { OP: 'DIVIDE' },
						inputs: { A: { block: lire('vn') }, B: { shadow: nombre(2) } }
					})
				},
				LISTE: { block: bloc('lists_create_with', { extraState: { itemCount: 0 } }) }
			}
		});
		const ex = exercice({
			cas: [
				{ valeurs: { n: 2 }, cache: false },
				{ valeurs: { n: 5 }, cache: true }
			]
		});
		const verdict = verifierExercice(ex, programme(afficher(element)));
		if (verdict.etape !== 'cas') throw new Error(verdict.etape);
		expect(verdict.cas[1]).toEqual({
			reussi: false,
			cache: true,
			message: 'Il faut ici un nombre entier.'
		});
	});

	it('console coupée au-delà de 1 000 lignes : jamais la même', () => {
		const beaucoup = programme(pour('vi', nombre(1), nombre(1500), [afficher(nombre(1))]));
		const ex = { ...exercice(), solution: copie(beaucoup) };
		expect(problemesDeLaSolution(ex)[0]).toBe('Cas 1 : la solution affiche trop de lignes.');
		expect(verifierExercice(ex, beaucoup).reussi).toBe(false);
	});

	it('budget de pas commun à tous les cas', () => {
		// Chaque cas fait ~ 150 000 pas (un par tour) : seuls les 6 premiers tiennent dans le budget
		const long = programme(pour('vi', nombre(1), nombre(150000), []), afficher(nombre(1)));
		const ex = {
			...exercice({
				cas: Array.from({ length: 20 }, (_, k) => ({ valeurs: { n: k }, cache: false }))
			}),
			solution: programme(afficher(nombre(1)))
		};
		const verdict = verifierExercice(ex, long);
		if (verdict.etape !== 'cas') throw new Error(verdict.etape);
		expect(verdict.cas.filter((c) => c.reussi)).toHaveLength(6);
		expect(verdict.cas[19].message).toMatch(/Programme trop long/);
	});
});
