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
 * exercice) porte `data-capture="exclude"` : sa place reste vide sur l'image. Ailleurs, les textes tapés dans un champ sont remplacés par
 * des points sur la copie ; une réponse en maths (`math-field`) reste lisible.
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
const TEXT_INPUTS =
	'input:not([type="checkbox"], [type="radio"], [type="range"], [type="color"], [type="button"], [type="submit"], [type="reset"])';
const EDITABLE = '[contenteditable]:not([contenteditable="false"]), .cm-content';

// Functions

/** `routeId` : `page.route.id`, `null` sur une adresse inconnue (page 404). */
export function canCapturePage(routeId: string | null | undefined): boolean {
	return !routeId?.split('/').some((segment) => PRIVATE_SEGMENTS.has(segment));
}

function dots(text: string): string {
	return text.replace(/\S/g, '•');
}

/** Masque, sur la COPIE seulement, ce qui a été tapé dans un champ. */
export function maskTypedText(copy: ParentNode): void {
	for (const input of copy.querySelectorAll<HTMLInputElement>(TEXT_INPUTS)) {
		// Date, nombre : des points y seraient refusés, le champ devient du texte
		const masked = dots(input.value);
		if (!masked) continue;
		input.type = 'text';
		input.value = masked;
		input.setAttribute('value', masked);
	}
	for (const area of copy.querySelectorAll('textarea')) {
		const masked = dots(area.value);
		area.value = masked;
		area.textContent = masked;
	}
	for (const editable of copy.querySelectorAll(EDITABLE)) {
		// MathLive rend son champ éditable : la réponse en maths, annoncée, reste lisible
		if (editable.closest('math-field')) continue;
		const walker = document.createTreeWalker(editable, NodeFilter.SHOW_TEXT);
		while (walker.nextNode()) {
			walker.currentNode.nodeValue = dots(walker.currentNode.nodeValue ?? '');
		}
	}
}

const maskPlugin: SnapdomPlugin = {
	name: 'mask-typed-text',
	afterClone({ clone }) {
		// Copie absente : mieux vaut pas d'image qu'une image non masquée
		if (!clone) throw new Error('Copie de la page absente');
		maskTypedText(clone);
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
