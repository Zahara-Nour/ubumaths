/**
 * Bloc ```schema-barres — nombres à écrire par l'élève (outil n° 32, phase 0 :
 * `docs/wip/outil-schema-barres-progress.md` § 2, validée par David le 2026-11-30)
 *
 * `?12` = valeur cachée (une case, réponse 12) ; `?` seul = l'inconnue, dessinée « ? ».
 * `??` = valeur cachée masquée (énoncé d'évaluation : la réponse ne part pas au navigateur).
 */

import { describe, expect, it } from 'vitest';
import {
	findSchemasBarresACompleter,
	parseSchemaBarresContent
} from '#lib/ubumark/parser/schema-barres-parser.ts';
import { buildSchemaBarresScene } from '#lib/ubumark/utils/schema-barres-scene.ts';
import { generateSchemaBarresTypst } from '#lib/ubumark/generators/schema-barres-typst.ts';

const parse = (...lines: string[]) => parseSchemaBarresContent(lines.join('\n'));

function spec(...lines: string[]) {
	const node = parse(...lines);
	expect(node.errors).toEqual([]);
	if (node.spec === null) throw new Error('spec attendue');
	return node.spec;
}

describe('schéma à compléter — analyse', () => {
	it('part, accolade et total : une case par valeur cachée, dans l’ordre de lecture', () => {
		const s = spec('Tom : ?', 'Léa : ? ; ?12', 'total : ?84');
		expect(s.cases).toEqual(['12', '84']);
		const lea = s.bars[1].segments[1];
		expect(lea.label).toBe('12');
		expect(lea.case).toEqual({ rank: 0, value: '12', after: '' });
		expect(s.totalCase).toEqual({ rank: 1, value: '84', after: '' });
		expect(s.total).toBe('84');
		// L'inconnue reste un texte
		expect(s.bars[0].segments[0]).toEqual({ label: '?', length: 1, missing: false });
	});

	it('ordre de lecture : parts de gauche à droite, puis l’accolade de la barre, puis le total', () => {
		const s = spec('total : ?320 €', 'Or : ?70 (2) ; ? = ?150', 'Argent : -?80 ; ?5');
		expect(s.cases).toEqual(['70', '150', '80', '5', '320']);
		expect(s.bars[0].braceCase).toEqual({ rank: 1, value: '150', after: '' });
		expect(s.bars[1].segments[0]).toMatchObject({ missing: true, case: { rank: 2 } });
		expect(s.totalCase).toEqual({ rank: 4, value: '320', after: ' €' });
		expect(s.total).toBe('320 €');
	});

	it('accolade partielle, texte après le nombre, décimal, milliers', () => {
		const s = spec('Léa : ? ; [? ; ?] = ?48 billes', 'Tom : ?2,5 ; ?1 000 €');
		expect(s.bars[0].braceCase).toEqual({ rank: 0, value: '48', after: ' billes' });
		expect(s.bars[0].brace).toBe('48 billes');
		expect(s.cases).toEqual(['48', '2,5', '1 000']);
		expect(s.bars[1].segments[1].case?.after).toBe(' €');
	});

	it('`??` : case masquée, sans réponse', () => {
		const s = spec('Tom : ? ; ?? €', 'total : ??');
		expect(s.cases).toEqual(['', '']);
		expect(s.bars[0].segments[1].case).toEqual({ rank: 0, value: '', after: ' €' });
	});

	it('`case: N` et `solution: oui` : lus, jamais pris pour des barres', () => {
		const node = parse('Tom : ?12', 'case: 3', 'solution: oui');
		expect(node.errors).toEqual([]);
		expect(node.caseIndex).toBe(3);
		expect(node.solution).toBe(true);
		expect(node.spec?.bars).toHaveLength(1);
	});

	it('sans valeur cachée : rien ne change (aucune case)', () => {
		const s = spec('Or : ? (4) ; 70 (2)', 'total : 320 €');
		expect(s.cases).toEqual([]);
		expect(s.totalCase).toBeUndefined();
	});

	it('erreurs : `?` suivi d’autre chose qu’un nombre, trop de cases, `case:` sans valeur cachée', () => {
		expect(parse('Tom : ?abc').errors).toEqual([
			'Ligne 1 : « ?abc » : après « ? », un nombre à trouver (ex. ?12), ou « ? » seul pour l’inconnue'
		]);
		expect(parse('A : ?1 ; ?2 ; ?3', 'B : ?4 ; ?5 ; ?6', 'C : ?7 ; ?8 = ?9').errors).toEqual([
			'Ligne 3 : au plus 8 nombres à écrire par schéma'
		]);
		expect(parse('Tom : ?', 'case: 0').errors).toEqual([
			'Ligne 2 : « case » sans nombre à écrire : cache un nombre, ex. ?12'
		]);
		expect(parse('Tom : ?2', 'solution: peut-être').errors).toEqual([
			'Ligne 2 : solution « peut-être » : choisis oui ou non'
		]);
	});
});

