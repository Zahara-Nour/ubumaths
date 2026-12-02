/**
 * Le moteur reflète l'atelier — Q1 option B, tranchée le 2026-09-16.
 *
 * L'atelier détient les noms ; `WebReplEngine` est un calculateur sans mémoire
 * propre, qu'on remet en accord avant chaque évaluation. Sans ça, `f` défini
 * dans le panneau et `f` défini au clavier sont deux `f` différents — le défaut
 * n° 2 du cadrage, reproduit à l'intérieur de l'atelier.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { calculationContextOf, expressionOf } from '../engine';

describe('le contexte de calcul donne les objets au moteur', () => {
	it('rend une fonction du panneau évaluable au clavier', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2-3x+1' });

		// LE point du lot : l'élève ne redéclare rien pour évaluer ce qu'il a nommé
		expect(engine.execute('f(2)', calculationContextOf(atelier.memory)).output).toBe('-1');
	});

	it('rend une valeur du panneau utilisable dans un calcul', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'value', name: 'a', definition: '3' });

		expect(engine.execute('a + 1', calculationContextOf(atelier.memory)).output).toBe('4');
	});

	it('suit la définition quand elle change', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2' });
		expect(engine.execute('f(2)', calculationContextOf(atelier.memory)).output).toBe('4');

		atelier.update('f', 'x^3');

		expect(engine.execute('f(2)', calculationContextOf(atelier.memory)).output).toBe('8');
	});

	it('oublie un objet supprimé', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'value', name: 'a', definition: '3' });
		expect(engine.execute('a + 1', calculationContextOf(atelier.memory)).output).toBe('4');

		atelier.remove('a');

		// `a` ne doit plus valoir 3 : un nom supprimé qui continue de répondre est
		// pire qu'une erreur, l'élève croit avoir effacé
		expect(engine.execute('a + 1', calculationContextOf(atelier.memory)).output).not.toBe('4');
	});

	// Un objet qui ne peut rien produire ne doit pas entrer dans le moteur : le
	// panneau porte déjà le message en français, et c'est là que l'élève doit le
	// lire.
	//
	// ⚠️ Asserter que `f(2)` échoue ne prouve RIEN ici : mesuré le 2026-09-16,
	// un objet en attente poussé de force échoue aussi, mais sur « Evaluation
	// error: Cannot evaluate: free variables: a ». Ce qui distingue les deux cas,
	// c'est que le moteur ne connaisse pas le nom du tout.
	it('ne pousse pas un objet en erreur', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^^2' });

		expect(Object.keys(calculationContextOf(atelier.memory).functions)).not.toContain('f');
	});

	it('ne pousse pas un objet en attente d’un nom inconnu', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'a*x' });
		expect(atelier.get('f')?.status).toBe('pending');

		expect(Object.keys(calculationContextOf(atelier.memory).functions)).not.toContain('f');
	});

	it('ne pousse pas une valeur en attente', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'b', definition: 'c + 1' });

		expect([...calculationContextOf(atelier.memory).values.keys()]).not.toContain('b');
	});

	// Refabriqué seulement quand la mémoire change : chaque ligne le demande
	it('rend le même contexte tant que rien ne change, un autre ensuite', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2' });

		const first = calculationContextOf(atelier.memory);
		expect(calculationContextOf(atelier.memory)).toBe(first);
		expect(engine.execute('f(3)', first).output).toBe('9');

		atelier.create({ kind: 'value', name: 'a', definition: '2' });
		expect(calculationContextOf(atelier.memory)).not.toBe(first);
	});
});

/**
 * §6 bis — mesuré le 2026-09-16, et c'est le défaut le plus dangereux du lot.
 *
 * `.variations f(x)` rend « Derivee : f'(x) = f'(x) », « Points critiques :
 * aucun » : un tableau de variations d'apparence normale, sans erreur, qui ne
 * dit rien de la fonction. Avec l'expression substituée, le même appel trouve
 * le point critique x = 3/2.
 */
describe('substitution avant d’appeler une commande', () => {
	it('rend l’expression, pas le nom', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2-3x+1' });

		const result = expressionOf(atelier.memory, 'f');

		expect(result.ok).toBe(true);
		expect(result.ok && result.expression).toBe('x^2-3x+1');
	});

	it('substitue récursivement un objet qui en cite un autre', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'g', definition: 'x^2' });
		atelier.create({ kind: 'function', name: 'f', definition: 'g(x) + 1' });

		const result = expressionOf(atelier.memory, 'f');

		// Sans la récursion, `g(x)` repart au défaut du §6 bis un étage plus bas
		expect(result.ok).toBe(true);
		expect(result.ok && result.expression).not.toContain('g(');
	});

	it('substitue aussi une valeur citée', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'a', definition: '3' });
		atelier.create({ kind: 'function', name: 'f', definition: 'a*x' });

		const result = expressionOf(atelier.memory, 'f');

		expect(result.ok).toBe(true);
		expect(result.ok && result.expression).not.toMatch(/\ba\b/);
	});

	it('refuse un objet en attente, plutôt que de lancer une commande sur du vide', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'g(x) + 1' });

		const result = expressionOf(atelier.memory, 'f');

		expect(result.ok).toBe(false);
		// Le message est celui du panneau, pas un second message qui divergerait
		expect(result.ok === false && result.message).toMatch(/g/);
	});

	// ⚠️ `zzz(x)` NE nomme PAS une fonction `zzz`. Jusqu’au correctif des noms de fonction, il se lisait
	// `z·z·z(x)` en silence (l'atelier attendait `z`) ; trois lettres collées à
	// `(` sont désormais refusées : « Fonction inconnue : zzz » (`a*b*c*(…)`
	// pour un produit voulu).
	it('refuse une suite de lettres collée à « ( », sans la traiter comme un seul nom', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'zzz(x) + 1' });

		expect(atelier.get('f')?.status).toBe('error');
		expect(expressionOf(atelier.memory, 'f').ok).toBe(false);
	});

	it('refuse un objet en erreur', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^^2' });

		expect(expressionOf(atelier.memory, 'f').ok).toBe(false);
	});

	it('nomme une définition circulaire sans boucler', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x' });
		atelier.create({ kind: 'function', name: 'g', definition: 'f(x) + 1' });
		atelier.update('f', 'g(x) - 1');

		const result = expressionOf(atelier.memory, 'f');

		expect(result.ok).toBe(false);
	});

	it('refuse un nom que l’atelier ne connaît pas', () => {
		const atelier = new Atelier();

		expect(expressionOf(atelier.memory, 'f').ok).toBe(false);
	});
});

/**
 * Le même appel, avec le nom puis avec l'expression, sur le moteur réel : le
 * registre déplie lui-même une fonction de la session.
 */
describe('le nom et la formule, sur le moteur réel', () => {
	it('donnent le même tableau de variations', () => {
		const atelier = new Atelier();
		const engine = new WebReplEngine();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2-3x+1' });
		const cite = engine.execute('.variations f(x)', calculationContextOf(atelier.memory)).output;
		const result = expressionOf(atelier.memory, 'f');
		const substitue = engine.execute(`.variations ${result.ok ? result.expression : ''}`).output;

		// Citer le nom : le moteur ne savait pas dériver `f(x)` et disait « Points
		// critiques : non déterminés ». Depuis que le registre lit lui-même les
		// fonctions de la session (registre-reference, 2026-11-30), il répond
		// comme sur la formule
		expect(cite).toContain('3/2');
		expect(cite).not.toContain('non déterminés');
		// Substituer : le point critique apparaît
		expect(substitue).toContain('3/2');
	});
});
