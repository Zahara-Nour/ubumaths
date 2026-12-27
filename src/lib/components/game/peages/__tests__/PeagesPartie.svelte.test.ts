/**
 * Une partie des Péages à l'écran (chantier `peages`, PR 3) : le nombre caché ou affiché, le
 * contrôle qui bloque pendant l'apprentissage, ce qui part au serveur et ce que l'élève lit.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import PeagesPartie from '../PeagesPartie.svelte';
import { grilleDe, type GrillePeages, type Partie } from '#lib/games/peages/peages.ts';
import type { Case } from '#lib/ubumark/types/traverser.ts';
import {
	caseDuRang,
	cheminsDeLaGrille,
	rangDeCase,
	suivre
} from '#lib/ubumark/utils/traverser-moteur.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const PARTIE: Partie = { kind: 'grille', campagne: 'peages', numero: 3 };
/** Première Écluse : apprentissage, avec des contrôles */
const APPRENTISSAGE: Partie = { kind: 'grille', campagne: 'ecluses', numero: 1 };

// ============================================================================
// FONCTIONS
// ============================================================================

let mains: HTMLElement[] = [];

afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	vi.unstubAllGlobals();
});

const grille = (p: Partie) => grilleDe(p) as GrillePeages;

/** Les chemins complets de la grille, et leur calcul */
const chemins = (g: GrillePeages) =>
	cheminsDeLaGrille(g.colonnes, g.lignes).map((rangs) => ({
		cases: rangs.map((r) => caseDuRang(r, g.colonnes)),
		calcul: suivre(g.cases, g.depart, rangs)
	}));

function serveur(...reponses: Response[]) {
	const fetchMock = vi.fn(
		async (_url: string, _init: RequestInit) =>
			reponses.shift() ?? new Response(null, { status: 500 })
	);
	vi.stubGlobal('fetch', fetchMock);
	return fetchMock;
}

const json = (corps: unknown, status = 200) =>
	new Response(JSON.stringify(corps), { status, headers: { 'Content-Type': 'application/json' } });

const corps = (fetchMock: ReturnType<typeof serveur>, n: number): unknown =>
	JSON.parse(String(fetchMock.mock.calls[n][1].body));

async function ouvrir(partie: Partie, envoyer = true) {
	const appels = { reussite: 0, enregistre: 0, perime: 0 };
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	await render(PeagesPartie, {
		target: main,
		props: {
			partie,
			titre: 'Grille',
			envoyer,
			onreussite: () => appels.reussite++,
			onenregistre: () => appels.enregistre++,
			onperime: () => appels.perime++
		}
	});
	return appels;
}

async function tracer(cases: readonly Case[]) {
	for (const c of cases) {
		await page
			.getByRole('button', { name: new RegExp(`^ligne ${c.ligne}, colonne ${c.col} :`) })
			.click();
	}
}

const verifier = page.getByRole('button', { name: 'Vérifier' });

// ============================================================================
// TESTS
// ============================================================================

describe('Péages : la recherche', () => {
	it('nombre caché ; « Vérifier » seulement à la sortie', async () => {
		serveur();
		await ouvrir(PARTIE);
		const { chemin } = grille(PARTIE);
		await expect.element(verifier).toBeDisabled();
		await tracer(chemin.slice(0, 2));
		await expect.element(page.getByText('2 cases dans ton chemin.')).toBeVisible();
		await expect.element(verifier).toBeDisabled();
		await tracer(chemin.slice(2));
		await expect.element(page.getByText('Tu es à la sortie. Avec quel nombre ?')).toBeVisible();
		await expect.element(verifier).toBeEnabled();
	});

	it('apprentissage : le nombre s’affiche, un contrôle bloque aussitôt, rien ne part', async () => {
		const fetchMock = serveur();
		const appels = await ouvrir(APPRENTISSAGE);
		const g = grille(APPRENTISSAGE);
		const coupe = chemins(g).find((c) => c.calcul.at(-1)?.bloque);
		if (!coupe) throw new Error('aucun contrôle ne bloque');
		await tracer(coupe.cases.slice(0, 1));
		const premier = String(coupe.calcul[0].valeur).replace('-', '−');
		await expect.element(page.getByText(`Ton nombre vaut ${premier}.`)).toBeVisible();
		const jusquAuBlocage = coupe.cases.slice(1, coupe.calcul.length);
		await tracer(jusquAuBlocage);
		await expect.element(page.getByText(/bloque ton nombre : il vaut/)).toBeVisible();
		await expect.element(verifier).toBeDisabled();

		await page.getByRole('button', { name: 'Tout effacer' }).click();
		await tracer(g.chemin);
		await verifier.click();
		await expect.element(page.getByText(/le compte est bon/)).toBeVisible();
		expect(appels.reussite).toBe(1);
		expect(fetchMock).not.toHaveBeenCalled();
	});
});