describe('schéma à compléter — repérage dans un énoncé', () => {
	it('seuls les blocs à valeur cachée, en retrait ou cités marqués', () => {
		const text = [
			'```schema-barres',
			'Tom : ?',
			'```',
			'',
			'```schema-barres',
			'Tom : ? ; ?12',
			'```',
			'',
			'> ```schema-barres',
			'> Tom : ?3',
			'> ```'
		].join('\n');
		const found = findSchemasBarresACompleter(text);
		expect(found.map((b) => [b.startIndex, b.nested, b.closed])).toEqual([
			[4, false, true],
			[8, true, true]
		]);
		expect(found[0].body).toEqual(['Tom : ? ; ?12']);
	});
});

describe('schéma à compléter — scène', () => {
	const s = () => spec('Tom : ?', 'Léa : ? ; ?12', 'total : ?84 €');

	it('cases vides par défaut : un cadre par valeur cachée, son texte après, aucun nombre écrit', () => {
		const scene = buildSchemaBarresScene(s());
		expect(scene.cases.map((c) => c.rank)).toEqual([0, 1]);
		expect(scene.texts.map((t) => t.text)).not.toContain('12');
		expect(scene.texts.map((t) => t.text)).not.toContain('84 €');
		// Le « € » du total reste écrit, à droite de la case
		const euro = scene.texts.find((t) => t.text === '€');
		const total = scene.cases[1];
		expect(euro).toBeDefined();
		expect(euro && euro.x >= total.x + total.width).toBe(true);
		// La case de la part de Léa est dans sa part
		const part = scene.rects[2];
		const box = scene.cases[0];
		expect(box.x).toBeGreaterThanOrEqual(part.x);
		expect(box.x + box.width).toBeLessThanOrEqual(part.x + part.width);
	});

	it('cases remplies : les valeurs écrites à la place des cadres, rang gardé', () => {
		const scene = buildSchemaBarresScene(s(), { fill: ['12', '84'] });
		expect(scene.cases).toEqual([]);
		const filled = scene.texts.filter((t) => t.caseRank !== undefined);
		expect(filled.map((t) => [t.text, t.caseRank])).toEqual([
			['12', 0],
			['84 €', 1]
		]);
	});

	it('une part trop courte pour sa case : la plus longue barre s’allonge, l’échelle reste commune', () => {
		const scene = buildSchemaBarresScene(spec('A : ? (10)', 'B : ?3 (0,5)'));
		const [a, b] = [scene.rects[0], scene.rects[1]];
		expect(b.width).toBeGreaterThanOrEqual(scene.cases[0].width);
		expect(a.width / b.width).toBeCloseTo(20);
	});
});

describe('schéma à compléter — PDF', () => {
	it('énoncé : un cadre vide, jamais la réponse ; corrigé (`solution: oui`) : la valeur', () => {
		const blank = generateSchemaBarresTypst(parse('Tom : ? ; ?12', 'total : ?84'));
		expect(blank).not.toContain('"12"');
		expect(blank).not.toContain('"84"');
		expect(blank).toMatch(/rect\(/);
		const filled = generateSchemaBarresTypst(
			parse('Tom : ? ; ?12', 'total : ?84', 'solution: oui')
		);
		expect(filled).toContain('"12"');
		expect(filled).toContain('"84"');
	});
});

describe('schéma à compléter — revue (outil n° 32)', () => {
	it('`?{{if:…}}` d’un modèle publié (parts en nombre variable) : jamais un nombre caché', () => {
		const text = ['```schema-barres', 'Tom : ? ; ? ; ?{{if:n>3| ; ?|}}', '```'].join('\n');
		expect(findSchemasBarresACompleter(text)).toEqual([]);
	});

	it('`?{{a}}` non résolu : repéré (le générateur en fera une case)', () => {
		const text = ['```schema-barres', 'Tom : ? ; ?{{a}}', '```'].join('\n');
		expect(findSchemasBarresACompleter(text)).toHaveLength(1);
	});

	it('valeur tirée qui n’est pas un nombre (`?-5`, `?\\dfrac{3}{2}`) : repérée et refusée', () => {
		for (const line of ['Tom : ? ; ?-5', 'Tom : ? ; ?\\dfrac{3}{2}']) {
			expect(
				findSchemasBarresACompleter(['```schema-barres', line, '```'].join('\n'))
			).toHaveLength(1);
			expect(parse(line).errors[0]).toMatch(/après « \? », un nombre à trouver/);
		}
	});

	it('milliers séparés par une espace insécable : un seul nombre, masqué en entier', () => {
		for (const space of [' ', ' ']) {
			expect(spec(`A : ?1${space}000`).cases).toEqual([`1${space}000`]);
		}
	});

	it('nombres écrits à la française : virgule, espaces fines du LaTeX', () => {
		const s = spec('A : ?2.5 ; ?3');
		expect(s.bars[0].segments[0].label).toBe('2,5');
		const scene = buildSchemaBarresScene(s, { fill: ['2{,}5', '58\\,578'] });
		expect(scene.texts.filter((t) => t.caseRank !== undefined).map((t) => t.text)).toEqual([
			'2,5',
			'58 578'
		]);
	});
});
