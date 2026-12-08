/**
 * Resource Link Extension Test Suite
 * ==================================
 *
 * L'extension permet de taper `[[` pour chercher une ressource et insérer la
 * syntaxe ubumark `[[kind:uuid|libellé]]`.
 *
 * Ce que ces tests protègent en priorité : **le déclencheur à deux caractères**.
 * J'ai affirmé à trois reprises, sans le vérifier, que l'infrastructure
 * `Suggestion` de TipTap n'acceptait qu'un caractère unique et que `[[` exigeait
 * donc une règle ProseMirror sur mesure. C'est faux — `char` est typé `string`,
 * il passe par `escapeForRegEx()`, et la requête est calculée avec
 * `match[0].slice(char.length)`. Ce test fige ce comportement pour que personne
 * (moi compris) n'ait à le re-supposer, et pour qu'une mise à jour de TipTap qui
 * le casserait se voie en CI.
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { Editor } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import { findSuggestionMatch } from '@tiptap/suggestion';
import {
	ResourceLink,
	toSuggestionItem,
	createDebouncedSearch,
	typeChoiceItems,
	suggestionItemsBeforeTyping,
	resourceItemsForQuery
} from '../resource-link-extension';
import type { ResourceSuggestions } from '#lib/resources/suggestions.ts';
import { createSuggestionRenderer } from '../suggestion-renderer';
import { parseResourceQuery } from '#lib/resources/prefixes.ts';

// ============================================================================
// TEST UTILITIES
// ============================================================================

function createTestEditor(content = ''): Editor {
	return new Editor({ extensions: [StarterKit, ResourceLink], content });
}

/**
 * Place le curseur après `text` et demande à TipTap si un déclencheur s'y trouve.
 * C'est exactement le chemin que suit le plugin à chaque frappe.
 */
function matchAfterTyping(text: string, char = '[[') {
	const editor = createTestEditor(`<p>${text}</p>`);
	editor.commands.focus('end');
	// ⚠️ Pas de destructuration `{ $from }` ici : ce fichier est en `.svelte.test.ts`,
	// donc compilé par Svelte, qui RÉSERVE le préfixe `$` même dans du TypeScript
	// ordinaire (svelte.dev/e/dollar_prefix_invalid). L'échec est un refus de
	// compilation, pas un test rouge — donc silencieux si on ne lit pas la sortie.
	const position = editor.state.selection.$from;

	const match = findSuggestionMatch({
		char,
		allowSpaces: false,
		allowToIncludeChar: false,
		allowedPrefixes: null,
		startOfLine: false,
		$position: position
	});

	editor.destroy();
	return match;
}

// ============================================================================
// LE DÉCLENCHEUR À DEUX CARACTÈRES
// ============================================================================

describe('déclencheur `[[`', () => {
	it('reconnaît un déclencheur de DEUX caractères', () => {
		const match = matchAfterTyping('[[frac');

		expect(match).not.toBeNull();
		expect(match?.query).toBe('frac');
		expect(match?.text).toBe('[[frac');
	});

	it('retire bien les deux caractères de la requête, pas un seul', () => {
		// Le piège si `char` était traité comme un caractère unique : la requête
		// vaudrait « [frac » et toutes les recherches partiraient avec un crochet.
		expect(matchAfterTyping('[[fractions')?.query).toBe('fractions');
		expect(matchAfterTyping('[[fractions')?.query.startsWith('[')).toBe(false);
	});

	it('ne se déclenche pas sur un crochet simple', () => {
		expect(matchAfterTyping('[frac')).toBeNull();
	});

	it('se déclenche en milieu de phrase, pas seulement en début de ligne', () => {
		// `allowedPrefixes: null` désactive le contrôle de préfixe : on doit
		// pouvoir référencer une ressource au fil du texte.
		const match = matchAfterTyping('Voir aussi [[pythagore');

		expect(match).not.toBeNull();
		expect(match?.query).toBe('pythagore');
	});

	it('se déclenche juste après une parenthèse', () => {
		expect(matchAfterTyping('(cf. [[aires')?.query).toBe('aires');
	});

	it("s'arrête au premier espace", () => {
		// Choix assumé : la requête porte sur un mot, comme les hashtags.
		// Sans ça la popup resterait ouverte sur tout un paragraphe.
		expect(matchAfterTyping('[[frac tions')).toBeNull();
	});
});

