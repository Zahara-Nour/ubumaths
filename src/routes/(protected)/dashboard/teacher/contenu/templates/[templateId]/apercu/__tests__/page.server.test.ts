/**
 * Aperçu d'un modèle — garde du `load` : 404 pour un identifiant invalide, un
 * modèle inexistant ou d'un autre professeur ; 500 si le contenu est illisible.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const MODELE = '11111111-1111-4111-8111-111111111111';

const getChapterTemplate = vi.hoisted(() => vi.fn());
const listTemplateContent = vi.hoisted(() => vi.fn());
const loadTemplatePreview = vi.hoisted(() => vi.fn());

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: 'prof' } }))
}));
vi.mock('#lib/server/chapter-templates.ts', () => ({ getChapterTemplate }));
vi.mock('#lib/server/template-content.ts', () => ({ listTemplateContent }));
vi.mock('#lib/server/template-preview.ts', () => ({ loadTemplatePreview }));

const { load } = await import('../+page.server');

function appeler(templateId: string) {
	return load({ locals: { supabase: {} }, params: { templateId } } as never) as Promise<unknown>;
}

const modele = (createdBy: string) => ({
	data: { id: MODELE, createdBy, title: 'Continuité', description: null, color: null },
	error: null
});

beforeEach(() => {
	vi.clearAllMocks();
	listTemplateContent.mockResolvedValue({ data: { sections: [] }, error: null });
	loadTemplatePreview.mockResolvedValue({ plan: [], checkBlock: [], empty: true, unavailable: [] });
});

describe('load de l’aperçu', () => {
	it('un identifiant qui n’est pas un UUID : 404, sans requête', async () => {
		await expect(appeler('pas-un-uuid')).rejects.toMatchObject({ status: 404 });
		expect(getChapterTemplate).not.toHaveBeenCalled();
	});

	it('un modèle inexistant : 404', async () => {
		getChapterTemplate.mockResolvedValue({ data: null, error: new Error('absent') });
		await expect(appeler(MODELE)).rejects.toMatchObject({ status: 404 });
	});

	it('un modèle d’un autre professeur : 404, son contenu n’est pas lu', async () => {
		getChapterTemplate.mockResolvedValue(modele('autre-prof'));
		await expect(appeler(MODELE)).rejects.toMatchObject({ status: 404 });
		expect(listTemplateContent).not.toHaveBeenCalled();
	});

	it('un contenu illisible : 500, jamais « modèle vide »', async () => {
		getChapterTemplate.mockResolvedValue(modele('prof'));
		listTemplateContent.mockResolvedValue({ data: null, error: new Error('panne') });
		await expect(appeler(MODELE)).rejects.toMatchObject({ status: 500 });
	});

	it('le propriétaire reçoit le modèle et l’aperçu', async () => {
		getChapterTemplate.mockResolvedValue(modele('prof'));
		const data = (await appeler(MODELE)) as { template: { title: string }; preview: unknown };
		expect(data.template.title).toBe('Continuité');
		expect(data.preview).toMatchObject({ empty: true });
	});
});
