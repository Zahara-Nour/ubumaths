/**
 * Exercice ouvert depuis l'aperçu d'un modèle : garde du `load`. 404 pour un identifiant
 * invalide, un modèle d'un autre professeur ou un exercice qui n'est pas dans le modèle.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const MODELE = '11111111-1111-4111-8111-111111111111';
const EXERCICE = '55555555-5555-4555-8555-555555555555';
const AUTRE = '66666666-6666-4666-8666-666666666666';

const getChapterTemplate = vi.hoisted(() => vi.fn());
const listTemplateContent = vi.hoisted(() => vi.fn());
const loadStudentExercise = vi.hoisted(() => vi.fn());

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: 'prof' } }))
}));
vi.mock('#lib/server/chapter-templates.ts', () => ({ getChapterTemplate }));
vi.mock('#lib/server/template-content.ts', () => ({ listTemplateContent }));
vi.mock('#lib/server/student-exercise.ts', () => ({ loadStudentExercise }));

const { load } = await import('../+page.server');

function appeler(templateId: string, exerciseId: string) {
	return load({
		locals: { supabase: {} },
		params: { templateId, exerciseId }
	} as never) as Promise<unknown>;
}

const modele = (createdBy: string) => ({
	data: { id: MODELE, createdBy, title: 'Continuité', description: null, color: null },
	error: null
});

beforeEach(() => {
	vi.clearAllMocks();
	getChapterTemplate.mockResolvedValue(modele('prof'));
	listTemplateContent.mockResolvedValue({
		data: { exercises: [{ exerciseId: EXERCICE }], worksheets: [] },
		error: null
	});
	loadStudentExercise.mockResolvedValue({ id: EXERCICE, title: 'Limites' });
});

describe('load de l’exercice en aperçu', () => {
	it.each([
		['pas-un-uuid', EXERCICE],
		[MODELE, 'pas-un-uuid']
	])('identifiant invalide : 404, sans lire l’exercice', async (templateId, exerciseId) => {
		await expect(appeler(templateId, exerciseId)).rejects.toMatchObject({ status: 404 });
		expect(loadStudentExercise).not.toHaveBeenCalled();
	});

	it('modèle d’un autre professeur : 404', async () => {
		getChapterTemplate.mockResolvedValue(modele('autre-prof'));
		await expect(appeler(MODELE, EXERCICE)).rejects.toMatchObject({ status: 404 });
		expect(loadStudentExercise).not.toHaveBeenCalled();
	});

	it('exercice absent du contenu (ou retiré) : 404', async () => {
		await expect(appeler(MODELE, AUTRE)).rejects.toMatchObject({ status: 404 });
		expect(loadStudentExercise).not.toHaveBeenCalled();
	});

	it('exercice introuvable : 404', async () => {
		loadStudentExercise.mockResolvedValue(null);
		await expect(appeler(MODELE, EXERCICE)).rejects.toMatchObject({ status: 404 });
	});

	it('contenu du modèle illisible : 500', async () => {
		listTemplateContent.mockResolvedValue({ data: null, error: new Error('panne') });
		await expect(appeler(MODELE, EXERCICE)).rejects.toMatchObject({ status: 500 });
	});

	it('exercice du modèle : la vue d’un élève qui n’a rien fait, sans affectation', async () => {
		await expect(appeler(MODELE, EXERCICE)).resolves.toMatchObject({
			exercise: { id: EXERCICE },
			assignment: null,
			completion: null,
			classIds: [MODELE],
			userId: 'prof'
		});
	});
});
