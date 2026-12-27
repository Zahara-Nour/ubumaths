/**
 * Où s'arrête le défilement quand on change de page (V423)
 *
 * Les pages défilent dans un cadre, le `<main id="contenu-principal">` (layout racine ou
 * tableau de bord), et non dans la fenêtre. SvelteKit ne remet en haut, ne mémorise et ne
 * rétablit que la fenêtre : sans ce module, une page s'ouvre à la hauteur de celle qu'on quitte.
 *
 * Décision de David (2026-12-27) : une page neuve, ou la page suivante d'une liste, s'ouvre en
 * haut ; « Précédent » retrouve la page là où on l'avait laissée ; un filtre ou un onglet ne
 * fait rien bouger ; un lien vers une ancre y mène.
 */

import { afterNavigate, beforeNavigate, snapshot } from '$app/navigation';

// Types

interface ChangementDePage {
	type: string;
	shallow: boolean;
	from: { url: URL } | null;
	to: { url: URL } | null;
}

// Constantes

const ID_DU_CADRE = 'contenu-principal';
// Au retour, temps laissé à une liste chargée après l'affichage pour atteindre sa hauteur
const ATTENTE_DU_CONTENU = 5000;
// Gestes qui reprennent la main sur le défilement
const GESTES = ['wheel', 'touchstart', 'pointerdown', 'keydown'] as const;

// Functions

/** Les paramètres de l'adresse sans le numéro de page, dans un ordre fixe */
function sansNumeroDePage(url: URL): string {
	const params = new URLSearchParams(url.search);
	params.delete('page');
	params.sort();
	return params.toString();
}

function numeroDePage(url: URL): string {
	return url.searchParams.get('page') ?? '1';
}

/** Vrai pour une page neuve ou la page suivante d'une liste ; faux pour un retour, un filtre, un onglet */
export function doitRemonterEnHaut({ type, shallow, from, to }: ChangementDePage): boolean {
	if (shallow || type === 'popstate' || from === null || to === null) return false;
	if (from.url.pathname !== to.url.pathname) return true;
	return (
		numeroDePage(from.url) !== numeroDePage(to.url) &&
		sansNumeroDePage(from.url) === sansNumeroDePage(to.url)
	);
}

function cadre(): HTMLElement | null {
	return document.getElementById(ID_DU_CADRE);
}

/** Place le cadre de la page à cette hauteur, sans animation */
function placer(top: number): void {
	cadre()?.scrollTo({ top, behavior: 'instant' });
}

/**
 * Rend sa position à une page retrouvée. Si elle est encore trop courte (liste chargée après
 * l'affichage), recommence quand elle grandit, jusqu'à la bonne hauteur, un geste de
 * l'utilisateur ou la fin de l'attente. Rend de quoi arrêter.
 */
function retrouver(top: number): () => void {
	placer(top);
	const element = cadre();
	if (element === null || Math.abs(element.scrollTop - top) <= 1) return () => {};

	const observateur = new ResizeObserver(() => {
		placer(top);
		if (Math.abs(element.scrollTop - top) <= 1) arreter();
	});
	const minuterie = setTimeout(arreter, ATTENTE_DU_CONTENU);

	function arreter() {
		clearTimeout(minuterie);
		observateur.disconnect();
		for (const geste of GESTES) window.removeEventListener(geste, arreter, true);
	}

	for (const enfant of element.children) observateur.observe(enfant);
	for (const geste of GESTES) {
		window.addEventListener(geste, arreter, { capture: true, passive: true });
	}
	return arreter;
}

/** Pour une liste qui charge sa page suivante sans changer de page SvelteKit */
export function remonterEnHaut(): void {
	placer(0);
}

/** L'adresse vise un élément présent dans la page : SvelteKit y a déjà défilé */
function viseUneAncre(url: URL): boolean {
	const id = url.hash.slice(1);
	if (id === '') return false;
	try {
		return document.getElementById(decodeURIComponent(id)) !== null;
	} catch {
		// Ancre mal encodée (`#%`) : elle ne désigne aucun élément
		return false;
	}
}

/** À appeler une fois, à l'initialisation du layout racine */
export function gererLeDefilementDesPages(): void {
	let arreterLaRecherche = () => {};

	beforeNavigate(() => arreterLaRecherche());

	afterNavigate((navigation) => {
		if (navigation.to === null || viseUneAncre(navigation.to.url)) return;
		if (doitRemonterEnHaut(navigation)) placer(0);
	});

	// Position gardée par SvelteKit pour chaque entrée de l'historique, rendue par
	// « Précédent » / « Suivant » et après un rechargement
	snapshot<number>({
		id: 'defilement-du-cadre',
		capture: () => cadre()?.scrollTop ?? 0,
		restore: (top) => {
			arreterLaRecherche();
			arreterLaRecherche = retrouver(top);
		}
	});
}
