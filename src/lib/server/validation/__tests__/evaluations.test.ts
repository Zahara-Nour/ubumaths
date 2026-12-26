/**
 * Séries et évaluations : schémas (B11, B13).
 */
import { describe, it, expect } from 'vitest';
import {
	assignEvaluationSchema,
	assignTargetsFieldSchema,
	createEvaluationFormSchema,
	createSeriesSchema,
	evaluationSettingsSchema,
	submitAttemptSchema,
	updateSeriesSchema
} from '../evaluations';

const ITEM = {
	templateId: '4d5e6f70-4444-4444-8444-444444444444',
	quantity: 4,
	delay: 20
};
const SERIES_ID = '5b1f6a2e-3c4d-4e8f-9a0b-1c2d3e4f5a6b';
const CLASS_ID = '6c2a7b3f-4d5e-4f90-8b1c-2d3e4f5a6b7c';

describe('createSeriesSchema (B11)', () => {
	const valid = { title: '  Tables de 7  ', grade: '6', items: [ITEM] };

	it('accepte un panier et nettoie le titre', () => {
		const result = createSeriesSchema.safeParse(valid);
		expect(result.success).toBe(true);
		if (result.success) {
			expect(result.data.title).toBe('Tables de 7');
			// Absente : createSeries l'enregistre à null
			expect(result.data.description ?? null).toBeNull();
		}
	});

	it('titre : 1 à 200 caractères après nettoyage', () => {
		expect(createSeriesSchema.safeParse({ ...valid, title: '   ' }).success).toBe(false);
		expect(createSeriesSchema.safeParse({ ...valid, title: 'x'.repeat(200) }).success).toBe(true);
		expect(createSeriesSchema.safeParse({ ...valid, title: 'x'.repeat(201) }).success).toBe(false);
		expect(createSeriesSchema.safeParse({ ...valid, title: undefined }).success).toBe(false);
	});

	it('modèles : 1 à 50, quantités et durées bornées', () => {
		expect(createSeriesSchema.safeParse({ ...valid, items: [] }).success).toBe(false);
		expect(createSeriesSchema.safeParse({ ...valid, items: Array(51).fill(ITEM) }).success).toBe(
			false
		);
		expect(
			createSeriesSchema.safeParse({ ...valid, items: [{ ...ITEM, quantity: 100 }] }).success
		).toBe(false);
		expect(
			createSeriesSchema.safeParse({ ...valid, items: [{ ...ITEM, delay: 4000 }] }).success
		).toBe(false);
	});

	it('99 questions pour un modèle (plafond du panier) : enregistrable', () => {
		expect(
			createSeriesSchema.safeParse({ ...valid, items: [{ ...ITEM, quantity: 99 }] }).success
		).toBe(true);
	});

	it('niveau inconnu : refusé', () => {
		expect(createSeriesSchema.safeParse({ ...valid, grade: '7eme' }).success).toBe(false);
	});

	it('messages en français', () => {
		const result = createSeriesSchema.safeParse({ ...valid, title: '' });
		expect(result.success).toBe(false);
		if (!result.success) expect(result.error.issues[0].message).toBe('Titre requis');
	});
});

describe('updateSeriesSchema', () => {
	it('refuse une modification vide', () => {
		expect(updateSeriesSchema.safeParse({}).success).toBe(false);
	});
	it('accepte un nouveau titre seul, sans toucher à la description', () => {
		const result = updateSeriesSchema.safeParse({ title: 'Nouveau' });
		expect(result.success).toBe(true);
		if (result.success) expect(result.data.description).toBeUndefined();
	});

	it('description vide fournie : effacée (null)', () => {
		const result = updateSeriesSchema.safeParse({ title: 'Nouveau', description: '  ' });
		expect(result.success && result.data.description).toBeNull();
	});
});

describe('notion et type de série (bilan-chapitre)', () => {
	const NOTION = '7d3b8c40-5e6f-4a01-9c2d-3e4f5a6b7c8d';
	const valid = { title: 'Arbres', grade: '1_SPE', items: [ITEM] };

	it('facultatifs : une série sans notion ni type reste valide', () => {
		const result = createSeriesSchema.safeParse(valid);
		expect(result.success && result.data.series_type).toBeUndefined();
	});

	it('accepte une notion et un type connus, ou null pour les effacer', () => {
		expect(
			createSeriesSchema.safeParse({ ...valid, notion_node_id: NOTION, series_type: 'review' })
				.success
		).toBe(true);
		expect(
			createSeriesSchema.safeParse({ ...valid, notion_node_id: null, series_type: null }).success
		).toBe(true);
	});

	it.each(['bilan', 'Cours', '', 'quiz'])('refuse le type « %s »', (series_type) => {
		expect(createSeriesSchema.safeParse({ ...valid, series_type }).success).toBe(false);
	});

	it('refuse une notion qui n’est pas un UUID', () => {
		expect(createSeriesSchema.safeParse({ ...valid, notion_node_id: 'arbres' }).success).toBe(
			false
		);
	});

	it('une modification du type seul suffit (série verrouillée comprise)', () => {
		expect(updateSeriesSchema.safeParse({ series_type: 'course' }).success).toBe(true);
		expect(updateSeriesSchema.safeParse({ notion_node_id: null }).success).toBe(true);
	});
});

