/**
 * La session de `pnpm math` (registre-reference, étape B) : une mémoire des
 * objets à elle, sans écran. Une ligne → un texte. Les cas suivent la phase 0
 * (B1 à B12, journal du chantier) ; depuis l'étape D, toute ligne passe par la
 * conduite de l'Atelier, et la réponse de l'Atelier fait foi.
 */

import { describe, it, expect } from 'vitest';
import { createSession, runLine, type TerminalSession } from '../session';

/** Jouer des lignes dans une session neuve ; rend les textes, dans l'ordre. */
function play(...lines: string[]): { texts: string[]; session: TerminalSession } {
	const session = createSession();
	return { texts: lines.map((line) => runLine(session, line).text), session };
}

/** Le texte de la dernière ligne jouée. */
function last(...lines: string[]): string {
	return play(...lines).texts.at(-1) ?? '';
}

describe('B1 — définir range dans la mémoire', () => {
	it('une fonction', () => {
		const { texts, session } = play('f(x) = 2x+3');
		expect(texts).toEqual(['f(x) = 2x+3']);
		expect(session.memory.get('f')).toMatchObject({ kind: 'function', status: 'ok' });
	});

	it('une suite explicite', () => {
		const { texts, session } = play('u(n) = 2n+1');
		expect(texts).toEqual(['u(n) = 2n+1']);
		expect(session.memory.get('u')).toMatchObject({ kind: 'sequence', mode: 'explicit' });
	});

	it('`a = 2` crée la valeur a, comme dans l’Atelier (Q-B1)', () => {
		const { texts, session } = play('a = 2');
		expect(texts).toEqual(['a = 2']);
		expect(session.memory.get('a')).toMatchObject({ kind: 'value', status: 'ok' });
	});

	it('une fonction écrite dans sa lettre la garde', () => {
		expect(play('f(t) = t^2', 'f(3)', '.objets').texts).toEqual(['f(t) = t^2', '9', 'f(t) = t^2']);
	});

	it('l’écriture du cours `u_n = …` définit la suite', () => {
		const { texts, session } = play('u_n = 2n+1', 'u(3)');
		expect(texts[1]).toBe('7');
		expect(session.memory.get('u')?.kind).toBe('sequence');
	});
});

describe('B2 — calculer passe par la porte du registre', () => {
	it('une image', () => {
		expect(last('f(x) = 2x+3', 'f(2)')).toBe('7');
	});

	it('une commande en français', () => {
		expect(last('f(x) = 2x+3', '.dériver f')).toContain("f'(x) = 2");
	});

	it('une commande de calcul n’écrit pas ses lignes « LaTeX: », « Custom: », « Hash: »', () => {
		expect(last('f(x) = 2x+3', '.dériver f')).toBe("f'(x) = 2");
		expect(last('.intégrer x^2')).toBe('∫ x^2 dx = {1/3}x^3 + C');
		expect(last('.simplifier 2x+3x')).toBe('Simplified: 5x');
	});

	it('une division écrite « : » reste un calcul', () => {
		expect(last('6 : 3')).toBe('2');
	});

	it('la virgule décimale, à l’aller et au retour', () => {
		expect(last('0,5 + 1')).toBe('1,5');
		expect(last('a = 1,5', 'a + 1')).toBe('2,5');
	});

	it('un terme de suite', () => {
		expect(last('u(n) = 2n+1', 'u(3)')).toBe('7');
	});
});

describe('B3 — les liens vivent', () => {
	it('une valeur redéfinie fait suivre la fonction qui la cite', () => {
		expect(play('a = 2', 'f(x) = a x + 3', 'f(2)', 'a = 5', 'f(2)').texts).toEqual([
			'a = 2',
			'f(x) = a x + 3',
			'7',
			'a = 5',
			'13'
		]);
	});
});

describe('B4 — lister', () => {
	it('une ligne par objet, avec son état', () => {
		expect(last('a = 5', 'f(x) = a x + 3', 'g(x) = b x', '.objets')).toBe(
			[
				'a = 5',
				'f(x) = a x + 3',
				"g(x) = b x — En attente de « b », qui n'est pas encore défini."
			].join('\n')
		);
	});

	it('rien à lister', () => {
		expect(last('.objets')).toBe('Aucun objet.');
	});
});

