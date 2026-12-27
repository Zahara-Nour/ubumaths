/**
 * Fiche ouverte depuis l'aperçu d'un modèle : garde du `load`. 404 pour un identifiant invalide,
 * un modèle d'un autre professeur, une fiche absente du modèle ou non distribuable (brouillon).
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const MODELE = '11111111-1111-4111-8111-111111111111';
const FICHE = '44444444-4444-4444-8444-444444444444';
const AUTRE = '66666666-6666-4666-8666-666666666666';

const getChapterTemplate = vi.hoisted(() => vi.fn());
const listTemplateContent = vi.hoisted(() => vi.fn());
const loadPreviewWorksheet = vi.hoisted(() => vi.fn());

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: 'prof' } }))
}));
vi.mock('#lib/server/chapter-templates.ts', () => ({ getChapterTemplate }));
vi.mock('#lib/server/template-content.ts', () => ({ listTemplateContent }));
vi.mock('#lib/server/worksheets/preview-worksheet.ts', () => ({ loadPreviewWorksheet }));

const { load } = await import('../+page.server');

function appeler(templateId: string, worksheetId: string) {
	return load({
		locals: { supabase: {} },
		params: { templateId, worksheetId }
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
		data: { exercises: [], worksheets: [{ worksheetId: FICHE }] },
		error: null
	});
	loadPreviewWorksheet.mockResolvedValue({ worksheet_id: FICHE });
});

describe('load de la fiche en aperçu', () => {
	it('identifiant invalide : 404, sans lire la fiche', async () => {
		await expect(appeler(MODELE, 'pas-un-uuid')).rejects.toMatchObject({ status: 404 });
		expect(loadPreviewWorksheet).not.toHaveBeenCalled();
	});

	it('modèle d’un autre professeur : 404', async () => {
		getChapterTemplate.mockResolvedValue(modele('autre-prof'));
		await expect(appeler(MODELE, FICHE)).rejects.toMatchObject({ status: 404 });
		expect(loadPreviewWorksheet).not.toHaveBeenCalled();
	});

	it('fiche absente du contenu (ou retirée) : 404', async () => {
		await expect(appeler(MODELE, AUTRE)).rejects.toMatchObject({ status: 404 });
		expect(loadPreviewWorksheet).not.toHaveBeenCalled();
	});

	it('fiche non distribuable (brouillon, sans version prête) : 404', async () => {
		loadPreviewWorksheet.mockResolvedValue(null);
		await expect(appeler(MODELE, FICHE)).rejects.toMatchObject({ status: 404 });
	});

	it('fiche du modèle : la vue, les réglages de PDF par défaut', async () => {
		await expect(appeler(MODELE, FICHE)).resolves.toMatchObject({
			templateId: MODELE,
			worksheet: { worksheet_id: FICHE },
			textSize: 'normal',
			easyReading: false
		});
	});
});
