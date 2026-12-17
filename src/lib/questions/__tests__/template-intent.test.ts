/**
 * Intention d'un modèle (ADR 0057) — phase 0 de la PR 1, C1 à C9
 * (docs/archive/wip/intention-modele-progress.md § 2)
 */

import { describe, it, expect } from 'vitest';
import { isCourseQuestion } from '../types';
import {
	applyIntentOption,
	intentLabel,
	readIntent,
	type TemplateIntent
} from '../template-intent';
import { optionsSchema } from '../template-schema';
import { COURSE_QUESTION_FILTER } from '../course-question';
import { entersProgrammeDeck } from '#lib/server/srs/programme-deck-rule.ts';

describe('readIntent (C1, C9)', () => {
	it('lit options.intent', () => {
		expect(readIntent({ options: { intent: 'method' } })).toBe('method');
		expect(readIntent({ options: { intent: 'proof' } })).toBe('proof');
		expect(readIntent({ options: { intent: 'algorithm' } })).toBe('algorithm');
		expect(readIntent({ options: { intent: 'course' } })).toBe('course');
	});

	it('ancien marqueur courseQuestion seul → application : plus lu (PR 3, R1)', () => {
		expect(readIntent({ options: { courseQuestion: true } })).toBeNull();
	});

	it("l'intention seule compte, l'ancien marqueur à côté est ignoré (R1)", () => {
		expect(readIntent({ options: { courseQuestion: true, intent: 'method' } })).toBe('method');
		expect(readIntent({ options: { courseQuestion: true, intent: 'proof' } })).toBe('proof');
	});

	it('carte de cours sans intention → Cours ; avec Méthode → Méthode', () => {
		expect(readIntent({ options: { courseCard: true } })).toBe('course');
		expect(readIntent({ options: { courseCard: true, intent: 'method' } })).toBe('method');
	});

	it('carte de cours avec une intention hors cours → Cours (C7)', () => {
		expect(readIntent({ options: { courseCard: true, intent: 'algorithm' } })).toBe('course');
	});

	it('sans rien → application (null)', () => {
		expect(readIntent({})).toBeNull();
		expect(readIntent({ options: null })).toBeNull();
		expect(readIntent({ options: {} })).toBeNull();
		expect(readIntent({ options: { courseQuestion: false } })).toBeNull();
	});

	it('intention inconnue lue en base : ignorée, jamais une erreur (C9)', () => {
		expect(readIntent({ options: { intent: 'exercice' } })).toBeNull();
		expect(readIntent({ options: { intent: 'exercice', courseQuestion: true } })).toBeNull();
		expect(readIntent({ options: { intent: 3 } })).toBeNull();
	});

	it('noms : Cours, Méthode, Démonstration, Algorithme, Application (C5)', () => {
		expect(
			['course', 'method', 'proof', 'algorithm', null].map((i) =>
				intentLabel(i as TemplateIntent | null)
			)
		).toEqual(['Cours', 'Méthode', 'Démonstration', 'Algorithme', 'Application']);
	});
});

describe('isCourseQuestion lit l’intention (C2)', () => {
	it('Cours et Méthode sont des questions de cours', () => {
		expect(isCourseQuestion({ options: { intent: 'course' } })).toBe(true);
		expect(isCourseQuestion({ options: { intent: 'method' } })).toBe(true);
	});

	it('Démonstration, Algorithme, application : non', () => {
		expect(isCourseQuestion({ options: { intent: 'proof' } })).toBe(false);
		expect(isCourseQuestion({ options: { intent: 'algorithm' } })).toBe(false);
		expect(isCourseQuestion({ options: {} })).toBe(false);
	});

	it("une méthode n'entre pas dans le paquet Programme", () => {
		expect(entersProgrammeDeck({ status: 'published', options: { intent: 'method' } })).toBe(false);
		expect(entersProgrammeDeck({ status: 'published', options: { intent: 'algorithm' } })).toBe(
			true
		);
	});
});

describe('applyIntentOption (C4, C7)', () => {
	it("écrit l'intention", () => {
		const options: { intent?: TemplateIntent } = {};
		applyIntentOption(options, { intent: 'method', isCourseCard: false });
		expect(options).toEqual({ intent: 'method' });
	});

	it('application : aucune clé', () => {
		const options: { intent?: TemplateIntent } = { intent: 'proof' };
		applyIntentOption(options, { intent: null, isCourseCard: false });
		expect(options).toEqual({});
	});

	it('carte de cours : Cours par défaut, Méthode gardée, le reste ramené à Cours', () => {
		const sans: { intent?: TemplateIntent } = {};
		applyIntentOption(sans, { intent: null, isCourseCard: true });
		expect(sans).toEqual({ intent: 'course' });
		const methode: { intent?: TemplateIntent } = {};
		applyIntentOption(methode, { intent: 'method', isCourseCard: true });
		expect(methode).toEqual({ intent: 'method' });
		const algo: { intent?: TemplateIntent } = {};
		applyIntentOption(algo, { intent: 'algorithm', isCourseCard: true });
		expect(algo).toEqual({ intent: 'course' });
	});
});

describe('Zod (C8, C9)', () => {
	it('accepte les quatre intentions', () => {
		for (const intent of ['course', 'method', 'proof', 'algorithm']) {
			expect(optionsSchema.safeParse({ intent }).success).toBe(true);
		}
	});

	it('refuse une intention inconnue', () => {
		expect(optionsSchema.safeParse({ intent: 'exercice' }).success).toBe(false);
	});

	it("l'ancien marqueur, retiré de la base, n'est plus gardé par le schéma des routes", () => {
		const parsed = optionsSchema.safeParse({ courseQuestion: true, intent: 'course' });
		expect(parsed.success).toBe(true);
		if (!parsed.success) return;
		expect(parsed.data).toEqual({ intent: 'course' });
	});
});

describe('filtre admin des questions de cours (C6)', () => {
	it('porte la carte et les intentions Cours et Méthode, sans l’ancien marqueur (R2)', () => {
		expect(COURSE_QUESTION_FILTER).toBe(
			'type.eq.course_card,options->>intent.eq.course,options->>intent.eq.method'
		);
	});
});