// ============================================================================
// LE TEXTE INSÉRÉ
// ============================================================================

describe('construction du lien', () => {
	const row = {
		kind: 'exercise',
		id: '550e8400-e29b-41d4-a716-446655440000',
		title: 'Additionner des fractions',
		subtitle: 'Nombres et calculs'
	};

	it('produit la syntaxe ubumark attendue', () => {
		expect(toSuggestionItem(row).id).toBe(
			'[[exercise:550e8400-e29b-41d4-a716-446655440000|Additionner des fractions]]'
		);
	});

	it('affiche le type et le sous-titre en secondaire', () => {
		expect(toSuggestionItem(row).description).toBe('Exercice · Nombres et calculs');
		expect(toSuggestionItem({ ...row, subtitle: null }).description).toBe('Exercice');
	});

	it("retire les crochets fermants d'un titre, qui casseraient la syntaxe", () => {
		// `[[exercise:uuid|Suite ] finale]]` serait tronqué par le parser, dont le
		// libellé est `[^\]]+`.
		const item = toSuggestionItem({ ...row, title: 'Suite ] piégeuse' });

		expect(item.id).toBe('[[exercise:550e8400-e29b-41d4-a716-446655440000|Suite piégeuse]]');
	});

	it('ne produit jamais un libellé vide', () => {
		expect(toSuggestionItem({ ...row, title: '   ' }).label).toBe('Sans titre');
	});

	it('un exercice de fiche emporte le NOM DE LA WORKSHEET_ID dans le texte inséré', () => {
		// L'élève doit voir le lien avec la fiche. Le libellé est la seule chose
		// qui lui reste quand le lien ne mène nulle part (fiche non distribuée),
		// donc « Exercice 3 » tout seul ne lui apprendrait rien.
		const item = toSuggestionItem({
			kind: 'worksheet_exercise',
			id: '550e8400-e29b-41d4-a716-446655440000',
			title: 'Exercice 3',
			subtitle: 'Fiche : Dérivées'
		});

		expect(item.id).toBe(
			'[[worksheet_exercise:550e8400-e29b-41d4-a716-446655440000|Exercice 3 — Fiche : Dérivées]]'
		);
		// Dans la liste en revanche, la fiche est déjà sur la deuxième ligne.
		expect(item.label).toBe('Exercice 3');
		expect(item.description).toBe('Exercice de fiche · Fiche : Dérivées');
	});
});

describe('libellé des séries', () => {
	it('une série s’appelle « Série »', () => {
		const item = toSuggestionItem({
			kind: 'series',
			id: '550e8400-e29b-41d4-a716-446655440000',
			title: 'Dérivées usuelles',
			subtitle: null
		});
		expect(item.id).toBe('[[series:550e8400-e29b-41d4-a716-446655440000|Dérivées usuelles]]');
		expect(item.description).toBe('Série');
	});
});

describe('libellé des contrôles', () => {
	it('un contrôle s’appelle « Contrôle », pas « Série de questions »', () => {
		// Le type `assessment` désigne les contrôles (série assignée et notée) ;
		// « Série de questions » faisait croire qu'on citait une série.
		const item = toSuggestionItem({
			kind: 'assessment',
			id: '550e8400-e29b-41d4-a716-446655440000',
			title: 'Bac blanc',
			subtitle: null
		});
		expect(item.description).toBe('Contrôle');
	});
});

// ============================================================================
// LA LISTE DES TYPES, AVANT TOUTE FRAPPE
// ============================================================================

/**
 * Aujourd'hui, `[[` seul n'affiche qu'une ligne d'aide : les préfixes ne se
 * découvrent qu'en lisant la doc. La liste cliquable des types les montre, et
 * un clic écrit le préfixe à la place du prof.
 */
