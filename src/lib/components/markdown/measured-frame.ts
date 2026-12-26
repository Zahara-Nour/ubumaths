/**
 * Cadre arrondi MESURÉ autour d'une partie de formule
 * ===================================================
 *
 * MathLive 0.111.4 retire `display` de `\htmlStyle` : un cadre posé par
 * `\htmlStyle{border:…}` a la hauteur de la police, et fractions, racines,
 * grandes parenthèses en débordent. `\bbox` a la bonne taille mais des coins
 * carrés, `\enclose{roundedbox}` se décale (arnog/mathlive#3108, ouverte).
 * Décision de David (2026-12-09) : le cadre est mesuré et dessiné par-dessus,
 * comme sur `/demo/structure` (`InteractiveFormula.svelte`, `contentRect`).
 *
 * - LaTeX (`framedLatex`, `#lib/utils/measured-frame-latex.ts`) : la partie
 *   est marquée `\class{cadre-mesure}{…}`, avec une cale de chaque côté.
 * - Écran (`measuredFrames`, attachement d'un `<math-span>`) : les caractères
 *   de la partie sont mesurés dans le shadow DOM (nœuds texte, barres de
 *   fraction, SVG des racines et grands délimiteurs) ; un cadre arrondi est
 *   posé par-dessus, dans le shadow DOM, de la couleur de la partie. Il se
 *   recale quand la formule se rend (rendu paresseux de MathLive), change de
 *   taille (polices chargées après coup, fenêtre) ou finit une transition (carte
 *   retournée). Coordonnées ramenées au repère de la formule : juste sous une
 *   mise à l'échelle ou une carte retournée (miroir).
 */

import {
	MEASURED_FRAME_CLASS,
	MEASURED_FRAME_PAD_X as PAD_X,
	MEASURED_FRAME_PAD_Y as PAD_Y
} from '#lib/utils/measured-frame-latex.ts';

// Constantes
const LAYER_ATTRIBUTE = 'data-measured-frames';
/** Tolérance de l'arrondi du rembourrage, en px */
const EPSILON = 1e-3;

interface Box {
	left: number;
	top: number;
	right: number;
	bottom: number;
}

/** Repère de la formule : point de l'écran → point dans la formule (transformation affine) */
type ToLocal = (x: number, y: number) => { x: number; y: number };

/**
 * Trois sondes aux coins connus du calque donnent la transformation de la
 * formule à l'écran (échelle, miroir d'une carte retournée) ; on l'inverse.
 */
function localFrame(layer: HTMLElement): ToLocal | null {
	const probes = [
		[0, 0],
		[100, 0],
		[0, 100]
	].map(([x, y]) => {
		const probe = document.createElement('span');
		probe.style.cssText = `position:absolute;left:${x}px;top:${y}px;width:0;height:0`;
		layer.append(probe);
		return probe;
	});
	const [o, u, v] = probes.map((p) => {
		const r = p.getBoundingClientRect();
		return { x: r.left, y: r.top };
	});
	for (const p of probes) p.remove();
	// Écran = o + (lx/100)·(u − o) + (ly/100)·(v − o)
	const ax = (u.x - o.x) / 100;
	const ay = (u.y - o.y) / 100;
	const bx = (v.x - o.x) / 100;
	const by = (v.y - o.y) / 100;
	const det = ax * by - bx * ay;
	if (Math.abs(det) < 1e-9) return null; // carte vue par la tranche : rien à mesurer
	return (x, y) => {
		const dx = x - o.x;
		const dy = y - o.y;
		return { x: (dx * by - bx * dy) / det, y: (ax * dy - dx * ay) / det };
	};
}

/** Rectangle de l'écran ramené dans la formule (ses quatre coins) */
function toLocalBox(r: DOMRect, toLocal: ToLocal): Box {
	const corners = [
		toLocal(r.left, r.top),
		toLocal(r.right, r.top),
		toLocal(r.left, r.bottom),
		toLocal(r.right, r.bottom)
	];
	return {
		left: Math.min(...corners.map((c) => c.x)),
		right: Math.max(...corners.map((c) => c.x)),
		top: Math.min(...corners.map((c) => c.y)),
		bottom: Math.max(...corners.map((c) => c.y))
	};
}

