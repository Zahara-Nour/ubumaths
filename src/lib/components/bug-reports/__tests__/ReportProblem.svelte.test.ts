/**
 * « Un souci ? » (chantier `un-souci`) : un seul bouton à l'écran, et un envoi en deux gestes
 * qui ne perd jamais la phrase de l'élève.
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { page as screen } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

const { pageState } = vi.hoisted(() => ({
	pageState: {
		data: { user: { id: 'u1' } as { id: string } | null },
		url: new URL('http://localhost/automaths'),
		status: 200,
		route: { id: '/(public)/automaths' as string | null }
	}
}));
vi.mock('$app/state', () => ({ page: pageState }));
vi.mock('$app/navigation', () => ({ refreshAll: vi.fn() }));

import ReportProblemButton from '../ReportProblemButton.svelte';
import ReportProblemPanel from '../ReportProblemPanel.svelte';
import { reportPageTitle } from '../report-page-title.ts';
import { createBugReportSchema } from '#lib/server/validation/bug-reports.ts';
import { cleanupFreezeDetection, initFreezeDetection } from '#lib/utils/freezeDetection.ts';
import { problemReport } from '../problem-report.svelte.ts';

const button = () => screen.getByRole('button', { name: 'Un souci ?' });
const choice = (name: string) => screen.getByRole('button', { name, exact: true });
const fetchMock = vi.fn<typeof fetch>();
const sentBody = (call = 0) => JSON.parse(String(fetchMock.mock.calls[call][1]?.body));

const startUrl = location.href;

beforeEach(() => {
	pageState.data.user = { id: 'u1' };
	problemReport.open = false;
	problemReport.work = [];
	fetchMock.mockReset();
	fetchMock.mockImplementation(async () => Response.json({ success: true }, { status: 201 }));
	vi.stubGlobal('fetch', fetchMock);
});

afterEach(() => {
	vi.unstubAllGlobals();
	history.replaceState({}, '', startUrl);
});

describe('le bouton', () => {
	it('dans la barre du haut, il ouvre le panneau', async () => {
		await render(ReportProblemButton, { place: 'header' });
		await button().click();
		expect(problemReport.open).toBe(true);
	});

	it('un visiteur ne le voit pas', async () => {
		pageState.data.user = null;
		await render(ReportProblemButton, { place: 'header' });
		expect(button().elements()).toHaveLength(0);
	});

	it('en séance, un seul bouton ; la séance quittée, celui de la barre revient', async () => {
		await render(ReportProblemButton, { place: 'header' });
		const inPage = await render(ReportProblemButton, { place: 'page' });
		await vi.waitFor(() => expect(button().elements()).toHaveLength(1));
		await inPage.unmount();
		await vi.waitFor(() => expect(button().elements()).toHaveLength(1));
		expect(problemReport.inPage).toBe(0);
	});
});

describe('le nom de la page', () => {
	it('page sans paramètre : son titre', () => {
		expect(reportPageTitle('Révisions | Chiphre', '/(protected)/dashboard/revisions')).toBe(
			'Révisions'
		);
	});

	it('page d’un élève : jamais son nom, l’adresse générique', () => {
		expect(
			reportPageTitle(
				'Suivi de Alix Exemple - Chiphre',
				'/(protected)/dashboard/teacher/students/[studentId]'
			)
		).toBe('/dashboard/teacher/students/[studentId]');
	});
});

describe('le panneau', () => {
	async function openPanel() {
		await render(ReportProblemPanel);
		problemReport.open = true;
		await expect.element(choice('Ça ne marche pas')).toBeVisible();
	}

	it('un choix sans phrase envoie aussitôt et ferme', async () => {
		await openPanel();
		await choice('Ça ne marche pas').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		expect(fetchMock).toHaveBeenCalledOnce();
		expect(sentBody()).toMatchObject({ category: 'bug', description: '' });
		expect(sentBody().sessionContext.appVersion).toBeTruthy();
	});

	it('le vrai contexte relevé par le navigateur passe le schéma du serveur en entier', async () => {
		initFreezeDetection();
		await openPanel();
		await choice('Autre').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		cleanupFreezeDetection();

		const { sessionContext } = sentBody();
		expect(sessionContext.recentActions.at(-1)).toMatchObject({ type: 'click', target: 'bouton' });
		expect(createBugReportSchema.parse(sentBody()).sessionContext).toEqual(sessionContext);
	});

	it('la question et la réponse relevées partent, et le panneau l’annonce', async () => {
		problemReport.work = [{ kind: 'question', id: 'q1', seed: 7, answer: ['14'] }];
		await openPanel();
		await expect.element(screen.getByText(/ta réponse en cours/)).toBeVisible();
		await choice('Erreur dans l’exercice').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		expect(createBugReportSchema.parse(sentBody()).sessionContext?.work).toEqual([
			{ kind: 'question', id: 'q1', seed: 7, answer: ['14'] }
		]);
	});

	it('hors d’un exercice : ni question envoyée, ni annonce', async () => {
		await openPanel();
		expect(screen.getByText(/ta réponse en cours/).elements()).toHaveLength(0);
		await choice('Autre').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		expect(sentBody().sessionContext.work).toBeUndefined();
	});

	it('fermé après un échec, rouvert : l’ancien message a disparu, pas la phrase', async () => {
		fetchMock.mockRejectedValueOnce(new TypeError('Failed to fetch'));
		await openPanel();
		await screen.getByRole('textbox').fill('gris');
		await choice('Autre').click();
		await expect.element(screen.getByRole('alert')).toBeVisible();
		await choice('Fermer').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		problemReport.open = true;
		await expect.element(screen.getByRole('textbox')).toHaveValue('gris');
		expect(screen.getByRole('alert').elements()).toHaveLength(0);
	});

	it('deux signalements sur deux pages : chacun porte la sienne', async () => {
		history.replaceState({}, '', '/page-a');
		await openPanel();
		await choice('Autre').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));

		history.replaceState({}, '', '/page-b');
		problemReport.open = true;
		await choice('Autre').click();
		await vi.waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(2));
		expect(sentBody(0).pageUrl).toMatch(/\/page-a$/);
		expect(sentBody(1).pageUrl).toMatch(/\/page-b$/);
	});

	it('connexion coupée : panneau ouvert, phrase gardée, nouvel essai possible', async () => {
		fetchMock.mockRejectedValueOnce(new TypeError('Failed to fetch'));
		await openPanel();
		await screen.getByRole('textbox').fill('le bouton est gris');
		await choice('Ça ne marche pas').click();
		await expect.element(screen.getByRole('alert')).toHaveTextContent('Pas de connexion');
		await expect.element(screen.getByRole('textbox')).toHaveValue('le bouton est gris');

		await choice('Ça ne marche pas').click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		expect(sentBody(1).description).toBe('le bouton est gris');
	});

	it('plafond atteint : message clair, phrase gardée', async () => {
		fetchMock.mockResolvedValueOnce(Response.json({ message: 'x' }, { status: 429 }));
		await openPanel();
		await screen.getByRole('textbox').fill('encore');
		await choice('Autre').click();
		await expect.element(screen.getByRole('alert')).toHaveTextContent('dans une heure');
		await expect.element(screen.getByRole('textbox')).toHaveValue('encore');
	});

	it('double appui : un seul envoi', async () => {
		await openPanel();
		const element = choice('Ça ne marche pas').element() as HTMLButtonElement;
		element.click();
		element.click();
		await vi.waitFor(() => expect(problemReport.open).toBe(false));
		expect(fetchMock).toHaveBeenCalledOnce();
	});

	it('la case ne prend pas le focus : le clavier du téléphone reste fermé', async () => {
		await openPanel();
		expect(document.activeElement).not.toBe(screen.getByRole('textbox').element());
	});
});