describe('liste des types', () => {
	it('`[[` seul propose les types, chacun écrivant son préfixe', () => {
		const items = typeChoiceItems('');
		const labels = items.map((item) => item.label);

		expect(labels).toEqual(
			expect.arrayContaining(['Fiche', 'Exercice', 'Contrôle', 'Chapitre', 'Document'])
		);
		const fiche = items.find((item) => item.label === 'Fiche');
		expect(fiche?.id).toBe('[[fiche:');
		expect(items.find((item) => item.label === 'Contrôle')?.id).toBe('[[controle:');
		expect(items.find((item) => item.label === 'Série')?.id).toBe('[[serie:');
		// Tous sous un même titre, pour ne pas se confondre avec des ressources.
		expect(new Set(items.map((item) => item.group))).toEqual(new Set(['Types']));
	});

	it('chaque type montre son préfixe, pour qu’on l’apprenne en cliquant', () => {
		expect(typeChoiceItems('').find((item) => item.label === 'Fiche')?.description).toBe('fiche:');
	});

	it('les premières lettres filtrent la liste, accents ignorés', () => {
		expect(typeChoiceItems('fi').map((item) => item.label)).toEqual(['Fiche']);
		expect(typeChoiceItems('se').map((item) => item.label)).toEqual(['Série']);
		expect(typeChoiceItems('co').map((item) => item.label)).toEqual(['Contrôle', 'Construction']);
		expect(typeChoiceItems('CONT').map((item) => item.label)).toEqual(['Contrôle']);
	});

	it('aucun type ne correspond : liste vide, pas d’erreur', () => {
		expect(typeChoiceItems('zz')).toEqual([]);
	});

	it('après un clic sur un type, la recherche reste ouverte sur ce type', () => {
		// Le préfixe inséré ne ferme pas le lien : TipTap voit toujours `[[fiche:`
		// et la popup continue, restreinte aux fiches.
		const match = matchAfterTyping('Voir [[fiche:');
		expect(match?.query).toBe('fiche:');
		expect(parseResourceQuery(match?.query ?? '').kind).toBe('worksheet');
	});
});

// ============================================================================
// L'EXTENSION DANS L'ÉDITEUR
// ============================================================================

describe('intégration éditeur', () => {
	it("s'enregistre sans casser l'éditeur", () => {
		const editor = createTestEditor('<p>Bonjour</p>');

		expect(editor.getText()).toBe('Bonjour');
		editor.destroy();
	});

	it('insère le lien comme du texte, donc exportable en markdown', () => {
		// Pas de nœud personnalisé : la syntaxe est du markdown valide, et elle
		// survit gratuitement à l'aller-retour d'export.
		const editor = createTestEditor('<p></p>');
		const markup = toSuggestionItem(row()).id;

		editor.chain().focus().insertContent(markup).run();

		expect(editor.getText()).toContain('[[exercise:');
		expect(editor.getText()).toContain('|Additionner des fractions]]');
		editor.destroy();
	});

	function row() {
		return {
			kind: 'exercise',
			id: '550e8400-e29b-41d4-a716-446655440000',
			title: 'Additionner des fractions',
			subtitle: null
		};
	}
});

// ============================================================================
// L'ÉTAT VIDE : POURQUOI, PAS SEULEMENT « RIEN »
// ============================================================================

/**
 * Le 2026-09-08, David tape `[[` et lit « Aucune ressource trouvée » alors que
 * 127 exercices de fiche venaient d'être mis en ligne. Trois causes possibles
 * produisaient le même message : requête trop courte, recherche en échec, et
 * vraie absence de résultat. Ces tests fixent la distinction.
 */