function union(a: Box | null, b: Box): Box {
	if (!a) return b;
	return {
		left: Math.min(a.left, b.left),
		top: Math.min(a.top, b.top),
		right: Math.max(a.right, b.right),
		bottom: Math.max(a.bottom, b.bottom)
	};
}

/**
 * Zone des caractères de la partie, caractère par caractère (comme
 * `contentRect` de `InteractiveFormula`) : la boîte d'un élément compterait les
 * cales invisibles de MathLive, et la police seule laisserait dépasser les
 * fractions.
 */
function contentBox(element: Element, toLocal: ToLocal): Box | null {
	let box: Box | null = null;
	const add = (r: DOMRect) => {
		if (r.width === 0 && r.height === 0) return;
		box = union(box, toLocalBox(r, toLocal));
	};
	const range = document.createRange();
	const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
	for (let node = walker.nextNode(); node; node = walker.nextNode()) {
		// U+200B : MathLive en pose dans `ML__vlist-s` ; `trim` le garde
		if (!node.textContent?.replace(/\u200b/g, '').trim()) continue;
		range.selectNodeContents(node);
		for (const r of range.getClientRects()) add(r);
	}
	for (const extra of element.querySelectorAll('svg, .ML__frac-line')) {
		add(extra.getBoundingClientRect());
	}
	return box;
}

/**
 * Couleur du cadre : celle des caractères de la partie. MathLive pose la
 * couleur de `\textcolor` sur chaque caractère, pas sur le marqueur.
 */
function partColor(part: Element): string {
	const walker = document.createTreeWalker(part, NodeFilter.SHOW_TEXT);
	for (let node = walker.nextNode(); node; node = walker.nextNode()) {
		if (node.textContent?.replace(/\u200b/g, '').trim() && node.parentElement) {
			return getComputedStyle(node.parentElement).color;
		}
	}
	return getComputedStyle(part).color;
}

/**
 * Attachement d'un `<math-span>` : dessine le cadre de chaque partie marquée.
 * Rend la fonction de nettoyage.
 */
