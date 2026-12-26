/**
 * Série d'automatismes : instances FIGÉES de modèles de questions → un exercice (ADR 0011)
 *
 * Spécification validée par David (2026-09-28) :
 *  - une série = liste de (modèle, graine) → un exercice ; énoncé = instances numérotées,
 *    chaque case devient « …… » ; corrigé = même liste, réponses à la place des cases,
 *    puis la correction du modèle ;
 *  - même graine → même texte ;
 *  - case choix → liste des choix, bonne réponse au corrigé ; carte de cours → recto / verso ;
 *  - erreur (modèle absent, génération en échec, marqueur non résolu) → exception, rien d'écrit.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie, BLANK_TEXT } from '../serie-automatismes';
import { correctionForPrint } from '#lib/questions/correction-detail.ts';
import { questionItems } from '../document/answer-frames';
import { parseMarkdown, type ListNode } from '#lib/ubumark/index.ts';
import { serializeTemplateChoiceBlock } from '#lib/ubumark/parser/choix-parser.ts';
import {
	expressionToRawLatex,
	genericFunctionsConfig
} from '#lib/components/markdown/utils/math-utils.ts';
import { parseCustomSafe } from '#lib/mathAST/parser/custom/index.ts';
import { toLatex } from '#lib/mathAST/index.ts';

const base = {
	title: 't',
	grades: ['2'],
	level: 1,
	status: 'draft'
} as const;

const coefficient = {
	...base,
	id: 'coef',
	variations: [
		{
			statement:
				'Donne le coefficient multiplicateur associé à une augmentation de ${{a}}\\,\\%$.\n\nLe coefficient multiplicateur est $?$.',
			variables: [{ name: 'a', expression: '1..30' }],
			blanks: [{ expectedAnswer: '{{eval:1+a/100;d}}' }],
			correction: {
				steps: ['Le coefficient multiplicateur est $1+\\dfrac{ {{a}} }{100}={{eval:1+a/100;d}}$.']
			}
		}
	]
} as unknown as QuestionTemplate;

/** Bloc choix non mélangé, à la fin de l'énoncé (le premier choix est le bon) */
const choix = (...choices: string[]) =>
	serializeTemplateChoiceBlock({ multiple: false, shuffle: false, choices });

const parite = {
	...base,
	id: 'parite',
	variations: [
		{
			statement: `Quelle est la parité de ce nombre ?\n$\${{n}}$$\n\n${choix('pair', 'impair')}`,
			variables: [
				{ name: 'k', expression: '1..9' },
				{ name: 'n', expression: 'eval:2k' }
			],
			blanks: [{ expectedAnswer: '0' }]
		}
	]
} as unknown as QuestionTemplate;

const deuxCases = {
	...base,
	id: 'deux',
	variations: [
		{
			statement: "Le résultat d'un produit s'appelle un [_].\n\nComplète :\n$$3+?=5$$",
			variables: [],
			blanks: [{ expectedAnswer: 'produit' }, { expectedAnswer: '2' }]
		}
	]
} as unknown as QuestionTemplate;

const carte = {
	...base,
	id: 'carte',
	options: { courseCard: true },
	variations: [
		{
			statement: 'Que cherche-t-on quand on étudie une fonction ?',
			correction: { steps: ['On cherche :\n\n- ses **variations** ;\n- son **signe**.'] }
		}
	]
} as unknown as QuestionTemplate;

/** Case choix d'horloges (chantier horloge, décisions 5 et 6) : chaque choix est un bloc */
const horloges = {
	...base,
	id: 'horloges',
	variations: [
		{
			statement: `Quelle horloge indique {{h}} heures ?\n\n${choix(
				'```horloge\nheure: {{h}} h\n```',
				'```horloge\nheure: 9 h\ntaille: 5cm\n```'
			)}`,
			variables: [{ name: 'h', expression: '3' }],
			blanks: [{ expectedAnswer: '0' }]
		}
	]
} as unknown as QuestionTemplate;