describe('Péages : après « Vérifier »', () => {
	it('chemin faux : où il casse, envoyé une seule fois ; puis juste', async () => {
		const fetchMock = serveur(
			json({ juste: false, recompense: null }),
			json({ juste: true, recompense: 'versee' })
		);
		const appels = await ouvrir(PARTIE);
		const g = grille(PARTIE);
		const faux = chemins(g).find((c) => c.calcul.at(-1)?.valeur !== g.cible);
		if (!faux) throw new Error('aucun chemin faux');
		await tracer(faux.cases);
		await verifier.click();
		await expect.element(page.getByText(/^Tu sors avec .*, il fallait/)).toBeVisible();
		await verifier.click();
		await vi.waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(1));
		expect(corps(fetchMock, 0)).toEqual({ partie: PARTIE, chemin: faux.cases });

		// Le même chemin faux, retracé : pas une réponse de plus (le total est compté à la fin)
		await page.getByRole('button', { name: 'Tout effacer' }).click();
		await tracer(faux.cases);
		await verifier.click();
		await expect.element(page.getByText(/^Tu sors avec .*, il fallait/)).toBeVisible();

		await page.getByRole('button', { name: 'Tout effacer' }).click();
		await tracer(g.chemin);
		await verifier.click();
		await expect.element(page.getByText(/le compte est bon/)).toHaveFocus();
		await expect
			.element(page.getByText('+1 gidouille : ta première grille du jour.'))
			.toBeVisible();
		expect(fetchMock).toHaveBeenCalledTimes(2);
		expect(appels).toEqual({ reussite: 1, enregistre: 1, perime: 0 });
		const sortie = g.chemin.at(-1);
		expect(rangDeCase(sortie!, g.colonnes)).toBe(g.cases.length - 1);
	});

	it('gidouille en échec : « Réessayer » ne recompte pas la réponse', async () => {
		const fetchMock = serveur(
			json({ juste: true, recompense: 'echec' }),
			json({ juste: true, recompense: 'deja_gagnee' })
		);
		await ouvrir(PARTIE);
		await tracer(grille(PARTIE).chemin);
		await verifier.click();
		await expect.element(page.getByText(/Gidouille non enregistrée/)).toBeVisible();
		await page.getByRole('button', { name: 'Réessayer' }).click();
		await expect.element(page.getByText('Ta gidouille du jour est déjà gagnée.')).toBeVisible();
		expect(corps(fetchMock, 1)).toMatchObject({ renvoi: true });
	});

	it('grille d’hier (409) : la page est prévenue', async () => {
		serveur(json({ error: 'grille_perimee' }, 409));
		const appels = await ouvrir(PARTIE);
		await tracer(grille(PARTIE).chemin);
		await verifier.click();
		await vi.waitFor(() => expect(appels.perime).toBe(1));
		expect(appels.enregistre).toBe(0);
	});

	it('visiteur : réussie à l’écran, rien ne part', async () => {
		const fetchMock = serveur();
		const appels = await ouvrir(PARTIE, false);
		await tracer(grille(PARTIE).chemin);
		await verifier.click();
		await expect.element(page.getByText(/le compte est bon/)).toBeVisible();
		expect(appels.reussite).toBe(1);
		expect(fetchMock).not.toHaveBeenCalled();
	});
});