describe('B5 — supprimer, renommer', () => {
	it('supprimer emporte ce qui en dépendait, et le dit (Q-B3)', () => {
		const { texts, session } = play('a = 2', 'f(x) = a x', 'b = 1', '.supprimer a');
		expect(texts.at(-1)).toBe('« a » supprimé, avec ce qui en dépendait : f.');
		expect(session.memory.names).toEqual(['b']);
	});

	it('supprimer un objet que rien ne cite', () => {
		expect(last('a = 2', '.supprimer a')).toBe('« a » supprimé.');
	});

	it('renommer réécrit ce qui le citait', () => {
		expect(play('f(x) = 2x', 'h(x) = f(x)+1', '.renommer f g', '.objets', 'h(1)').texts).toEqual([
			'f(x) = 2x',
			'h(x) = f(x)+1',
			'« f » s’appelle maintenant « g ».',
			'g(x) = 2x\nh(x) = g(x)+1',
			'3'
		]);
	});

	it('ce qui est supprimé n’est plus lu par le calcul', () => {
		expect(last('a = 2', '.supprimer a', 'a + 1')).not.toBe('3');
	});
});

describe('B7 — un objet en attente', () => {
	it('est créé, et dit ce qu’il attend', () => {
		const { texts, session } = play('g(x) = b x');
		expect(texts).toEqual(["g(x) = b x — En attente de « b », qui n'est pas encore défini."]);
		expect(session.memory.get('g')?.status).toBe('pending');
	});

	it('.dériver g répond avec la lettre attendue, comme l’Atelier (PR C4)', () => {
		expect(last('g(x) = b x', '.dériver g')).toBe("g'(x) = b");
	});

	it('.résoudre g(x) = 4 dit que le résultat dépend de b', () => {
		expect(last('g(x) = b x', '.résoudre g(x) = 4')).toBe(
			"Le résultat dépend de b : donne-lui une valeur (b = 2) pour l'étudier."
		);
	});

	// PR C3 : une ligne de calcul répond avec la lettre attendue ; depuis l'étape D,
	// écrite comme l'Atelier, sans « (variables: …) »
	it.each([
		['g(2)', '2b'],
		['2g(3) + 1', '6b+1'],
		["g'(1)", 'b']
	])('%s répond avec la lettre attendue : %s', (line, expected) => {
		expect(last('g(x) = b x', line)).toBe(expected);
	});

	it('un indice qui porte son nom n’est pas lui', () => {
		expect(last('g(x) = b x', 'x_g + 1')).not.toContain('En attente');
	});

	it('une ligne qui ne le cite pas se calcule', () => {
		expect(last('g(x) = b x', 'sin(0) + 2')).toBe('2');
	});

	it('se calcule dès que ce qu’il attend arrive', () => {
		expect(last('g(x) = b x', 'b = 3', 'g(2)')).toBe('6');
	});
});

// Étape D (PR D1) : la conduite de l'Atelier lit tous les genres ; le détail est
// dans `pnpm-math-complet.test.ts`
describe('B8 — tous les genres se définissent', () => {
	it.each([
		['A = (1 ; 2)', 'A', 'point'],
		['L = 1 ; 2 ; 3', 'L', 'list'],
		['f(x) = x^2 sur [0;5]', 'f', 'function'],
		['f(x) = x pour x<2 ; x^2 pour x>=2', 'f', 'function'],
		['u(n+1) = 2u(n)', 'u', 'sequence'],
		['u_{n+1} = 2u_n', 'u', 'sequence'],
		['d : y = 3x-2', 'd', 'curve'],
		['d = 5 km', 'd', 'value']
	])('%s', (line, name, kind) => {
		const { texts, session } = play(line);
		expect(texts[0]).not.toContain('pas encore');
		expect(session.memory.get(name)).toMatchObject({ kind });
	});
});

describe('B9 — les outils de développement restent', () => {
	it('.tree', () => {
		expect(last('.tree x^2')).toContain('Superscript');
	});

	it('.hash garde sa seule ligne ; `.h` est l’aide, comme au catalogue (PR D2)', () => {
		expect(last('.hash x+1')).toContain('Hash:');
		expect(last('.h x+1')).toMatch(/^Commandes disponibles/);
	});

	it('.parse garde sa ligne Custom, comme dans l’Atelier (PR D2)', () => {
		expect(last('.parse x^2')).toMatch(/Superscript[\s\S]*Custom:/);
	});

	it('.latex avec une expression', () => {
		expect(last('.latex x^2')).toContain('x^2');
	});
});