describe('nom de groupe et partie (bilan-chapitre, PR 2)', () => {
	const valid = { title: 'Arbres', grade: '1_SPE', items: [ITEM] };

	it('espaces en trop retirés, vide → null (effacé)', () => {
		const result = createSeriesSchema.safeParse({
			...valid,
			group_name: '  Arbres   pondérés ',
			part_name: '   '
		});
		expect(result.success && result.data.group_name).toBe('Arbres pondérés');
		expect(result.success && result.data.part_name).toBeNull();
	});

	it('refuse plus de 80 caractères', () => {
		expect(createSeriesSchema.safeParse({ ...valid, group_name: 'x'.repeat(81) }).success).toBe(
			false
		);
		expect(updateSeriesSchema.safeParse({ part_name: 'x'.repeat(81) }).success).toBe(false);
	});

	it('une modification du nom de groupe ou de la partie seule suffit', () => {
		expect(updateSeriesSchema.safeParse({ group_name: 'Arbres' }).success).toBe(true);
		expect(updateSeriesSchema.safeParse({ part_name: null }).success).toBe(true);
	});
});

describe('evaluationSettingsSchema (B13, Q30)', () => {
	it('Course aux nombres : temps obligatoire, converti en secondes', () => {
		const result = evaluationSettingsSchema.safeParse({ form: 'course', time_limit_minutes: 7 });
		expect(result.success).toBe(true);
		if (result.success) expect(result.data.time_limit).toBe(420);
	});

	it('Course aux nombres sans temps : 400 en français', () => {
		const result = evaluationSettingsSchema.safeParse({ form: 'course' });
		expect(result.success).toBe(false);
		if (!result.success) {
			expect(result.error.issues[0].message).toBe('Une Course aux nombres demande un temps limite');
		}
	});

	it('Course aux nombres : 1 à 60 minutes', () => {
		expect(
			evaluationSettingsSchema.safeParse({ form: 'course', time_limit_minutes: 1 }).success
		).toBe(true);
		expect(
			evaluationSettingsSchema.safeParse({ form: 'course', time_limit_minutes: 60 }).success
		).toBe(true);
		for (const minutes of [0, 61, 7.5]) {
			expect(
				evaluationSettingsSchema.safeParse({ form: 'course', time_limit_minutes: minutes }).success
			).toBe(false);
		}
	});

	it('Contrôle blanc : aucun temps limite', () => {
		const ok = evaluationSettingsSchema.safeParse({ form: 'interactive' });
		expect(ok.success).toBe(true);
		if (ok.success) expect(ok.data.time_limit).toBeNull();

		const ko = evaluationSettingsSchema.safeParse({ form: 'interactive', time_limit_minutes: 5 });
		expect(ko.success).toBe(false);
		if (!ko.success)
			expect(ko.error.issues[0].message).toBe("Un Contrôle blanc n'a pas de temps limite");
	});

	it('forme inconnue (flash) : refusée', () => {
		expect(evaluationSettingsSchema.safeParse({ form: 'flash' }).success).toBe(false);
	});

	it('tentatives 1 à 10, date limite ISO', () => {
		expect(
			evaluationSettingsSchema.safeParse({ form: 'interactive', max_attempts: 11 }).success
		).toBe(false);
		expect(
			evaluationSettingsSchema.safeParse({ form: 'interactive', deadline: '2026-10-01T10:00' })
				.success
		).toBe(false);
		expect(
			evaluationSettingsSchema.safeParse({
				form: 'interactive',
				deadline: '2026-10-01T10:00:00.000Z',
				max_attempts: 3
			}).success
		).toBe(true);
	});
});

describe('createEvaluationFormSchema', () => {
	it('relit les réglages sérialisés d’un formulaire', () => {
		const result = createEvaluationFormSchema.safeParse({
			series_id: SERIES_ID,
			settings: JSON.stringify({ form: 'course', time_limit_minutes: 10 }),
			status: 'published'
		});
		expect(result.success).toBe(true);
		if (result.success) {
			expect(result.data.settings).toMatchObject({ form: 'course', time_limit: 600 });
			expect(result.data.status).toBe('published');
		}
	});

	it('brouillon par défaut', () => {
		const result = createEvaluationFormSchema.safeParse({
			series_id: SERIES_ID,
			settings: JSON.stringify({ form: 'interactive' })
		});
		expect(result.success && result.data.status).toBe('draft');
	});

	it('réglages illisibles ou série invalide : refusés', () => {
		expect(
			createEvaluationFormSchema.safeParse({ series_id: SERIES_ID, settings: '{oups' }).success
		).toBe(false);
		expect(
			createEvaluationFormSchema.safeParse({
				series_id: 'pas-un-uuid',
				settings: JSON.stringify({ form: 'interactive' })
			}).success
		).toBe(false);
	});
});

