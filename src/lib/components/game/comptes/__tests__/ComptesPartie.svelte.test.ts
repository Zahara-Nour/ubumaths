/**
 * Une partie des Comptes de Mère Ubu à l'écran (chantier `comptes-mere-ubu`, étape 3)
 *
 * Ce que l'élève lit après « Vérifier », selon la réponse du serveur : gidouille versée, déjà
 * gagnée, sans école, enregistrement en échec (avec « Réessayer ») ; Compte d'hier (409) :
 * la page est prévenue, la réussite n'est pas annoncée comme gardée.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ComptesPartie from '../ComptesPartie.svelte';
import { grilleDe, type GrilleComptes, type Partie } from '#lib/games/comptes/comptes.ts';
import { casesRayees } from '#lib/ubumark/utils/rayer-answer.ts';
import type { Case } from '#lib/ubumark/types/rayer.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const PARTIE: Partie = { kind: 'registre', numero: 1 };
const SOLUTION = casesRayees((grilleDe(PARTIE) as GrilleComptes).rayees);

// ============================================================================
// FONCTIONS
// ============================================================================

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}

afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	vi.unstubAllGlobals();
});

const caseDe = (c: Case) =>
	page.getByRole('button', { name: new RegExp(`^ligne ${c.ligne}, colonne ${c.col} :`) });

function serveur(...reponses: Response[]) {
	const fetchMock = vi.fn(async () => reponses.shift() ?? new Response(null, { status: 500 }));
	vi.stubGlobal('fetch', fetchMock);
	return fetchMock;
}

const json = (corps: unknown, status = 200) =>
	new Response(JSON.stringify(corps), { status, headers: { 'Content-Type': 'application/json' } });

async function jouer(props: Partial<{ envoyer: boolean }> = {}) {
	const appels = { reussite: 0, enregistre: 0, perime: 0 };
	await render(ComptesPartie, {
		target: mainElement(),
		props: {
			partie: PARTIE,
			titre: 'Registre 1',
			envoyer: props.envoyer ?? true,
			onreussite: () => appels.reussite++,
			onenregistre: () => appels.enregistre++,
			onperime: () => appels.perime++
		}
	});
	for (const c of SOLUTION) await caseDe(c).click();
	await page.getByRole('button', { name: 'Vérifier' }).click();
	return appels;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Comptes de Mère Ubu : après « Vérifier »', () => {
	it('grille fausse : le message du juge, rien envoyé', async () => {
		const fetchMock = serveur();
		await render(ComptesPartie, {
			target: mainElement(),
			props: { partie: PARTIE, titre: 'Registre 1', envoyer: true }
		});
		await caseDe(SOLUTION[0]).click();
		await page.getByRole('button', { name: 'Vérifier' }).click();
		await expect.element(page.getByText(/ne donnen?t pas (son|leur) total/)).toBeVisible();
		expect(fetchMock).not.toHaveBeenCalled();
	});

	it('gidouille versée', async () => {
		serveur(json({ recompense: 'versee', compte_du_jour_nouveau: null }));
		const appels = await jouer();
		await expect.element(page.getByText('Les comptes tombent juste.')).toBeVisible();
		await expect
			.element(page.getByText('+1 gidouille : ta première grille du jour.'))
			.toBeVisible();
		expect(appels).toEqual({ reussite: 1, enregistre: 1, perime: 0 });
	});

	it('gidouille déjà gagnée', async () => {
		serveur(json({ recompense: 'deja_gagnee', compte_du_jour_nouveau: null }));
		await jouer();
		await expect.element(page.getByText('Ta gidouille du jour est déjà gagnée.')).toBeVisible();
	});

	it('élève sans école', async () => {
		serveur(json({ recompense: 'sans_ecole', compte_du_jour_nouveau: null }));
		await jouer();
		await expect
			.element(page.getByText('Les gidouilles se gagnent quand tu es inscrit dans une école.'))
			.toBeVisible();
	});

	it('récompense en échec : « Gidouille non enregistrée » et « Réessayer », qui renvoie', async () => {
		const fetchMock = serveur(
			json({ recompense: 'echec', compte_du_jour_nouveau: null }),
			json({ recompense: 'versee', compte_du_jour_nouveau: null })
		);
		await jouer();
		await expect
			.element(page.getByText('Gidouille non enregistrée, réessaie plus tard.'))
			.toBeVisible();
		await page.getByRole('button', { name: 'Réessayer' }).click();
		await expect
			.element(page.getByText('+1 gidouille : ta première grille du jour.'))
			.toBeVisible();
		expect(fetchMock).toHaveBeenCalledTimes(2);
	});

	it('serveur en panne : « Gidouille non enregistrée », réussite pas annoncée comme gardée', async () => {
		serveur(new Response(null, { status: 500 }));
		const appels = await jouer();
		await expect
			.element(page.getByText('Gidouille non enregistrée, réessaie plus tard.'))
			.toBeVisible();
		expect(appels.enregistre).toBe(0);
	});

	it('Compte d’hier (409) : la page est prévenue, rien d’annoncé comme gardé', async () => {
		serveur(json({ error: 'compte_perime' }, 409));
		const appels = await jouer();
		await vi.waitFor(() => expect(appels.perime).toBe(1));
		expect(appels.enregistre).toBe(0);
	});

	it('visiteur sans compte : grille juste, rien envoyé', async () => {
		const fetchMock = serveur();
		await jouer({ envoyer: false });
		await expect.element(page.getByText('Les comptes tombent juste.')).toBeVisible();
		expect(fetchMock).not.toHaveBeenCalled();
	});
});