describe('B10 — rien ne s’écrit à côté de la mémoire (Q-B5)', () => {
	it.each([
		['.def f(x) = x^2', 'f(x) = 2x+3'],
		['.let a = 2', 'a = 2'],
		['a := 2', 'a = 2'],
		// La phrase de l'Atelier, depuis l'étape D (une seule conduite)
		['b <- 5', 'b = 5'],
		['f(x) := x^2', 'f(x) = x^2'],
		['.undef f', '.supprimer f'],
		['.unset a', '.supprimer f'],
		['.clear', '.supprimer f'],
		// Leurs raccourcis aussi, retirés du registre avec elles (PR C9b)
		['.fn f(x) = x^2', 'f(x) = 2x+3'],
		['.delete a', '.supprimer f']
	])('%s est refusée et dit quoi taper', (line, instead) => {
		const { texts, session } = play(line);
		expect(texts[0]).toContain(instead);
		expect(session.memory.names).toEqual([]);
	});

	// Les listes de l'Atelier, depuis la PR D2 (les commandes par la conduite)
	it.each([
		['.fns', 'Aucune fonction dans tes objets. Pour en créer une : f(x) = x^2'],
		['.vars', 'Aucune valeur dans tes objets. Pour en créer une : a = 5'],
		['.valeurs', 'Aucune valeur dans tes objets. Pour en créer une : a = 5']
	])('%s : la liste de l’Atelier', (line, text) => {
		expect(last(line)).toBe(text);
	});

	it('une ligne que la session ne lit pas comme une définition ne pose rien non plus', () => {
		const { session } = play('f(x,y) = x+y', 'u(0) = 3', 'f(2) = 4');
		expect(session.memory.names).toEqual([]);
	});

	it('après un calcul, seule la mémoire porte les objets : le contexte part avec la ligne (C1)', () => {
		const { texts, session } = play('f(x) = x+1', 'a = 2', '.dériver f', 'f(a)');
		expect(texts.slice(2)).toEqual([expect.stringContaining("f'(x) = 1"), '3']);
		expect(session.memory.names).toEqual(['f', 'a']);
	});

	it('le mode exact ou décimal, lui, reste d’une ligne à l’autre', () => {
		expect(play('.mode decimal', 'a = 1/7', 'a', 'b = 2', 'a').texts.slice(2)).toEqual([
			'≈ 0,1429',
			'b = 2',
			'≈ 0,1429'
		]);
	});
});

describe('B11 — les refus de la mémoire', () => {
	it('un nom réservé', () => {
		const { texts, session } = play('e(x) = x+1');
		expect(texts[0]).toContain('« e »');
		expect(session.memory.names).toEqual([]);
	});

	it('une fonction qui se cite', () => {
		const { texts } = play('f(x) = f(x)+1');
		expect(texts[0]).toMatch(/elle-même|lui-même/);
	});

	it('supprimer ou renommer ce qui n’existe pas', () => {
		expect(last('.supprimer g')).toBe("« g » n'existe pas.");
		expect(last('.renommer g h')).toBe("« g » n'existe pas.");
	});

	it("un genre ne change pas : la phrase de l'Atelier (PR C2)", () => {
		expect(last('a = 2', 'a(x) = x^2')).toBe(
			'« a » est déjà un nombre : supprime-le ou choisis un autre nom pour créer une fonction.'
		);
	});

	it("une dérivée ne se définit pas : la phrase de l'Atelier (PR C2)", () => {
		expect(last("f'(x) = 3x")).toBe(
			"f′ est la dérivée de f : elle se calcule, elle ne se définit pas. Pour l'obtenir : .dériver f"
		);
	});

	it('une fonction de plusieurs variables est refusée, rien ne reste (Q-C2-3)', () => {
		const { texts, session } = play('f(x,y) = x+y');
		expect(texts[0]).toBe('Les fonctions de plusieurs variables ne sont pas encore lues ici.');
		expect(session.memory.names).toEqual([]);
	});

	it('un refus sans texte du registre dit quand même un message (celui de l’Atelier)', () => {
		expect(last('.résoudre 2+2')).toBe(
			'Je n’ai pas su lire cette expression : vérifie les parenthèses et les signes.'
		);
		expect(last('.dériver')).not.toBe('');
	});

	it('une commande de la session mal écrite dit sa forme', () => {
		expect(last('.supprimer')).toBe('Écris le nom de l’objet : .supprimer f');
		expect(last('.renommer f')).toBe('Écris l’ancien nom puis le nouveau : .renommer f g');
	});
});

describe('B12 — ligne vide, fin', () => {
	it('une ligne vide ne dit rien', () => {
		expect(runLine(createSession(), '   ')).toEqual({ text: '' });
	});

	it.each(['.quit', '.exit', '.q', '.quitter'])('%s finit la session', (line) => {
		expect(runLine(createSession(), line)).toEqual({ text: '', quit: true });
	});
});

describe('l’aide', () => {
	it.each(['.aide', '.help'])('%s dit d’abord les mots de la session', (line) => {
		const text = last(line);
		expect(text.startsWith('Dans pnpm math :')).toBe(true);
		expect(text).toContain('.objets');
		expect(text).toContain('.dériver');
	});

	it('`.aide diff` : l’aide générale de l’Atelier, sans les mots de la session', () => {
		expect(last('.aide diff')).not.toContain('Dans pnpm math');
	});
});

describe('deux sessions', () => {
	it('ne partagent rien', () => {
		const first = createSession();
		const second = createSession();
		runLine(first, 'a = 2');
		expect(runLine(second, 'a + 1').text).not.toBe('3');
		expect(runLine(first, 'a + 1').text).toBe('3');
	});
});