describe('assignations', () => {
	it('au moins une classe ou un élève', () => {
		expect(assignEvaluationSchema.safeParse({}).success).toBe(false);
		expect(assignEvaluationSchema.safeParse({ class_ids: [CLASS_ID] }).success).toBe(true);
	});

	it('assignTargetsFieldSchema relit classes et élèves sérialisés (D23)', () => {
		const read = (class_ids: string | null, student_ids: string | null) =>
			assignTargetsFieldSchema.safeParse({ class_ids, student_ids });
		expect(read(JSON.stringify([CLASS_ID]), null).data).toEqual({
			class_ids: [CLASS_ID],
			student_ids: []
		});
		expect(read(null, JSON.stringify([CLASS_ID])).data).toEqual({
			class_ids: [],
			student_ids: [CLASS_ID]
		});
		expect(read('[]', '[]').success).toBe(false);
		expect(read(null, null).success).toBe(false);
		expect(read('pas du json', null).success).toBe(false);
		expect(read(null, JSON.stringify(['pas-un-uuid'])).success).toBe(false);
	});
});

describe('submitAttemptSchema (C10)', () => {
	it('accepte cases (case choix comprise) et temps par question', () => {
		const result = submitAttemptSchema.safeParse({
			answers: [
				{ position: 0, values: ['7', ''], timeSpent: 12 },
				{ position: 1, values: ['0;2'] }
			]
		});
		expect(result.success).toBe(true);
	});

	it('positions cochées d’un ancien QCM (`choices`) : jamais lues (QCM retiré, ADR 0033)', () => {
		const result = submitAttemptSchema.safeParse({
			answers: [{ position: 0, choices: [3, 0, 2] }]
		});
		expect(result.success).toBe(true);
		if (result.success) expect(result.data.answers[0]).not.toHaveProperty('choices');
	});

	it('retire tout verdict envoyé par le navigateur', () => {
		const result = submitAttemptSchema.safeParse({
			answers: [
				{
					position: 0,
					values: ['7'],
					latex: ['(x+1)(x+2)'],
					isCorrect: true,
					points: 1,
					status: 'correct'
				}
			],
			timeSpent: 10,
			grade: 20,
			score: 10
		});
		expect(result.success).toBe(true);
		if (result.success) {
			expect(result.data).not.toHaveProperty('grade');
			// Durée totale : mesurée par le serveur, jamais lue
			expect(result.data).not.toHaveProperty('timeSpent');
			expect(result.data.answers[0]).not.toHaveProperty('isCorrect');
			expect(result.data.answers[0]).not.toHaveProperty('points');
			// Forme jugée sur la valeur : un LaTeX à part n'est jamais lu (audit)
			expect(result.data.answers[0]).not.toHaveProperty('latex');
		}
	});

	it.each([
		['position négative', { answers: [{ position: -1 }] }],
		['position hors bornes', { answers: [{ position: 500 }] }],
		['deux réponses à la même question', { answers: [{ position: 0 }, { position: 0 }] }],
		['case trop longue', { answers: [{ position: 0, values: ['x'.repeat(2001)] }] }],
		['trop de cases', { answers: [{ position: 0, values: Array(51).fill('1') }] }],
		['temps négatif', { answers: [{ position: 0, timeSpent: -1 }] }],
		['temps fabriqué', { answers: [{ position: 0, timeSpent: 86_401 }] }],
		['trop de réponses', { answers: Array.from({ length: 501 }, (_, i) => ({ position: i })) }]
	])('refuse : %s', (_label, body) => {
		expect(submitAttemptSchema.safeParse(body).success).toBe(false);
	});
});

describe('bornes d’une série enregistrée (alignées sur la base et l’envoi)', () => {
	const item = (quantity: number, delay = 20) => ({ ...ITEM, quantity, delay });

	it('durée > 600 s : refusée avec un message clair', () => {
		const result = createSeriesSchema.safeParse({
			title: 'T',
			grade: '6',
			items: [item(1, 601)]
		});
		expect(result.success).toBe(false);
		if (!result.success) expect(result.error.issues[0].message).toMatch(/600 s au plus/);
	});

	it('plus de 500 questions en tout : refusée, total annoncé', () => {
		const result = createSeriesSchema.safeParse({
			title: 'T',
			grade: '6',
			items: Array.from({ length: 6 }, () => item(99))
		});
		expect(result.success).toBe(false);
		if (!result.success) {
			expect(result.error.issues[0].message).toMatch(/594 questions/);
			expect(result.error.issues[0].message).toMatch(/500 au plus/);
		}
	});

	it('modification : même borne', () => {
		const result = updateSeriesSchema.safeParse({
			items: Array.from({ length: 6 }, () => item(99))
		});
		expect(result.success).toBe(false);
	});

	it('500 questions pile, 600 s pile : acceptées', () => {
		expect(
			createSeriesSchema.safeParse({
				title: 'T',
				grade: '6',
				items: [...Array.from({ length: 5 }, () => item(99, 600)), item(5)]
			}).success
		).toBe(true);
	});
});
