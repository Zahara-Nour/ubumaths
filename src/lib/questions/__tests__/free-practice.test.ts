/**
 * Travail libre : tirage d'une série de 10 questions dans une notion
 * (chantier `travail-libre`, PR 2, comportements validés par David le 2026-11-30).
 */
import { describe, expect, it } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import type { CatalogueNode } from '#lib/questions/catalogue.ts';
import { createRandomSource } from '#lib/utils/random.ts';
import { parseSeriesLink } from '#lib/validation/series.ts';
import { practiceReturn } from '#lib/navigation/return-links.ts';
import {
	drawFreePracticeItems,
	freePracticeHref,
	freePracticeLength,
	isCatalogueLink,
	practiceBranches,
	previousGrades
} from '../free-practice.ts';

const UUID = (n: number) => `00000000-0000-4000-8000-${String(n).padStart(12, '0')}`;

function modele(n: number, level: number, extra: Partial<QuestionTemplate> = {}): QuestionTemplate {
	return { id: UUID(n), title: `m${n}`, level, ...extra } as unknown as QuestionTemplate;
}

function modeles(count: number): QuestionTemplate[] {
	// Difficultés volontairement dans le désordre
	return Array.from({ length: count }, (_, i) => modele(i + 1, ((i * 7) % 5) + 1));
}

const total = (items: { quantity: number }[]) => items.reduce((s, i) => s + i.quantity, 0);

describe('drawFreePracticeItems', () => {
	it('10 modèles ou plus : 10 modèles différents, une question chacun', () => {
		const items = drawFreePracticeItems(modeles(25), createRandomSource(1));
		expect(items).toHaveLength(10);
		expect(new Set(items.map((i) => i.templateId)).size).toBe(10);
		expect(items.every((i) => i.quantity === 1)).toBe(true);
	});

	it('des plus faciles aux plus difficiles', () => {
		const templates = modeles(25);
		const level = new Map(templates.map((t) => [t.id, t.level]));
		const items = drawFreePracticeItems(templates, createRandomSource(2));
		const levels = items.map((i) => level.get(i.templateId)!);
		expect(levels).toEqual([...levels].sort((a, b) => a - b));
	});

	it('entre 4 et 9 modèles : tous pris, répétés à parts presque égales, 10 questions', () => {
		const items = drawFreePracticeItems(modeles(4), createRandomSource(3));
		expect(items).toHaveLength(4);
		expect(total(items)).toBe(10);
		expect(items.map((i) => i.quantity).sort()).toEqual([2, 2, 3, 3]);

		const sept = drawFreePracticeItems(modeles(7), createRandomSource(4));
		expect(total(sept)).toBe(10);
		expect(Math.max(...sept.map((i) => i.quantity))).toBe(2);
	});

	it('moins de 4 modèles : série plus courte, 3 questions par modèle', () => {
		expect(total(drawFreePracticeItems(modeles(3), createRandomSource(5)))).toBe(9);
		expect(total(drawFreePracticeItems(modeles(1), createRandomSource(5)))).toBe(3);
		expect(freePracticeLength(2)).toBe(6);
		expect(freePracticeLength(4)).toBe(10);
	});

	it('aucun modèle : aucune ligne', () => {
		expect(drawFreePracticeItems([], createRandomSource(6))).toEqual([]);
	});

	it('tirage neuf : deux lancements ne prennent pas les mêmes modèles', () => {
		const templates = modeles(40);
		const a = drawFreePracticeItems(templates, createRandomSource(7)).map((i) => i.templateId);
		const b = drawFreePracticeItems(templates, createRandomSource(8)).map((i) => i.templateId);
		expect(a).not.toEqual(b);
	});
});

describe('freePracticeHref', () => {
	it('lance la forme choisie, sans graine, et dit d’où vient la série', () => {
		const items = drawFreePracticeItems(modeles(12), createRandomSource(9));
		const href = freePracticeHref(items, 'typing');
		const url = new URL(href, 'http://localhost');
		expect(url.pathname).toBe('/automaths/test');
		expect(url.searchParams.get('mode')).toBe('typing');
		expect(url.searchParams.has('graine')).toBe(false);
		expect(practiceReturn(url.searchParams).href).toBe('/automaths');
		const parsed = parseSeriesLink(url.searchParams);
		expect(parsed).toEqual({ success: true, lines: items });
	});
});

describe('isCatalogueLink', () => {
	it('un ancien lien à réglages vise le catalogue ; /automaths seul, non', () => {
		expect(isCatalogueLink(new URLSearchParams('niveau=6&notion=n-1'))).toBe(true);
		expect(isCatalogueLink(new URLSearchParams('q=fractions'))).toBe(true);
		expect(isCatalogueLink(new URLSearchParams(''))).toBe(false);
		expect(isCatalogueLink(new URLSearchParams('utm_source=x'))).toBe(false);
	});
});

describe('practiceBranches', () => {
	const ARBRE: CatalogueNode[] = [
		{ id: 'b', kind: 'branch', name: 'Nombres', parent_id: null, position: 0 },
		{ id: 'n6', kind: 'notion', name: 'Décimaux', parent_id: 'b', position: 0 },
		{ id: 'n5', kind: 'notion', name: 'Relatifs', parent_id: 'b', position: 1 }
	];

	it('le niveau seul : les notions des autres années n’y sont pas', () => {
		const templates = [
			modele(1, 1, { grades: ['6'], classification_node_id: 'n6' }),
			modele(2, 1, { grades: ['5'], classification_node_id: 'n5' })
		];
		const branches = practiceBranches(templates, ARBRE, '5');
		expect(branches.map((b) => b.notions.map((n) => n.name))).toEqual([['Relatifs']]);
	});
});

describe('previousGrades', () => {
	it('années d’avant, la plus proche en tête', () => {
		expect(previousGrades('4').slice(0, 2)).toEqual(['5', '6']);
		expect(previousGrades('CP')).toEqual([]);
	});
});