describe('état vide de la popup', () => {
	/** Rend la popup et renvoie le texte affiché quand la liste est vide. */
	function emptyMessageFor(query: string, emptyText: (q: string) => string): string {
		const renderer = createSuggestionRenderer({
			type: 'resource',
			prefix: '',
			noResultsText: 'Aucune ressource trouvée',
			emptyText
		});

		renderer.onStart({
			items: [],
			query,
			command: () => {},
			clientRect: () => new DOMRect(0, 0, 0, 0)
		} as never);

		const popup = document.querySelector('.suggestion-no-results');
		const text = popup?.textContent ?? '';
		renderer.onExit();
		return text;
	}

	it('invite à taper plutôt que d’annoncer une absence, sous le seuil', () => {
		const message = emptyMessageFor('', (q) =>
			q.length < 2 ? 'Tape au moins 2 lettres du titre ou de la fiche' : 'Aucune ressource trouvée'
		);

		expect(message).toBe('Tape au moins 2 lettres du titre ou de la fiche');
	});

	it('dit « aucune ressource » seulement quand une vraie recherche a eu lieu', () => {
		const message = emptyMessageFor('integrale', (q) =>
			q.length < 2 ? 'Tape au moins 2 lettres du titre ou de la fiche' : 'Aucune ressource trouvée'
		);

		expect(message).toBe('Aucune ressource trouvée');
	});

	it('retombe sur `noResultsText` quand aucun `emptyText` n’est fourni', () => {
		// Les extensions hashtag et mention n'en passent pas : leur comportement
		// ne doit pas changer.
		const renderer = createSuggestionRenderer({
			type: 'hashtag',
			prefix: '#',
			noResultsText: 'Aucun hashtag trouvé'
		});
		renderer.onStart({
			items: [],
			query: 'x',
			command: () => {},
			clientRect: () => new DOMRect(0, 0, 0, 0)
		} as never);

		expect(document.querySelector('.suggestion-no-results')?.textContent).toBe(
			'Aucun hashtag trouvé'
		);
		renderer.onExit();
	});
});

// ============================================================================
// ANTI-REBOND : UNE REQUÊTE PAR PAUSE, PAS UNE PAR TOUCHE
// ============================================================================