export function measuredFrames(host: HTMLElement): () => void {
	const shadow = host.shadowRoot;
	if (!shadow || typeof ResizeObserver === 'undefined' || !('adoptedStyleSheets' in shadow)) {
		return () => {};
	}

	const layer = document.createElement('div');
	layer.setAttribute(LAYER_ATTRIBUTE, '');
	layer.setAttribute('aria-hidden', 'true');
	layer.style.cssText = 'position:absolute;inset:0;pointer-events:none';
	shadow.append(layer);
	// Style de la formule par une feuille de son shadow DOM, jamais en ligne : le HTML
	// de la page ne porte aucun `style` (garde de sécurité du résultat attendu).
	// `!important` : sans lui, la remise à zéro de la page (`* { padding: 0 }`)
	// l'emporte sur `:host` ; avec, c'est le shadow DOM qui gagne.
	const hostSheet = new CSSStyleSheet();
	shadow.adoptedStyleSheets = [...shadow.adoptedStyleSheets, hostSheet];
	let padding = { top: 0, bottom: 0 };
	function styleHost() {
		// Rembourrage posé seulement s'il sert : un `padding` de la page reste sinon
		const rules = ['position:relative!important'];
		if (padding.top > 0) rules.push(`padding-top:${padding.top}px!important`);
		if (padding.bottom > 0) rules.push(`padding-bottom:${padding.bottom}px!important`);
		hostSheet.replaceSync(`:host{${rules.join(';')}}`);
	}
	styleHost();

	let raf = 0;
	let disposed = false;

	/** Cadre de chaque partie, dans le repère du calque (boîte de la formule, rembourrage compris) */
	function measure(): Array<{ part: Element; frame: Box }> {
		const parts = [...shadow!.querySelectorAll(`.${MEASURED_FRAME_CLASS}`)].filter(
			(p) => !layer.contains(p)
		);
		const toLocal = parts.length > 0 ? localFrame(layer) : null;
		const out: Array<{ part: Element; frame: Box }> = [];
		for (const part of parts) {
			const box = toLocal ? contentBox(part, toLocal) : null;
			if (!box) continue;
			out.push({
				part,
				frame: {
					left: box.left - PAD_X,
					top: box.top - PAD_Y,
					right: box.right + PAD_X,
					bottom: box.bottom + PAD_Y
				}
			});
		}
		return out;
	}

	/**
	 * Place en hauteur : la formule est rembourrée juste assez pour contenir ses
	 * cadres (fraction, racine), comme l'ancien cadre `inline-block` ; sinon un
	 * conteneur qui défile (verso d'une carte) les rognerait et la ligne voisine
	 * les toucherait. Rend vrai si le rembourrage a changé (mesure à refaire).
	 */
	function makeRoom(frames: Array<{ frame: Box }>): boolean {
		const padTop = padding.top;
		const padBottom = padding.bottom;
		const top = Math.min(...frames.map((f) => f.frame.top));
		const bottom = Math.max(...frames.map((f) => f.frame.bottom));
		// Sans rembourrage, le haut du cadre serait à `top − padTop` : il en faut `padTop − top`
		// `− EPSILON` : un entier au bruit flottant près n'ajoute pas un pixel (oscillation)
		const wantedTop = frames.length ? Math.ceil(Math.max(0, padTop - top) - EPSILON) : 0;
		// Hauteur sans rembourrage du bas : le cadre en dépasse de `bottom − (hauteur − padBottom)`
		const height = layer.clientHeight;
		const wantedBottom = frames.length
			? Math.ceil(Math.max(0, bottom - (height - padBottom)) - EPSILON)
			: 0;
		if (wantedTop === padTop && wantedBottom === padBottom) return false;
		padding = { top: wantedTop, bottom: wantedBottom };
		styleHost();
		return true;
	}

	function draw() {
		raf = 0;
		if (disposed) return;
		let measured = measure();
		// Le rembourrage déplace la formule, parfois d'une fraction de pixel en plus
		// (alignement au pixel) : mesure refaite jusqu'à ce qu'il ne change plus
		for (let pass = 0; pass < 3 && makeRoom(measured); pass++) measured = measure();
		layer.replaceChildren(
			...measured.map(({ part, frame: box }) => {
				const frame = document.createElement('div');
				frame.style.cssText = [
					'position:absolute',
					'box-sizing:border-box',
					'border-radius:4px',
					`border:1px solid ${partColor(part)}`,
					`left:${box.left}px`,
					`top:${box.top}px`,
					`width:${box.right - box.left}px`,
					`height:${box.bottom - box.top}px`
				].join(';');
				return frame;
			})
		);
	}

	function schedule() {
		if (!raf && !disposed) raf = requestAnimationFrame(draw);
	}

	/** Seule une transition d'un ancêtre de la formule (carte retournée) la déplace */
	function onTransitionEnd(event: Event) {
		if (event.target instanceof Node && event.target.contains(host)) schedule();
	}

	// Rendu de MathLive (paresseux, à l'entrée dans l'écran) ou nouveau contenu
	const mutations = new MutationObserver((records) => {
		if (records.some((r) => !layer.contains(r.target) && r.target !== layer)) schedule();
	});
	mutations.observe(shadow, { childList: true, subtree: true });
	// Taille qui change : polices chargées, fenêtre, carte affichée
	const resizes = new ResizeObserver(schedule);
	resizes.observe(host);
	// Fin d'une transition (carte retournée) : mesurée en perspective, à refaire
	const ownerDocument = host.ownerDocument;
	ownerDocument.addEventListener('transitionend', onTransitionEnd, true);
	void ownerDocument.fonts?.ready.then(schedule);
	schedule();

	return () => {
		disposed = true;
		if (raf) cancelAnimationFrame(raf);
		mutations.disconnect();
		resizes.disconnect();
		ownerDocument.removeEventListener('transitionend', onTransitionEnd, true);
		layer.remove();
		shadow.adoptedStyleSheets = shadow.adoptedStyleSheets.filter((sheet) => sheet !== hostSheet);
	};
}
