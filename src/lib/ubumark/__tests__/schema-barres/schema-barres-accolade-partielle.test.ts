/**
 * Bloc ```schema-barres — accolade sur une partie de barre (outil n° 33, phase 0 :
 * `docs/wip/outil-schema-barres-progress.md` § 1, validée par David le 2026-11-30)
 *
 * `Léa : ? ; [? ; ?] = 48` : l'accolade couvre les seuls segments entre crochets.
 */

import { describe, expect, it } from 'vitest';
import { parseSchemaBarresContent } from '#lib/ubumark/parser/schema-barres-parser.ts';
import { buildSchemaBarresScene } from '#lib/ubumark/utils/schema-barres-scene.ts';

const parse = (...lines: string[]) => parseSchemaBarresContent(lines.join('\n'));

function scene(...lines: string[]) {
	const node = parse(...lines);
	expect(node.errors).toEqual([]);
	if (node.spec === null) throw new Error('spec attendue');
	return buildSchemaBarresScene(node.spec);
}

/** Abscisses extrêmes d'une accolade horizontale */
function braceSpan(points: { x: number }[]) {
	const xs = points.map((p) => p.x);
	return { from: Math.min(...xs), to: Math.max(...xs) };
}

describe('accolade partielle — analyse', () => {
	it('crochets : segments couverts (rangs inclus), crochets retirés des étiquettes', () => {
		const node = parse('Tom : ?', 'Léa : ? ; [? ; ?] = 48');
		expect(node.errors).toEqual([]);
		const lea = node.spec?.bars[1];
		expect(lea?.brace).toBe('48');
		expect(lea?.braceSegments).toEqual({ from: 1, to: 2 });
		expect(lea?.segments.map((s) => s.label)).toEqual(['?', '?', '?']);
	});

	it('crochets au début, autour d’un seul segment, avec longueur ou partie manquante', () => {
		expect(parse('A : [? ; ?] ; ? = 30').spec?.bars[0].braceSegments).toEqual({ from: 0, to: 1 });
		expect(parse('A : ? ; [?] ; ? = 16').spec?.bars[0].braceSegments).toEqual({ from: 1, to: 1 });
		const bronze = parse('Bronze : ? (2,5) ; [-80 (1,5)] = 80').spec?.bars[0];
		expect(bronze?.braceSegments).toEqual({ from: 1, to: 1 });
		expect(bronze?.segments[1]).toEqual({ label: '80', length: 1.5, missing: true });
	});

	it('sans crochets : accolade sous toute la barre, comme avant (aucun rang)', () => {
		const bar = parse('A : P (3) ; A (2) = 9 €').spec?.bars[0];
		expect(bar?.brace).toBe('9 €');
		expect(bar && 'braceSegments' in bar).toBe(false);
	});

	it('crochets dans le texte de l’accolade : ni crochets d’accolade partielle, ni erreur', () => {
		const bar = parse('B : ? ; ? = 48 [€]').spec?.bars[0];
		expect(bar?.brace).toBe('48 [€]');
		expect(bar && 'braceSegments' in bar).toBe(false);
		expect(parse('B : ? ; ? = [0 ; 1]').errors).toEqual([]);
		expect(parse('B : ? ; [?] = [0 ; 1]').spec?.bars[0].braceSegments).toEqual({ from: 1, to: 1 });
	});

	it('erreurs : crochet non fermé ou orphelin', () => {
		expect(parse('A : ? ; [? ; ? = 4').errors).toEqual([
			'Ligne 1 : crochet non fermé : entoure les parts de l’accolade, ex. ? ; [? ; ?] = 48'
		]);
		expect(parse('A : ? ; ?] = 4').errors).toEqual([
			'Ligne 1 : crochet non fermé : entoure les parts de l’accolade, ex. ? ; [? ; ?] = 48'
		]);
	});

	it('erreur : deux paires de crochets (une seule accolade par barre)', () => {
		expect(parse('A : [?] ; [?] = 4').errors).toEqual([
			'Ligne 1 : une seule paire de crochets par barre (une seule accolade)'
		]);
	});

	it('erreur : crochets sans `= texte`', () => {
		expect(parse('A : ? ; [? ; ?]').errors).toEqual([
			'Ligne 1 : crochets sans accolade : écris le texte après la barre, ex. ? ; [? ; ?] = 48'
		]);
	});

	it('erreur : crochets vides', () => {
		expect(parse('A : ? ; [] = 4').errors).toEqual([
			'Ligne 1 : crochets vides : mets entre crochets les parts de l’accolade'
		]);
	});

	it('erreur : `=` dans les crochets', () => {
		expect(parse('A : ? ; [? ; ? = 48]').errors).toEqual([
			'Ligne 1 : « = » dans les crochets : écris-le après, ex. ? ; [? ; ?] = 48'
		]);
	});

	it('erreur : crochet au milieu d’un segment', () => {
		expect(parse('A : ? [4] = 4').errors).toEqual([
			'Ligne 1 : les crochets entourent des parts entières, ex. ? ; [? ; ?] = 48'
		]);
	});
});

describe('accolade partielle — scène', () => {
	it('l’accolade couvre les seuls segments entre crochets, texte centré dessous', () => {
		const s = scene('Tom : ?', 'Léa : ? ; [? ; ?] = 48');
		const lea = s.rects.slice(1);
		expect(s.braces).toHaveLength(1);
		const span = braceSpan(s.braces[0].points);
		expect(span.from).toBeCloseTo(lea[1].x);
		expect(span.to).toBeCloseTo(lea[2].x + lea[2].width);
		const text = s.texts.find((t) => t.kind === 'brace');
		expect(text?.text).toBe('48');
		expect(text?.x).toBeCloseTo((span.from + span.to) / 2);
	});

	it('partie manquante entre crochets : accolade sous les pointillés', () => {
		const s = scene('Argent : ? (4)', 'Bronze : ? (2,5) ; [-80 (1,5)] = 80');
		const dashed = s.rects.find((r) => r.dashed);
		if (!dashed) throw new Error('pointillés attendus');
		const span = braceSpan(s.braces[0].points);
		expect(span.from).toBeCloseTo(dashed.x);
		expect(span.to).toBeCloseTo(dashed.x + dashed.width);
	});

	it('crochets au début : accolade depuis le début de la barre', () => {
		const s = scene('A : [? ; ?] ; ? = 30');
		const span = braceSpan(s.braces[0].points);
		expect(span.from).toBeCloseTo(s.rects[0].x);
		expect(span.to).toBeCloseTo(s.rects[1].x + s.rects[1].width);
	});
});
