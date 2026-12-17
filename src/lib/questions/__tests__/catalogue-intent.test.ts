/**
 * Filtre « Intention » du catalogue (ADR 0057, phase 0 du journal
 * `intention-modele`, § 6, validée par David le 2026-12-16)
 */
import { describe, it, expect } from 'vitest';
import {
	filterTemplatesByIntent,
	intentFilterLabel,
	isIntentFilter
} from '#lib/questions/catalogue-intent.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';

function modele(id: string, options?: Record<string, unknown>): QuestionTemplate {
	return { id, title: `Modèle ${id}`, options } as QuestionTemplate;
}

const TEMPLATES = [
	modele('app'),
	modele('cours', { intent: 'course' }),
	modele('ancien-cours', { courseQuestion: true }),
	modele('carte', { courseCard: true }),
	modele('methode', { intent: 'method' }),
	modele('demo', { intent: 'proof' }),
	modele('algo', { intent: 'algorithm' }),
	modele('inconnue', { intent: 'exercice' })
];

const ids = (templates: readonly QuestionTemplate[]) => templates.map((t) => t.id);

describe('filterTemplatesByIntent', () => {
	it('sans choix : tous les modèles', () => {
		expect(filterTemplatesByIntent(TEMPLATES, null)).toBe(TEMPLATES);
	});

	it('Cours : intention cours, carte de cours — ni la méthode, ni l’ancien marqueur (F1, R1)', () => {
		expect(ids(filterTemplatesByIntent(TEMPLATES, 'cours'))).toEqual(['cours', 'carte']);
	});

	it('Méthode, Démonstration, Algorithme : leur seule intention', () => {
		expect(ids(filterTemplatesByIntent(TEMPLATES, 'methode'))).toEqual(['methode']);
		expect(ids(filterTemplatesByIntent(TEMPLATES, 'demonstration'))).toEqual(['demo']);
		expect(ids(filterTemplatesByIntent(TEMPLATES, 'algorithme'))).toEqual(['algo']);
	});

	it('Application : sans intention, intention inconnue et ancien marqueur seul compris', () => {
		expect(ids(filterTemplatesByIntent(TEMPLATES, 'application'))).toEqual([
			'app',
			'ancien-cours',
			'inconnue'
		]);
	});
});

describe('valeurs du filtre', () => {
	it('mots de l’adresse reconnus, le reste ignoré (F8)', () => {
		expect(isIntentFilter('methode')).toBe(true);
		expect(isIntentFilter('exercice')).toBe(false);
		expect(isIntentFilter(null)).toBe(false);
	});

	it('noms montrés', () => {
		expect(intentFilterLabel('methode')).toBe('Méthode');
		expect(intentFilterLabel('application')).toBe('Application');
	});
});
