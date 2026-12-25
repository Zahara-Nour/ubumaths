/**
 * Formule écrite dans du gras (`**le volume est divisé par $27$**`, V401)
 * =======================================================================
 *
 * La graisse posée sur `<math-span>` est héritée par son shadow DOM : lettres,
 * chiffres et signes prennent la police grasse. Restent maigres ce que MathLive ne
 * dessine pas avec une police qui a un gras : grands délimiteurs et racines (polices
 * `KaTeX_Size…`), flèches (SVG), barres de fraction et de racine (CSS). Une feuille
 * adoptée les épaissit (cf. `mathlive-no-strike.ts`).
 *
 * Seuls les SVG sans épaisseur propre : le trait de `\\cancel` ou d'`\\enclose` a la sienne,
 * en pixels, et 30 y couvriraient la formule.
 *
 * Sans `!important` : les barres propres à un jeu de polices (`mathlive-fonts.ts`)
 * l'emportent.
 *
 * @module components/markdown/mathlive-bold
 */

const BOLD_RULES = `
[class*="ML__delim-size"], .ML__delim-mult { -webkit-text-stroke: 0.03em currentColor; }
.ML__latex svg:not([stroke-width]) { stroke: currentColor; stroke-width: 30; }
.ML__frac-line::after, .ML__sqrt-line::before { min-height: 0.07em; }
`;

let sheet: CSSStyleSheet | null | undefined;

/** La feuille, créée une fois ; `null` hors navigateur */
function boldSheet(): CSSStyleSheet | null {
	if (sheet !== undefined) return sheet;
	if (typeof CSSStyleSheet === 'undefined') {
		sheet = null;
		return null;
	}
	const created = new CSSStyleSheet();
	created.replaceSync(BOLD_RULES);
	sheet = created;
	return created;
}

/** Épaissit les morceaux sans police grasse de cette formule ; rend l'annulation */
export function boldFormula(host: HTMLElement): (() => void) | undefined {
	const shadow = host.shadowRoot;
	const rules = boldSheet();
	if (!shadow || !rules || !('adoptedStyleSheets' in shadow)) return undefined;
	shadow.adoptedStyleSheets = [...shadow.adoptedStyleSheets, rules];
	return () => {
		shadow.adoptedStyleSheets = shadow.adoptedStyleSheets.filter((other) => other !== rules);
	};
}