describe('anti-rebond de la recherche', () => {
	let fetchMock: ReturnType<typeof vi.fn>;

	function urlsAppelees(): string[] {
		return fetchMock.mock.calls.map((call) => String(call[0]));
	}

	beforeEach(() => {
		vi.useFakeTimers();
		fetchMock = vi.fn().mockResolvedValue({
			ok: true,
			json: async () => ({ results: [] })
		});
		vi.stubGlobal('fetch', fetchMock);
	});

	afterEach(() => {
		vi.useRealTimers();
		vi.unstubAllGlobals();
	});

	it('taper un mot entier ne coûte qu’UNE requête, celle du mot complet', async () => {
		// Le cœur du sujet : `/api/search` est limité à 30 appels par minute et par
		// compte. Sans rebond, « integral » en consommait sept, et quelques
		// recherches suffisaient à déclencher un 429 rendu en « aucune ressource
		// trouvée ».
		const search = createDebouncedSearch(250);

		const frappes = ['in', 'int', 'inte', 'integ', 'integr', 'integra', 'integral'];
		const promesses = frappes.map((q) => search(q, 8, null, null));
		await vi.advanceTimersByTimeAsync(300);

		expect(fetchMock).toHaveBeenCalledTimes(1);
		expect(urlsAppelees()[0]).toContain('q=integral');

		// Et c'est bien la dernière frappe qui reçoit le résultat.
		await expect(promesses[promesses.length - 1]).resolves.toEqual({ entries: [], failed: false });
	});

	it('deux recherches séparées par une pause coûtent deux requêtes', async () => {
		const search = createDebouncedSearch(250);

		void search('derivation', 8, null, null);
		await vi.advanceTimersByTimeAsync(300);
		void search('scalaire', 8, null, null);
		await vi.advanceTimersByTimeAsync(300);

		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(urlsAppelees()[1]).toContain('q=scalaire');
	});

	it('n’envoie plus le paramètre `kinds`, pour rester insensible aux migrations', async () => {
		// Demander TOUS les types revient à n'en filtrer aucun ; l'omettre évite
		// le plafond `p_kinds` de la fonction SQL.
		const search = createDebouncedSearch(0);
		void search('integral', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);

		expect(urlsAppelees()[0]).not.toContain('kinds=');
		expect(urlsAppelees()[0]).toContain('limit=8');
	});

	it('transmet le niveau de la classe quand il est connu', async () => {
		const search = createDebouncedSearch(0);
		void search('scalaire', 8, ['1_SPE'], null);
		await vi.advanceTimersByTimeAsync(10);

		expect(urlsAppelees()[0]).toContain('grades=1_SPE');
	});

	it('n’envoie aucun niveau quand le contexte ne le donne pas', async () => {
		// Éditeur d'exercices, chat… : rien ne justifierait de filtrer là-bas.
		const search = createDebouncedSearch(0);
		void search('scalaire', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);

		expect(urlsAppelees()[0]).not.toContain('grades=');
	});

	it('regroupe les résultats par type, dans l’ordre du vocabulaire', async () => {
		// Sans regroupement, 128 exercices noient les 12 fiches. C'est ce qui rend
		// le préfixe facultatif.
		fetchMock.mockResolvedValue({
			ok: true,
			json: async () => ({
				results: [
					{ kind: 'exercise', id: 'a', title: 'Un exercice', subtitle: null },
					{ kind: 'worksheet', id: 'b', title: 'Une fiche', subtitle: null },
					{ kind: 'exercise', id: 'c', title: 'Un autre exercice', subtitle: null }
				]
			})
		});

		const search = createDebouncedSearch(0);
		const promesse = search('quelque', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);
		const { entries } = await promesse;
		const items = entries.map((e) => e.item);

		// `exercise` précède `worksheet` dans RESOURCE_KINDS.
		expect(items.map((i) => i.group)).toEqual(['Exercice', 'Exercice', 'Fiche d’exercices']);
		// L'ordre de la recherche est conservé À L'INTÉRIEUR d'un type.
		expect(items.map((i) => i.label)).toEqual(['Un exercice', 'Un autre exercice', 'Une fiche']);
	});

	it('transmet le type quand un préfixe le précise', async () => {
		const search = createDebouncedSearch(0);
		void search('derivees', 8, null, 'worksheet');
		await vi.advanceTimersByTimeAsync(10);

		expect(urlsAppelees()[0]).toContain('kinds=worksheet');
	});

	it('n’envoie aucun type sans préfixe', async () => {
		// Demander TOUS les types revient à n'en filtrer aucun.
		const search = createDebouncedSearch(0);
		void search('derivees', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);

		expect(urlsAppelees()[0]).not.toContain('kinds=');
	});

	it('signale un échec au lieu de le faire passer pour une absence de résultat', async () => {
		fetchMock.mockResolvedValue({ ok: false, status: 429, json: async () => ({}) });
		const search = createDebouncedSearch(0);

		const promesse = search('integral', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);

		// `failed: true` est ce qui permet à la popup d'écrire « Recherche
		// indisponible » plutôt que de mentir.
		await expect(promesse).resolves.toEqual({ entries: [], failed: true });
	});

	it('traite une panne réseau comme un échec, pas comme un vide', async () => {
		fetchMock.mockRejectedValue(new Error('offline'));
		const search = createDebouncedSearch(0);

		const promesse = search('integral', 8, null, null);
		await vi.advanceTimersByTimeAsync(10);

		await expect(promesse).resolves.toEqual({ entries: [], failed: true });
	});
});

// ============================================================================
// `#3` : DE LA WORKSHEET_ID À L'EXERCICE
// ============================================================================

/**
 * La distinction demandée : `[[exos:derivees]]` pointe la WORKSHEET_ID et n'apporte
 * aucun point de programme ; `[[exos:derivees#3]]` désigne l'EXERCICE et lui
 * apporte les siens.
 */
