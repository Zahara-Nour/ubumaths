/**
 * Image de la page jointe à un signalement (chantier `un-souci`, partie 3)
 * =======================================================================
 *
 * Safari ne sait pas se photographier : la page est recopiée puis dessinée (`@zumer/snapdom`,
 * chargé à la demande), limitée à ce qui est visible à l'écran. Rien n'est changé dans la vraie
 * page.
 *
 * ⚠️ Messagerie, chat, tuteur, modération : jamais d'image (phase 0, point 4), car elle
 * montrerait les mots d'un camarade. Une conversation posée dans une autre page (tuteur à côté d'un
 * exercice) porte `data-capture="exclude"` : sa place reste vide sur l'image.
 *
 * Les textes tapés restent lisibles (David, 2026-12-23 : masqués, on ne comprenait plus le problème).
 * Seuls les mots de passe sont remplacés par des points, même affichés par le bouton « œil ».
 */

import type { SnapdomPlugin } from '@zumer/snapdom';

// Constantes

/** Toute page dont un segment d'adresse est ici est exclue, sous-pages comprises. */
const PRIVATE_SEGMENTS: ReadonlySet<string> = new Set([
	'bug-reports',
	'chat',
	'messages',
	'moderation',
	'notifications',
	'pere-ubu',
	'reports',
	'trade',
	'tuteur',
	'tutor-stats'
]);
const TIMEOUT_MS = 10_000;
/** Au-delà, la page est un écran d'ordinateur, lisible à un pixel par point */
const PHONE_MAX_WIDTH = 800;
/**
 * `data-secret` : posé par `MyPasswordInput`, dont le champ devient du texte une fois affiché, et
 * sur le lien d'agenda du professeur (`CalendarLinkCard`)
 */
const SECRET_INPUTS = 'input[type="password"], input[data-secret]';

// Functions

/** `routeId` : `page.route.id`, `null` sur une adresse inconnue (page 404). */
export function canCapturePage(routeId: string | null | undefined): boolean {
	return !routeId?.split('/').some((segment) => PRIVATE_SEGMENTS.has(segment));
}

/** Masque les mots de passe, sur la COPIE seulement. */
export function maskSecrets(copy: ParentNode): void {
	for (const input of copy.querySelectorAll<HTMLInputElement>(SECRET_INPUTS)) {
		const masked = '•'.repeat(input.value.length);
		input.value = masked;
		input.setAttribute('value', masked);
	}
}

/**
 * Cartes à deux faces, sur la COPIE seulement : l'image ignore `backface-visibility` et dessinait
 * le verso, à l'envers, par-dessus le recto (la réponse d'une question en cours). Chaque carte dit
 * sa face montrée par `data-capture-face` ; `data-capture-flip` est ce qui tourne.
 */
export function flattenFlipCards(copy: ParentNode): void {
	const set = (selector: string, styles: Record<string, string>) => {
		for (const element of copy.querySelectorAll<HTMLElement>(selector)) {
			for (const [name, value] of Object.entries(styles)) {
				element.style.setProperty(name, value, 'important');
			}
		}
	};
	const flat = { transform: 'none', transition: 'none' };
	set('[data-capture-flip]', { ...flat, 'transform-style': 'flat' });
	set('[data-capture-face="shown"]', { ...flat, 'backface-visibility': 'visible' });
	// Transparente plutôt que retirée : la carte garde sa hauteur
	set('[data-capture-face="hidden"]', { ...flat, opacity: '0' });
}

/** Barres de défilement : dessinées en gros traits gris par-dessus les formules, jamais à l'écran */
function hideScrollbars(copy: ParentNode): void {
	const style = document.createElement('style');
	style.textContent =
		'*{scrollbar-width:none!important}*::-webkit-scrollbar{display:none!important}';
	copy.prepend(style);
}

const maskPlugin: SnapdomPlugin = {
	name: 'mask-secrets',
	afterClone({ clone }) {
		// Copie absente : mieux vaut pas d'image qu'une image non masquée
		if (!clone) throw new Error('Copie de la page absente');
		maskSecrets(clone);
		flattenFlipCards(clone);
		hideScrollbars(clone);
	}
};

async function draw(): Promise<Blob> {
	const { snapdom } = await import('@zumer/snapdom');
	return snapdom.toBlob(document.body, {
		format: 'jpeg',
		quality: 0.8,
		clip: 'viewport',
		scale: 1,
		dpr: window.innerWidth < PHONE_MAX_WIDTH ? 2 : 1,
		backgroundColor: getComputedStyle(document.body).backgroundColor,
		// Le panneau du signalement s'exclut lui-même (`data-capture="exclude"`)
		exclude: '[data-slot="dialog-overlay"]',
		// Garde la place : la page ne se réorganise pas sur l'image
		excludeMode: 'hide',
		plugins: [maskPlugin]
	});
}

/** Image de ce qui est à l'écran ; `null` si elle rate ou tarde : le signalement part sans. */
export async function capturePage(): Promise<Blob | null> {
	let timer: ReturnType<typeof setTimeout> | undefined;
	const late = new Promise<null>((done) => {
		timer = setTimeout(() => done(null), TIMEOUT_MS);
	});
	try {
		const blob = await Promise.race([draw(), late]);
		return blob?.type === 'image/jpeg' && blob.size > 0 ? blob : null;
	} catch {
		return null;
	} finally {
		clearTimeout(timer);
	}
}
