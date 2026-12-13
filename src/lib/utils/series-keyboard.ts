/**
 * Clavier de MathLive dans le calque plein écran des séries (écart E102)
 * ======================================================================
 *
 * Au téléphone, MathLive fait de la place au clavier en allongeant le bas du `body`.
 * Mais la série défile dans son calque fixe (`.series-fullscreen`), pas dans la page :
 * cette place ne sert à rien, la case et « Valider » restaient sous le clavier.
 *
 * La page suit donc la hauteur du clavier (`watchMathKeyboard`), en réserve autant en
 * bas du calque, puis fait remonter la carte de la case (`scrollAboveKeyboard`) :
 * case et « Valider » au-dessus du clavier, l'élève valide sans le fermer.
 *
 * Marquage dans les cartes : `data-keyboard-zone` sur la carte, `data-keyboard-keep`
 * sur ce qui doit rester visible avec la case (le bouton « Valider »).
 */

/** Place du bouton « Fermer le clavier » posé au-dessus du clavier (`MathKeyboardClose`) */
export const KEYBOARD_CLOSE_SPACE = 52;

/** Jour laissé entre la carte et le bord (haut du calque ou haut du clavier), en px */
const MARGIN = 8;

/**
 * Suit l'ouverture et la taille du clavier de MathLive : `onChange` reçoit sa hauteur
 * (0 quand il est fermé). Le clavier (`window.mathVirtualKeyboard`) n'existe qu'une fois
 * MathLive chargé : on s'y accroche au premier focus venu, comme `MathKeyboardClose`.
 * Rend la fonction qui détache tout.
 */
export function watchMathKeyboard(onChange: (height: number) => void): () => void {
	let keyboard: typeof window.mathVirtualKeyboard | undefined;
	const update = () => {
		onChange(keyboard?.visible ? keyboard.boundingRect.height : 0);
	};
	const attach = () => {
		if (keyboard || !window.mathVirtualKeyboard) return;
		keyboard = window.mathVirtualKeyboard;
		keyboard.addEventListener('virtual-keyboard-toggle', update);
		keyboard.addEventListener('geometrychange', update);
		update();
	};
	attach();
	document.addEventListener('focusin', attach);
	return () => {
		document.removeEventListener('focusin', attach);
		keyboard?.removeEventListener('virtual-keyboard-toggle', update);
		keyboard?.removeEventListener('geometrychange', update);
	};
}

/**
 * Fait défiler `container` pour que la case `focused` et le « Valider » de sa carte
 * finissent au-dessus de `keyboardTop` (coordonnées de l'écran). Carte trop haute
 * pour la place libre : la case reste visible, « Valider » tant pis (l'élève fait
 * défiler). Rien à faire : rien ne bouge.
 */
export function scrollAboveKeyboard(
	container: HTMLElement,
	focused: Element,
	keyboardTop: number
): void {
	const field = focused.getBoundingClientRect();
	const keep = focused.closest('[data-keyboard-zone]')?.querySelector('[data-keyboard-keep]');
	const bottom = Math.max(field.bottom, keep?.getBoundingClientRect().bottom ?? field.bottom);
	const top = container.getBoundingClientRect().top;

	// Assez pour passer au-dessus du clavier, jamais au point de cacher la case en haut
	const needed = bottom + MARGIN - keyboardTop;
	const allowed = field.top - top - MARGIN;
	const delta = Math.min(needed, allowed);
	if (needed <= 0 || delta <= 0) return;
	container.scrollTop += delta;
}