describe('résolution du numéro d’exercice', () => {
	const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440000';

	it('découpe `exos:derivees#3,5-7` en type, texte et sélection', () => {
		expect(parseResourceQuery('exos:derivees#3,5-7')).toEqual({
			kind: 'worksheet',
			text: 'derivees',
			selection: '3,5-7'
		});
	});

	it('`serie:` cherche les séries, plus les contrôles', () => {
		// Décision du 2026-12-08 : les séries entrent dans le catalogue ; le mot
		// « série » désigne enfin une série.
		expect(parseResourceQuery('serie:derivees').kind).toBe('series');
		expect(parseResourceQuery('Série:derivees').kind).toBe('series');
	});

	it('`controle:` cherche les contrôles', () => {
		expect(parseResourceQuery('controle:bac').kind).toBe('assessment');
		// Majuscules et accent tolérés : c'est le mot que le prof a en tête.
		expect(parseResourceQuery('Contrôle:bac').kind).toBe('assessment');
	});

	it('sans numéro, la référence reste celle de la fiche', () => {
		const item = toSuggestionItem({
			kind: 'worksheet',
			id: WORKSHEET_ID,
			title: 'Dérivées',
			subtitle: null
		});

		expect(item.id).toBe(`[[worksheet:${WORKSHEET_ID}|Dérivées]]`);
	});
});

// ============================================================================
// SUGGESTIONS AVANT TOUTE FRAPPE
// ============================================================================

/**
 * Phase 0 validée (David, 2026-12-08) : après `[[`, sous la liste des types,
 * le contenu des chapitres cités dans la séance, puis les ressources citées
 * dans les dernières séances. Tant qu'aucun chapitre n'est cité, on propose
 * les chapitres de la classe : c'est par lui que la séance commence.
 */
describe('suggestions avant toute frappe', () => {
	const CH_DERIVEES = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
	const CH_SUITES = 'bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb';
	const FICHE = 'cccccccc-cccc-4ccc-8ccc-cccccccccccc';
	const EXO = 'dddddddd-dddd-4ddd-8ddd-dddddddddddd';
	const EXO_SUITES = 'eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee';

	const suggestions: ResourceSuggestions = {
		chapters: [
			{
				chapterId: CH_DERIVEES,
				title: 'Dérivées',
				items: [
					{ kind: 'worksheet', id: FICHE, title: 'Fiche dérivées', subtitle: null },
					{ kind: 'exercise', id: EXO, title: 'Tangente', subtitle: null }
				]
			},
			{
				chapterId: CH_SUITES,
				title: 'Suites',
				items: [{ kind: 'exercise', id: EXO_SUITES, title: 'Suite géométrique', subtitle: null }]
			}
		],
		recent: [
			{ kind: 'exercise', id: EXO, label: 'Tangente', selection: null },
			{ kind: 'worksheet', id: FICHE, label: 'Fiche dérivées — exercice 3', selection: '3' }
		]
	};

	const CITE_DERIVEES = `Chapitre [[chapter:${CH_DERIVEES}|Dérivées]].`;

	it('sans chapitre cité, propose les chapitres de la classe, puis les récents', () => {
		const items = suggestionItemsBeforeTyping(suggestions, 'Séance du jour', null, '');

		expect(items.filter((i) => i.group === 'Chapitres de la classe').map((i) => i.id)).toEqual([
			`[[chapter:${CH_DERIVEES}|Dérivées]]`,
			`[[chapter:${CH_SUITES}|Suites]]`
		]);
		expect(items.at(-1)?.group).toBe('Cités récemment');
	});

	it('un chapitre cité : son contenu, sous son titre, et pas celui des autres', () => {
		const items = suggestionItemsBeforeTyping(suggestions, CITE_DERIVEES, null, '');
		const duChapitre = items.filter((i) => i.group === 'Chapitre : Dérivées');

		expect(duChapitre.map((i) => i.label)).toEqual(['Fiche dérivées', 'Tangente']);
		expect(duChapitre[0].id).toBe(`[[worksheet:${FICHE}|Fiche dérivées]]`);
		expect(items.some((i) => i.label === 'Suite géométrique')).toBe(false);
		expect(items.some((i) => i.group === 'Chapitres de la classe')).toBe(false);
	});

	it('les récents gardent la sélection d’exercices et ne répètent pas le chapitre', () => {
		const items = suggestionItemsBeforeTyping(suggestions, CITE_DERIVEES, null, '');
		const recents = items.filter((i) => i.group === 'Cités récemment');

		// « Tangente » est déjà proposée sous son chapitre ; la fiche avec
		// sélection est une autre référence, elle reste.
		expect(recents.map((i) => i.id)).toEqual([
			`[[worksheet:${FICHE}#3|Fiche dérivées — exercice 3]]`
		]);
	});

	it('un préfixe ne garde que son type', () => {
		const items = suggestionItemsBeforeTyping(suggestions, CITE_DERIVEES, 'exercise', '');
		expect(items.map((i) => i.label)).toEqual(['Tangente']);
	});

	it('`[[chapitre:` liste les chapitres de la classe, même si l’un est cité', () => {
		const items = suggestionItemsBeforeTyping(suggestions, CITE_DERIVEES, 'chapter', '');
		expect(items.map((i) => i.label)).toEqual(['Dérivées', 'Suites']);
	});

	it('les lettres tapées après un préfixe filtrent, accents ignorés', () => {
		const items = suggestionItemsBeforeTyping(suggestions, '', 'chapter', 'd');
		expect(items.map((i) => i.label)).toEqual(['Dérivées']);
	});

	it('sans suggestions chargées (autre éditeur que la séance) : rien', () => {
		expect(suggestionItemsBeforeTyping(null, CITE_DERIVEES, null, '')).toEqual([]);
	});
});

