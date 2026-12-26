/**
 * « Demander un nombre » (journal `blockly-suites`, phase 0 validée le 2026-12-10, Q4 A) : la page
 * « Blocs » seulement, par rejeu. Le moteur s'arrête à la première question sans réponse ; relancé
 * avec les réponses déjà données, il refait le même chemin (même hasard, fourni par l'appelant).
 */

import { describe, expect, it } from 'vitest';

import {
	BLOCS_PROGRAMME,
	executerProgramme,
	messageErreurProgramme,
	QUESTIONS_MAX
} from '../interpreteur';
import { createRandomSource } from '#lib/utils/random.ts';
import { lireNombreEcrit } from '../../nombres';

// Blocs sérialisés comme les rend `Blockly.serialization.workspaces.save` (Blockly 13).

type Bloc = Record<string, unknown>;

let prochainId = 0;

function bloc(type: string, reste: Bloc = {}): Bloc {
	prochainId++;
	return { type, id: `d${prochainId}`, ...reste };
}

function nombre(n: number): Bloc {
	return bloc('math_number', { fields: { NUM: n } });
}

function texte(t: string): Bloc {
	return bloc('text', { fields: { TEXT: t } });
}

function entree(valeur: Bloc | undefined) {
	if (valeur === undefined) return undefined;
	return valeur.type === 'math_number' || valeur.type === 'text'
		? { shadow: valeur }
		: { block: valeur };
}

function entrees(liste: Record<string, Bloc | undefined>) {
	const rendu: Record<string, unknown> = {};
	for (const [nom, valeur] of Object.entries(liste)) {
		const e = entree(valeur);
		if (e) rendu[nom] = e;
	}
	return rendu;
}

function enchainer(blocs: Bloc[]): Bloc {
	for (let i = blocs.length - 2; i >= 0; i--) blocs[i].next = { block: blocs[i + 1] };
	return blocs[0];
}

const VARIABLES = [
	{ name: 'a', id: 'va' },
	{ name: 'b', id: 'vb' },
	{ name: 'i', id: 'vi' }
];