/** Case choix de collections (chantier collection, décision 9) : chaque choix est un bloc */
const collections = {
	...base,
	id: 'collections',
	variations: [
		{
			statement: `Quel dessin montre {{n}} ?\n\n${choix(
				'```collection\ndizaines: 4\nunités: 2\n```',
				'```collection\ndizaines: 2\nunités: 4\ntaille: 5cm\n```'
			)}`,
			variables: [{ name: 'n', expression: '42' }],
			blanks: [{ expectedAnswer: '0' }]
		}
	]
} as unknown as QuestionTemplate;

/** Case choix de porte-monnaie (CP-044) : chaque choix est un bloc ```monnaie */
const porteMonnaies = {
	...base,
	id: 'porte-monnaies',
	variations: [
		{
			statement: `Quel porte-monnaie contient exactement 48 € ?\n\n${choix(
				'```monnaie\nbillets: 20 20 5\npièces: 2 1\n```',
				'```monnaie\nbillets: 20 20 5\npièces: 2\ntaille: 5cm\n```'
			)}`,
			variables: [],
			blanks: [{ expectedAnswer: '0' }]
		}
	]
} as unknown as QuestionTemplate;

const modeles = new Map(
	[coefficient, parite, deuxCases, carte, horloges, collections, porteMonnaies].map((t) => [
		t.id,
		t
	])
);