// ============================================================================
// LE CHEMIN RÉEL DE LA POPUP
// ============================================================================

/**
 * Revue du 2026-12-08 : les tests appelaient `typeChoiceItems` directement, et
 * le chemin réel (seuil de recherche à 2 lettres) ne proposait plus les types dès
 * `[[co`. Ces tests passent par `resourceItemsForQuery`, celui de l'extension.
 */
describe('requête tapée après `[[`', () => {
	const CH = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
	const FICHE = 'cccccccc-cccc-4ccc-8ccc-cccccccccccc';
	const suggestions: ResourceSuggestions = {
		chapters: [
			{
				chapterId: CH,
				title: 'Dérivées',
				items: [{ kind: 'worksheet', id: FICHE, title: 'Fiche dérivées', subtitle: null }]
			}
		],
		recent: []
	};

	function context(editorText = '') {
		const search = vi.fn(async () => ({
			entries: [
				{
					item: { id: '[[exercise:x|Comparer]]', label: 'Comparer', group: 'Exercice' },
					row: { kind: 'exercise', id: 'x', title: 'Comparer', subtitle: null }
				}
			],
			failed: false
		}));
		return {
			search,
			ctx: {
				search,
				maxSuggestions: 8,
				minQueryLength: 2,
				grades: null,
				suggestions,
				editorText
			}
		};
	}

	it('`[[co` : les types qui commencent par « co », puis les résultats', async () => {
		const { ctx, search } = context();
		const { items } = await resourceItemsForQuery('co', ctx);

		expect(items.map((i) => i.label)).toEqual(['Contrôle', 'Construction', 'Comparer']);
		expect(search).toHaveBeenCalledOnce();
	});

	it('avec un préfixe, aucun type ne s’intercale', async () => {
		const { ctx } = context();
		const { items } = await resourceItemsForQuery('exo:co', ctx);
		expect(items.map((i) => i.label)).toEqual(['Comparer']);
	});

	it('`[[` seul : types puis suggestions, sans requête', async () => {
		const { ctx, search } = context();
		const { items } = await resourceItemsForQuery('', ctx);

		expect(items[0].group).toBe('Types');
		expect(items.at(-1)?.group).toBe('Chapitres de la classe');
		expect(search).not.toHaveBeenCalled();
	});

	it('le chapitre cité dans le CONTEXTE (la séance) vaut pour un travail à faire', async () => {
		// L'éditeur d'un travail est vide ; la page lui passe le texte de la séance.
		const { ctx } = context(`\n[[chapter:${CH}|Dérivées]]`);
		const { items } = await resourceItemsForQuery('fiche:', ctx);
		expect(items.map((i) => i.label)).toEqual(['Fiche dérivées']);
	});

	it('un chapitre cité deux fois ne double pas ses suggestions', async () => {
		const { ctx } = context(`[[chapter:${CH}|Dérivées]] et [[chapter:${CH}#2|Dérivées]]`);
		const { items } = await resourceItemsForQuery('fiche:', ctx);
		expect(items).toHaveLength(1);
	});
});
