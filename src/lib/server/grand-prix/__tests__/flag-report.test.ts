import { describe, it, expect } from 'vitest';
import { composeFlagReport, templateEditorHref } from '#lib/server/grand-prix/flag-report.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';

const TEMPLATE = '0a11f0e0-0000-4000-8000-00000000f702';
const RACE = '0a11f0e0-0000-4000-8000-00000000f703';

function instance(overrides: Partial<QuestionInstance> = {}): QuestionInstance {
	return {
		templateId: TEMPLATE,
		statement: 'Combien font $$3+4$$ ? {{blank:0}}',
		title: 'Somme de deux entiers',
		grades: ['6'],
		level: 1,
		generatedAt: '2026-12-12T08:00:00.000Z',
		seed: 99,
		selectedVariationIndex: 1,
		resolvedVariables: [
			{ name: 'a', value: '3' },
			{ name: 'b', value: '4' }
		],
		blanks: [{ expectedAnswer: '7' }],
		...overrides
	} as QuestionInstance;
}

const question = (overrides: Partial<QuestionInstance> = {}) => ({
	raceId: RACE,
	raceTitle: 'Automatismes',
	questionPosition: 4,
	templateId: TEMPLATE,
	seed: 1234,
	instance: instance(overrides)
});

describe('Grand Prix : rapport d’une question signalée', () => {
	it('tout ce qu’il faut pour rejouer la question, sans nommer d’élève', () => {
		const report = composeFlagReport(question());
		expect(report.title).toBe('Grand Prix : question signalée — Somme de deux entiers');
		expect(report.description).toContain('Graine : 1234');
		expect(report.description).toContain('Variation : 1');
		expect(report.description).toContain(templateEditorHref(TEMPLATE));
		expect(report.description).toContain('Combien font $$3+4$$');
		expect(report.description).toContain('1. 7');
		expect(report.description).toContain('a = 3');
		expect(report.description).toContain('Course : Automatismes (rang 4)');
		expect(report.context).toEqual({
			source: 'grand_prix',
			raceId: RACE,
			questionPosition: 4,
			templateId: TEMPLATE,
			templateHref: `/dashboard/teacher/contenu/templates/${TEMPLATE}`,
			seed: 1234,
			variation: 1
		});
	});

	it('la graine vient de la ligne tirée, pas de l’instance', () => {
		const report = composeFlagReport(question({ seed: 5 }));
		expect(report.description).toContain('Graine : 1234');
		expect(report.description).not.toContain('Graine : 5');
	});

	it('bornes de la base : titre ≤ 170 (la base ajoute le nombre d’élèves), description ≤ 5 000', () => {
		const report = composeFlagReport(
			question({
				title: 'T'.repeat(400),
				statement: 'x'.repeat(10_000) as QuestionInstance['statement'],
				resolvedVariables: Array.from({ length: 200 }, (_, i) => ({
					name: `v${i}`,
					value: 'y'.repeat(500)
				}))
			})
		);
		expect(report.title.length).toBeLessThanOrEqual(170);
		expect(report.description.length).toBeLessThanOrEqual(5_000);
		expect(report.description.length).toBeGreaterThanOrEqual(20);
	});

	it('modèle sans titre, sans case, sans variation', () => {
		const report = composeFlagReport(
			question({
				title: '  ',
				blanks: [],
				selectedVariationIndex: undefined,
				resolvedVariables: undefined
			})
		);
		expect(report.title).toContain('Modèle sans titre');
		expect(report.description).toContain('(aucune case)');
		expect(report.description).toContain('Variation : non précisée');
		expect(report.context.variation).toBeNull();
	});
});