describe('buildSerie — cas nominaux', () => {
	it('une question à case : énoncé à trous numéroté, corrigé avec la réponse et la correction', () => {
		const serie = buildSerie(modeles, [{ templateId: 'coef', seed: 7 }]);
		expect(serie.statement).toMatch(/^1\. Donne le coefficient multiplicateur/);
		expect(serie.statement).toContain(`\\text{${BLANK_TEXT}}`);
		expect(serie.statement).not.toContain('placeholder');
		expect(serie.solution).toMatch(/^1\. Donne le coefficient multiplicateur/);
		expect(serie.solution).not.toContain('placeholder');
		expect(serie.solution).not.toContain(BLANK_TEXT);
		expect(serie.solution).toContain('Le coefficient multiplicateur est $1 + \\dfrac');
		// Réponse en gras à la place de la case
		expect(serie.solution).toMatch(/multiplicateur est \$\\mathbf\{1\.\d+\}\$/);
	});

	it('les lignes suivantes d’un item sont en retrait (une seule entrée de liste)', () => {
		const serie = buildSerie(modeles, [
			{ templateId: 'coef', seed: 7 },
			{ templateId: 'coef', seed: 8 }
		]);
		const lignes = serie.statement.split('\n').filter((l) => l.trim() !== '');
		expect(lignes.filter((l) => /^\d+\. /.test(l))).toHaveLength(2);
		expect(lignes.filter((l) => !/^\d+\. /.test(l)).every((l) => l.startsWith('   '))).toBe(true);
		expect(serie.statement).toMatch(/\n2\. Donne/);
	});

	it('même graine → même texte ; autre graine → valeurs différentes', () => {
		const a = buildSerie(modeles, [{ templateId: 'coef', seed: 7 }]);
		const b = buildSerie(modeles, [{ templateId: 'coef', seed: 7 }]);
		const c = buildSerie(modeles, [{ templateId: 'coef', seed: 11 }]);
		expect(b).toEqual(a);
		expect(c.statement).not.toBe(a.statement);
	});

	it('case choix : une case ☐ par choix à l’énoncé, la bonne cochée au corrigé', () => {
		const serie = buildSerie(modeles, [{ templateId: 'parite', seed: 3 }]);
		expect(serie.statement).toContain('☐ pair');
		expect(serie.statement).toContain('☐ impair');
		expect(serie.solution).toContain('☑ **pair**');
		expect(serie.solution).not.toContain('Réponse :');
	});

	it('case choix : les choix ne sont PAS une sous-liste (renumérotée « 1) 2) » dans le PDF)', () => {
		// La numérotation d'une liste dépend de sa profondeur (a, puis 1, puis i) : des choix
		// en sous-liste sortaient « 1) 2) » alors que le corrigé dit « Réponse : a) »
		const serie = buildSerie(modeles, [{ templateId: 'parite', seed: 3 }]);
		for (const texte of [serie.statement, serie.solution]) {
			const list = parseMarkdown(texte).children[0] as ListNode;
			const nested = list.items[0].children.filter((c) => c.type === 'list');
			expect(nested).toEqual([]);
		}
	});

	it('case choix d’horloges : chaque choix reste un bloc, 3 cm sauf taille donnée', () => {
		const serie = buildSerie(modeles, [{ templateId: 'horloges', seed: 1 }]);
		const horlogesDe = (texte: string) => {
			const found: { spec: { times: unknown; sizeCm: number | null } | null }[] = [];
			const visit = (node: unknown): void => {
				if (Array.isArray(node)) return node.forEach(visit);
				if (node === null || typeof node !== 'object') return;
				const record = node as Record<string, unknown>;
				if (record.type === 'horloge') found.push(record as never);
				Object.values(record).forEach(visit);
			};
			visit(parseMarkdown(texte));
			return found;
		};
		const enonce = horlogesDe(serie.statement);
		expect(enonce.map((n) => n.spec?.sizeCm).sort()).toEqual([3, 5]);
		expect(enonce.map((n) => n.spec?.times)).toContainEqual([{ hours: 3, minutes: 0 }]);
		// La réponse du corrigé : la lettre seule, sans redessiner le bloc sur la ligne
		// La bonne case cochée seule sur sa ligne, le bloc dessous (collé, sa fence ne serait plus lue)
		expect(serie.solution).toMatch(/^\s*☑\s*$/m);
		expect(serie.solution).not.toMatch(/[☐☑] ```/);
	});

	it('case choix de collections : chaque choix reste un bloc, 3 cm sauf taille donnée', () => {
		const serie = buildSerie(modeles, [{ templateId: 'collections', seed: 1 }]);
		const found: { spec: { sizeCm: number | null } | null }[] = [];
		const visit = (node: unknown): void => {
			if (Array.isArray(node)) return node.forEach(visit);
			if (node === null || typeof node !== 'object') return;
			const record = node as Record<string, unknown>;
			if (record.type === 'collection') found.push(record as never);
			Object.values(record).forEach(visit);
		};
		visit(parseMarkdown(serie.statement));
		expect(found.map((n) => n.spec?.sizeCm).sort()).toEqual([3, 5]);
		expect(serie.solution).toMatch(/^\s*☑\s*$/m);
	});

	it('case choix de porte-monnaie : chaque choix reste un bloc, 10 cm sauf taille donnée', () => {
		const serie = buildSerie(modeles, [{ templateId: 'porte-monnaies', seed: 1 }]);
		const found: { spec: { sizeCm: number | null } | null }[] = [];
		const visit = (node: unknown): void => {
			if (Array.isArray(node)) return node.forEach(visit);
			if (node === null || typeof node !== 'object') return;
			const record = node as Record<string, unknown>;
			if (record.type === 'monnaie') found.push(record as never);
			Object.values(record).forEach(visit);
		};
		visit(parseMarkdown(serie.statement));
		expect(found.map((n) => n.spec?.sizeCm).sort()).toEqual([10, 5]);
	});

	it('plusieurs cases (texte et formule) : toutes à trous, toutes remplies au corrigé', () => {
		const serie = buildSerie(modeles, [{ templateId: 'deux', seed: 1 }]);
		expect(serie.statement).toContain(`s'appelle un ${BLANK_TEXT}.`);
		expect(serie.statement).toContain(`3 + \\text{${BLANK_TEXT}} = 5`);
		expect(serie.solution).toContain("s'appelle un **produit**.");
		expect(serie.solution).toContain('3 + \\mathbf{2} = 5');
	});

	it('carte de cours : recto à l’énoncé, verso au corrigé', () => {
		const serie = buildSerie(modeles, [{ templateId: 'carte', seed: 1 }]);
		expect(serie.statement).toBe('1. Que cherche-t-on quand on étudie une fonction ?');
		expect(serie.solution).toContain('1. Que cherche-t-on quand on étudie une fonction ?');
		expect(serie.solution).toContain('   - ses **variations** ;');
	});
});

/**
 * Consigne d'exercice (validé par David le 2026-11-10) : une seule fois, sur une ligne
 * au-dessus de chaque groupe de questions CONSÉCUTIVES qui la partagent (même texte),
 * aux mêmes places au corrigé ; la numérotation continue d'un groupe à l'autre.
 */
describe('buildSerie — consigne d’exercice, une fois par groupe', () => {
	const avecConsigne = (id: string, exerciseInstruction?: string) =>
		({ ...coefficient, id, exerciseInstruction }) as QuestionTemplate;
	const consignes = new Map([
		['calcule', avecConsigne('calcule', 'Calcule.')],
		['calcule-bis', avecConsigne('calcule-bis', 'Calcule.')],
		['developpe', avecConsigne('developpe', 'Développe.')],
		['sans', avecConsigne('sans')],
		['formule', avecConsigne('formule', 'Calcule ~2x~.')]
	]);
	const serieDe = (...ids: string[]) =>
		buildSerie(
			consignes,
			ids.map((templateId, i) => ({ templateId, seed: i + 1 }))
		);
	/** Blocs de premier niveau, tels que l'écran et le PDF les lisent : texte d'un
	 *  paragraphe (consigne), numéros des questions d'une liste */
	const plan = (texte: string) =>
		parseMarkdown(texte).children.map((n) => {
			if (n.type === 'list') return n.items.map((_item, i) => (n.start ?? 1) + i);
			if (n.type === 'paragraph') {
				return n.children.map((c) => (c.type === 'text' ? c.content : `<${c.type}>`)).join('');
			}
			return n.type;
		});

	it('un groupe : la consigne une fois, au-dessus de la liste, plus dans les questions', () => {
		const serie = serieDe('calcule', 'calcule', 'calcule');
		expect(plan(serie.statement)).toEqual(['Calcule.', [1, 2, 3]]);
		expect(serie.statement.match(/Calcule\./g)).toHaveLength(1);
	});

	it('groupes consécutifs : une consigne au début de chacun, numérotation continue', () => {
		const serie = serieDe('calcule', 'calcule', 'developpe', 'developpe', 'calcule');
		expect(plan(serie.statement)).toEqual([
			'Calcule.',
			[1, 2],
			'Développe.',
			[3, 4],
			'Calcule.',
			[5]
		]);
	});

	it('deux modèles qui ont la même consigne et se suivent : un seul groupe', () => {
		const serie = serieDe('calcule', 'calcule-bis');
		expect(plan(serie.statement)).toEqual(['Calcule.', [1, 2]]);
	});

	it('le corrigé porte les mêmes consignes, aux mêmes places', () => {
		const serie = serieDe('calcule', 'developpe', 'developpe');
		expect(plan(serie.solution)).toEqual(['Calcule.', [1], 'Développe.', [2, 3]]);
	});

	it('une question sans consigne coupe le groupe : la consigne revient après elle', () => {
		const serie = serieDe('calcule', 'sans', 'calcule');
		expect(plan(serie.statement)).toEqual(['Calcule.', [1, 2], 'Calcule.', [3]]);
	});

	it('série sans aucune consigne : une seule liste, comme avant', () => {
		const serie = serieDe('sans', 'sans');
		expect(plan(serie.statement)).toEqual([[1, 2]]);
	});

	it('consigne avec formule maison : écrite en LaTeX', () => {
		const serie = serieDe('formule');
		expect(serie.statement).toMatch(/^Calcule \$[^$~]+\$\.\n\n1\. Donne/);
	});

	it('les cadres de réponse comptent toutes les questions, d’une liste à l’autre', () => {
		const serie = serieDe('calcule', 'developpe', 'calcule');
		expect(questionItems(parseMarkdown(serie.statement))).toHaveLength(3);
	});
});

describe('buildSerie — longues séries', () => {
	it('à partir de l’item 10, le retrait suit la largeur du numéro', () => {
		// 10 graines qui donnent 10 questions différentes
		const graines: number[] = [];
		const vus = new Set<string>();
		for (let g = 1; graines.length < 10; g++) {
			const texte = buildSerie(modeles, [{ templateId: 'coef', seed: g }]).statement;
			if (!vus.has(texte)) {
				vus.add(texte);
				graines.push(g);
			}
		}
		const serie = buildSerie(
			modeles,
			graines.map((seed) => ({ templateId: 'coef', seed }))
		);
		const apres10 = serie.statement.split('\n10. ')[1];
		expect(apres10).toBeDefined();
		expect(
			apres10
				.split('\n')
				.filter((l) => l.trim() !== '')
				.slice(1)
				.every((l) => l.startsWith('    '))
		).toBe(true);
	});
});

describe('buildSerie — erreurs (rien ne doit être écrit)', () => {
	it('modèle introuvable', () => {
		expect(() => buildSerie(modeles, [{ templateId: 'absent', seed: 1 }])).toThrow(/absent/);
	});

	it('génération en échec', () => {
		const casse = {
			...base,
			id: 'casse',
			variations: [{ statement: 'x', variables: [{ name: 'a', expression: 'eval:1/0' }] }]
		} as unknown as QuestionTemplate;
		expect(() =>
			buildSerie(new Map([['casse', casse]]), [{ templateId: 'casse', seed: 1 }])
		).toThrow(/casse/);
	});

	it('deux questions identiques dans une série (graines qui tombent sur le même tirage)', () => {
		expect(() =>
			buildSerie(modeles, [
				{ templateId: 'carte', seed: 1 },
				{ templateId: 'carte', seed: 2 }
			])
		).toThrow(/identiques/);
	});

	it('réponse attendue sans case dans l’énoncé (marqueur d’une autre convention) : refusée', () => {
		const sansCase = {
			...base,
			id: 'sansCase',
			variations: [
				{ statement: 'Calcule $2+3$.', variables: [], blanks: [{ expectedAnswer: '5' }] }
			]
		} as unknown as QuestionTemplate;
		expect(() =>
			buildSerie(new Map([['sansCase', sansCase]]), [{ templateId: 'sansCase', seed: 1 }])
		).toThrow(/sansCase/);
	});

	it('correction générée (mode B) sans étapes rédigées : refusée plutôt qu’ignorée', () => {
		const modeB = {
			...coefficient,
			id: 'modeB',
			variations: [
				{
					...coefficient.variations[0],
					correction: { generatedSteps: { kind: 'arithmetic', expression: '1+{{a}}/100' } }
				}
			]
		} as unknown as QuestionTemplate;
		expect(() =>
			buildSerie(new Map([['modeB', modeB]]), [{ templateId: 'modeB', seed: 1 }])
		).toThrow(/générée|mode B/);
	});

	it('série vide', () => {
		expect(() => buildSerie(modeles, [])).toThrow(/vide/);
	});
});

/**
 * Correction concise / détaillée (ADR 0017), lot 3 (2026-10-11) : la série GARDE
 * ses marqueurs ; la fiche choisit concise ou détaillée À L'IMPRESSION
 * (`correctionForPrint`), et aucun marqueur brut n'arrive à Typst — voir
 * `correction-imprimee.test.ts`. Avant le lot 3, la série figeait la détaillée.
 */
describe('buildSerie — détails de correction', () => {
	const marquee = {
		...base,
		id: 'marquee',
		options: { courseCard: true },
		variations: [
			{
				statement: 'Combien font $1 + 1$ ?',
				correction: {
					steps: ['$x = 1 + 1 \\detail{= 2 \\times 1} = 2$ [car on ajoute]{.rappel}.']
				}
			}
		]
	} as unknown as QuestionTemplate;

	it('les marqueurs sont gardés ; la version imprimée n’en garde aucun', () => {
		const serie = buildSerie(new Map([[marquee.id, marquee]]), [
			{ templateId: 'marquee', seed: 1 }
		]);
		expect(serie.solution).toContain('\\detail{');
		expect(serie.solution).toContain('{.rappel}');
		const detailed = correctionForPrint(serie.solution, 'detailed');
		expect(detailed).not.toContain('\\detail');
		expect(detailed).toContain('2 \\times 1');
		const concise = correctionForPrint(serie.solution, 'concise');
		expect(concise).not.toContain('2 \\times 1');
		expect(concise).not.toContain('car on ajoute');
	});
});

// Fonctions déclarées par un modèle (`shared.genericFunctions`) : chaque question garde
// SES fonctions (décision du 2026-10-03). Les formules maison `~…~` sont converties en
// LaTeX au moment de figer la série, avec la liste du modèle de la question ; le LaTeX
// n'est plus relu par l'écran ni par le PDF, la liste de l'exercice devient inutile.
// Avant : une seule liste pour l'exercice (union des modèles) → `P` déclaré par un
// modèle devenait une fonction dans TOUTES les questions de la série.
describe('buildSerie — chaque question garde ses fonctions déclarées', () => {
	const derivee = {
		...base,
		id: 'derivee',
		shared: { genericFunctions: ['P'] },
		variations: [
			{ statement: "Si $P(x)=x^2$, alors ~P'(2)~ vaut $?$.", blanks: [{ expectedAnswer: '4' }] }
		]
	} as unknown as QuestionTemplate;
	// `P` est ici un prix, `P(1+t)` un PRODUIT : le modèle ne déclare aucune fonction
	const prix = {
		...base,
		id: 'prix',
		variations: [
			{
				statement: 'Le prix augmenté vaut ~P(1+t)~ ; on note ~~P(1+t)=P+Pt~~ et \\~ reste.',
				correction: { steps: ['Développer ~P(1+t)~.'] }
			}
		],
		options: { courseCard: true }
	} as unknown as QuestionTemplate;
	const modeles = new Map([
		['derivee', derivee],
		['prix', prix]
	]);

	/** Ce que l'écran et le PDF affichent : chaque formule lue avec la liste de l'exercice */
	function rendu(texte: string, liste: string[] | undefined): string[] {
		const formules: string[] = [];
		const visite = (noeud: unknown): void => {
			if (!noeud || typeof noeud !== 'object') return;
			const n = noeud as { type?: string; expression?: string; syntax?: 'latex' | 'custom' };
			if ((n.type === 'math-inline' || n.type === 'math-block') && n.expression && n.syntax) {
				formules.push(expressionToRawLatex(n.expression, n.syntax, genericFunctionsConfig(liste)));
			}
			for (const valeur of Object.values(noeud)) {
				if (Array.isArray(valeur)) valeur.forEach(visite);
				else if (valeur && typeof valeur === 'object') visite(valeur);
			}
		};
		visite(parseMarkdown(texte));
		return formules;
	}

	const produit = (expr: string) => toLatex(parseCustomSafe(expr).ast!);

	it('le modèle qui ne déclare rien garde son produit, celui qui déclare garde sa fonction', () => {
		const serie = buildSerie(modeles, [
			{ templateId: 'derivee', seed: 1 },
			{ templateId: 'prix', seed: 1 }
		]);
		// La série ne porte aucune liste de fonctions : le figé est déjà en LaTeX, lu
		// comme l'écran et le PDF le lisent, sans liste (`serie.genericFunctions`
		// n'existe pas, l'appel passait déjà `undefined`)
		const formules = rendu(serie.statement, undefined);
		// Question 1 : P' se lit comme la dérivée de la fonction P
		expect(formules).toContain("P'\\left( 2 \\right)");
		// Question 2 : P(1+t) reste un produit (espace de produit, pas d'appel)
		expect(formules).toContain(produit('P(1+t)'));
		expect(formules).toContain(produit('P(1+t)=P+Pt'));
	});

	it('plus aucune formule maison dans le figé : tout est en LaTeX, délimiteurs conservés', () => {
		const serie = buildSerie(modeles, [
			{ templateId: 'derivee', seed: 1 },
			{ templateId: 'prix', seed: 1 }
		]);
		for (const texte of [serie.statement, serie.solution]) {
			const formules: string[] = [];
			const visite = (noeud: unknown): void => {
				if (!noeud || typeof noeud !== 'object') return;
				const n = noeud as { type?: string; syntax?: string };
				if (n.type === 'math-inline' || n.type === 'math-block') formules.push(n.syntax ?? '');
				for (const v of Object.values(noeud)) {
					if (Array.isArray(v)) v.forEach(visite);
					else if (v && typeof v === 'object') visite(v);
				}
			};
			visite(parseMarkdown(texte));
			expect(formules.length).toBeGreaterThan(0);
			expect(formules.every((s) => s === 'latex')).toBe(true);
		}
		// Bloc maison → bloc LaTeX ; tilde échappé laissé tel quel
		expect(serie.statement).toContain(`$$${produit('P(1+t)=P+Pt')}$$`);
		expect(serie.statement).toContain('\\~ reste');
	});

	it('la liste de l’exercice devient inutile : aucune clé `genericFunctions`', () => {
		const serie = buildSerie(modeles, [
			{ templateId: 'derivee', seed: 1 },
			{ templateId: 'prix', seed: 1 }
		]);
		expect(serie).not.toHaveProperty('genericFunctions');
	});

	it('formule maison illisible : refusée (elle s’afficherait en rouge dans la fiche)', () => {
		const casse = {
			...base,
			id: 'illisible',
			options: { courseCard: true },
			variations: [{ statement: 'Voir ~2+*3~.', correction: { steps: ['ok'] } }]
		} as unknown as QuestionTemplate;
		expect(() =>
			buildSerie(new Map([['illisible', casse]]), [{ templateId: 'illisible', seed: 1 }])
		).toThrow(/illisible.*2\+\*3/);
	});
});

// Longueurs de segments, lot 5 : la série fige les formules maison avec le sens de `AB`
// résolu pour l'instance (longueur par défaut, produit si le modèle le déclare)
describe('buildSerie — sens de AB (longueurs de segments)', () => {
	const pythagore = (capitalPairs?: 'length' | 'product') =>
		({
			...base,
			shared: capitalPairs ? { capitalPairs } : undefined,
			id: `pythagore-${capitalPairs ?? 'defaut'}`,
			variations: [
				{
					statement: 'Dans le triangle ~ABC~, on a ~AB^2=AC^2+BC^2~. Combien vaut $?$ ?',
					blanks: [{ expectedAnswer: '5' }]
				}
			]
		}) as unknown as QuestionTemplate;

	it('longueur (géométrie) : AB^2 et ABC écrits sans espace entre les points', () => {
		const template = pythagore();
		const serie = buildSerie(new Map([[template.id, template]]), [
			{ templateId: template.id, seed: 1 }
		]);
		expect(serie.statement).toContain('$ABC$');
		expect(serie.statement).toContain('AB^2 = AC^2 + BC^2');
	});

	it('produit (déclaré) : l’écriture d’avant', () => {
		const template = pythagore('product');
		const serie = buildSerie(new Map([[template.id, template]]), [
			{ templateId: template.id, seed: 1 }
		]);
		expect(serie.statement).toContain('A B^2');
	});
});

// Réglage « Espaces dès 4 chiffres » (E2, option C) : la fiche écrit comme l'écran
describe('buildSerie — espaces de groupement du modèle', () => {
	const numeration = (spacesFromFourDigits: boolean) =>
		({
			...base,
			id: 'numeration',
			options: spacesFromFourDigits ? { constraints: { spacesFromFourDigits: true } } : {},
			variations: [
				{
					statement: 'Calcule $7\\times1000+900$ et ~2000+0.1234~.\n\n$$?$$',
					variables: [],
					blanks: [{ expectedAnswer: '7900' }],
					correction: { steps: ['On trouve $7900$.'] }
				}
			]
		}) as unknown as QuestionTemplate;

	it('modèle réglé : espaces dès 4 chiffres, dans les formules seulement, point gardé', () => {
		const serie = buildSerie(new Map([['numeration', numeration(true)]]), [
			{ templateId: 'numeration', seed: 1 }
		]);
		expect(serie.statement).toContain('$7\\times1\\,000+900$');
		expect(serie.statement).toContain('$2\\,000 + 0.123\\,4$');
		expect(serie.solution).toContain('\\mathbf{7\\,900}');
		expect(serie.solution).toContain('On trouve $7\\,900$.');
	});

	it('modèle non réglé : rien n’est ajouté (le rendu applique le BIPM)', () => {
		const serie = buildSerie(new Map([['numeration', numeration(false)]]), [
			{ templateId: 'numeration', seed: 1 }
		]);
		expect(serie.statement).toContain('$7\\times1000+900$');
		expect(serie.solution).toContain('\\mathbf{7900}');
	});
});