function espace(...piles: Bloc[]) {
	piles.forEach((pile, k) => (pile.y = 100 * (k + 1)));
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

function demander(question?: Bloc): Bloc {
	return bloc('demander_nombre', { inputs: entrees({ QUESTION: question }) });
}

function somme(a: Bloc, b: Bloc): Bloc {
	return bloc('math_arithmetic', { fields: { OP: 'ADD' }, inputs: entrees({ A: a, B: b }) });
}

// =============================================================================
// Tests
// =============================================================================

describe('demander un nombre : nominal', () => {
	const programme = () =>
		espace(
			enchainer([
				afficher(texte('Bonjour')),
				mettre('va', demander(texte('a ?'))),
				mettre('vb', demander(texte('b ?'))),
				afficher(somme(lire('va'), lire('vb')))
			])
		);

	it('le bloc est connu du moteur', () => {
		expect(BLOCS_PROGRAMME.has('demander_nombre')).toBe(true);
	});

	it('sans réponse : s’arrête à la première question, ce qui précède est affiché', () => {
		const p = programme();
		const r = executerProgramme(p, { demander: true });
		expect(r.ok).toBe(false);
		expect(r.erreur).toMatchObject({ type: 'question', question: 'a ?' });
		expect(r.sorties).toEqual(['Bonjour']);
	});

	it('une réponse : s’arrête à la deuxième ; l’échange reste dans la console', () => {
		const r = executerProgramme(programme(), { demander: true, reponses: [3] });
		expect(r.erreur).toMatchObject({ type: 'question', question: 'b ?' });
		expect(r.sorties).toEqual(['Bonjour', 'a ? 3']);
	});

	it('toutes les réponses : le programme va au bout', () => {
		const r = executerProgramme(programme(), { demander: true, reponses: [3, 4.5] });
		expect(r).toMatchObject({ ok: true, sorties: ['Bonjour', 'a ? 3', 'b ? 4,5', '7,5'] });
	});

	it('question vide ou absente : la réponse seule dans la console', () => {
		const r = executerProgramme(espace(afficher(demander())), {
			demander: true,
			reponses: [2]
		});
		expect(r).toMatchObject({ ok: true, sorties: ['2', '2'] });
	});

	it('la question peut être calculée (« joindre ») ; un nombre s’écrit à la française', () => {
		const question = bloc('text_join', {
			extraState: { itemCount: 2 },
			inputs: entrees({ ADD0: texte('note n° '), ADD1: nombre(1.5) })
		});
		const r = executerProgramme(espace(afficher(demander(question))), { demander: true });
		expect(r.erreur).toMatchObject({ type: 'question', question: 'note n° 1,5' });
	});

	it('le bloc fautif de la question est désigné (surligné par la page)', () => {
		const q = demander(texte('a ?'));
		const r = executerProgramme(espace(mettre('va', q)), { demander: true });
		expect(r.erreur).toMatchObject({ type: 'question', blocId: q.id });
	});

	it('le message d’une question est la question elle-même', () => {
		expect(messageErreurProgramme({ type: 'question', question: 'a ?', blocId: 'x' })).toBe('a ?');
	});
});

describe('demander un nombre : rejeu', () => {
	it('même hasard à chaque relance : le tirage d’avant la question ne change pas', () => {
		const de = bloc('math_random_int', { inputs: entrees({ FROM: nombre(1), TO: nombre(1000) }) });
		const p = espace(enchainer([mettre('va', de), afficher(lire('va')), mettre('vb', demander())]));
		const graine = 42;
		const premier = executerProgramme(p, { demander: true, alea: createRandomSource(graine) });
		const second = executerProgramme(p, {
			demander: true,
			reponses: [1],
			alea: createRandomSource(graine)
		});
		expect(second.ok).toBe(true);
		expect(second.sorties[0]).toBe(premier.sorties[0]);
	});

	it('question dans une boucle : une réponse par tour', () => {
		const boucle = bloc('controls_for', {
			fields: { VAR: { id: 'vi' } },
			inputs: {
				...entrees({ FROM: nombre(1), TO: nombre(3), BY: nombre(1) }),
				DO: { block: afficher(demander(texte('?'))) }
			}
		});
		const r = executerProgramme(espace(boucle), { demander: true, reponses: [10, 20, 30] });
		expect(r).toMatchObject({ ok: true, sorties: ['? 10', '10', '? 20', '20', '? 30', '30'] });
	});
});

describe('demander un nombre : limites et erreurs', () => {
	it(`au-delà de ${QUESTIONS_MAX} questions dans une exécution : arrêt`, () => {
		const boucle = bloc('controls_whileUntil', {
			fields: { MODE: 'WHILE' },
			inputs: {
				BOOL: { block: bloc('logic_boolean', { fields: { BOOL: 'TRUE' } }) },
				DO: { block: mettre('va', demander()) }
			}
		});
		const reponses = Array.from({ length: QUESTIONS_MAX }, (_, k) => k);
		const r = executerProgramme(espace(boucle), { demander: true, reponses });
		expect(r.erreur).toEqual({ type: 'trop-de-questions' });
		expect(messageErreurProgramme({ type: 'trop-de-questions' })).toBe(
			`Plus de ${QUESTIONS_MAX} questions : le programme a été arrêté.`
		);
	});

	it('hors de la page « Blocs » (exercices) : refusé avant toute exécution', () => {
		const q = demander();
		const r = executerProgramme(espace(enchainer([afficher(texte('avant')), mettre('va', q)])));
		expect(r).toMatchObject({
			ok: false,
			erreur: { type: 'bloc-non-permis', blocId: q.id },
			sorties: []
		});
		expect(messageErreurProgramme({ type: 'bloc-non-permis', blocId: 'x' })).toBe(
			'Ce bloc n’est pas permis ici.'
		);
	});

	it('hors de la page : refusé même désactivé ou jamais exécuté', () => {
		const q = demander();
		q.enabled = false;
		const r = executerProgramme(espace(enchainer([afficher(texte('a')), mettre('va', q)])));
		expect(r.erreur).toMatchObject({ type: 'bloc-non-permis' });
	});

	it('la réponse est un nombre : elle se calcule', () => {
		const r = executerProgramme(espace(afficher(somme(demander(texte('n ?')), nombre(1)))), {
			demander: true,
			reponses: [4]
		});
		expect(r).toMatchObject({ ok: true, sorties: ['n ? 4', '5'] });
	});
});

describe('réponse écrite par l’élève', () => {
	it.each([
		['3', 3],
		[' -2 ', -2],
		['−2', -2],
		['3,5', 3.5],
		['0.25', 0.25],
		[',5', 0.5],
		['1 000', 1000],
		['1\u00a0000', 1000],
		['1\u202f000,5', 1000.5]
	])('« %s » se lit %s', (brut, attendu) => {
		expect(lireNombreEcrit(brut)).toBe(attendu);
	});

	it.each(['', 'abc', '3 a', '1e3', '2,5,1', '-', '9'.repeat(400)])('« %s » est refusé', (brut) => {
		expect(lireNombreEcrit(brut)).toBeNull();
	});
});
