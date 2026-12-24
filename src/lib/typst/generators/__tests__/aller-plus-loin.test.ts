/**
 * Fiche « Pour aller plus loin » (ADR 0041, amendé le 2026-12-24) : la mention
 * « Facultatif : pas exigible cette année » s'imprime en tête des énoncés, dans
 * tous les styles, copie du prof comprise (c'est elle qu'on photocopie), même
 * sous un titre libre. Réponses et corrigé : pas de mention.
 */
import { describe, expect, it } from 'vitest';
import { WorksheetGenerator, type WorksheetPdfMode } from '../worksheet-generator';
import { DEFAULT_TEMPLATE_IDS } from '../../templates/default-templates';
import type { InstanceData, WorksheetRow } from '#lib/types/worksheets.ts';

const INSTANCE: InstanceData = {
	exercises: [
		{
			exercise_id: 'ex-1',
			title: null,
			position: 1,
			parameters: {},
			statement: 'ENONCETEMOIN',
			solution: 'Une correction.'
		}
	]
};

const MENTION = 'Facultatif : pas exigible cette année';

function sheet(
	category: string | null,
	options: {
		styleId?: string | null;
		language?: 'fr' | 'en';
		mode?: WorksheetPdfMode;
		customTitle?: boolean;
	} = {}
): string {
	const { styleId = null, language = 'fr', mode = 'worksheet', customTitle = false } = options;
	const worksheet = {
		id: 'w',
		title: 'Suites',
		description: null,
		type: 'worksheet',
		category,
		custom_title: customTitle,
		classifications: [{ node_id: 'n1', name: 'Suites', kind: 'notion', position: 0 }],
		config: { language },
		grades: ['1_SPE'],
		style_id: styleId,
		estimated_duration_minutes: null,
		total_points: null
	} as unknown as WorksheetRow;
	return new WorksheetGenerator({ language }, undefined, { mode }).generate({
		worksheet,
		instance: INSTANCE
	}).typstContent;
}

describe('mention « Facultatif » de la fiche « Pour aller plus loin »', () => {
	it.each([
		['Fiche élève', null],
		['2 colonnes - paysage', DEFAULT_TEMPLATE_IDS.studentStyleLandscape]
	])('style « %s » : la mention, une fois, avant le premier énoncé', (_nom, styleId) => {
		const typst = sheet('going_further', { styleId });
		expect(typst.split(MENTION)).toHaveLength(2);
		expect(typst.indexOf(MENTION)).toBeLessThan(typst.indexOf('ENONCETEMOIN'));
	});

	it('titre libre : la mention reste', () => {
		expect(sheet('going_further', { customTitle: true })).toContain(MENTION);
	});

	it('fiche en anglais : mention anglaise seule', () => {
		const typst = sheet('going_further', { language: 'en' });
		expect(typst).toContain('Optional: not required this year');
		expect(typst).not.toContain(MENTION);
	});

	it.each(['technical_practice', 'applications', 'automatisms', 'review', null])(
		'catégorie %s : aucune mention',
		(category) => {
			expect(sheet(category)).not.toContain('Facultatif');
		}
	);

	it.each(['answers', 'correction'] as const)('PDF « %s » : aucune mention', (mode) => {
		expect(sheet('going_further', { mode })).not.toContain('Facultatif');
	});
});
