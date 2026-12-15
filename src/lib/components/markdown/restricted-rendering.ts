/**
 * Rendu RESTREINT du markdown — contexte des composants markdown
 * ==============================================================
 *
 * Le chat élève affiche le contenu tapé par un élève à d'AUTRES élèves (des
 * mineurs). Audit du 2026-10-03 : avec le rendu complet, un message faisait
 * charger à chaque lecteur une URL choisie par l'auteur (fuite d'adresse IP) —
 * image ou vidéo externe, formule MathLive `\htmlStyle{background-image:url(…)}`,
 * bloc ubumark (```trig, ```figure…) recopié depuis un bloc de code.
 *
 * Décision S1 de David (2026-10-03) — en mode restreint :
 * - texte, marques en ligne, listes, citations, code (en TEXTE) ;
 * - formules rendues SAUF si elles contiennent une commande MathLive capable de
 *   poser style, classe, identifiant, données ou lien (alors : texte) — ou si
 *   elles dépassent les bornes de rendu (longueur, imbrication ; 2026-10-05) ;
 * - images : seulement depuis le stockage Supabase du projet ;
 * - ni vidéo, ni bloc spécial (affiché comme bloc de code).
 *
 * Le filtrage se fait au RENDU : le contenu stocké n'est pas modifié. Le mode
 * normal (cours, exercices, fiches) n'est pas touché.
 *
 * Un rendu imbriqué sous un rendu restreint reste restreint : le mode ne se
 * relâche jamais en descendant.
 *
 * @module components/markdown/restricted-rendering
 */

import { getContext, hasContext, setContext } from 'svelte';
import type { ASTNode, BlockNode, DocumentNode } from '#lib/ubumark/index.ts';
import { exceedsMathNestingLimits } from '#lib/questions/student-answer-safety.ts';

const RESTRICTED_RENDERING_KEY = Symbol('markdown-restricted-rendering');

type FlagGetter = () => boolean;

/** Poser le mode pour les descendants ; un parent restreint l'impose. */
export function provideRestrictedRendering(get: () => boolean | undefined): void {
	const parent = readRestrictedRendering();
	setContext<FlagGetter>(RESTRICTED_RENDERING_KEY, () => parent() || get() === true);
}

/** Le rendu est-il restreint ? Repli : non (rendu complet, comme avant). */
export function readRestrictedRendering(): FlagGetter {
	return hasContext(RESTRICTED_RENDERING_KEY)
		? getContext<FlagGetter>(RESTRICTED_RENDERING_KEY)
		: () => false;
}

// ============================================================================
// MÉDIAS DU PROJET SEULEMENT (cahier de texte)
// ============================================================================

const PROJECT_MEDIA_ONLY_KEY = Symbol('markdown-project-media-only');

/**
 * Vidéos du seul stockage du projet (décision de David du 2026-11-06, audit de
 * #2435) : le cahier de texte est lu par des visiteurs anonymes (lien public) ;
 * une vidéo hébergée ailleurs — YouTube compris — ferait partir leur adresse IP
 * chez l'hébergeur au simple affichage. Elle devient un lien, à ouvrir au clic.
 *
 * Étendu aux formules à commande à attributs (2026-11-08) et aux images
 * (2026-11-09, `ImageDisplay` : lien). Plus léger que le rendu restreint : les
 * autres blocs et formules restent rendus. Un parent l'impose à ses descendants.
 */
export function provideProjectMediaOnly(get: () => boolean | undefined): void {
	const parent = readProjectMediaOnly();
	setContext<FlagGetter>(PROJECT_MEDIA_ONLY_KEY, () => parent() || get() === true);
}

/** Les vidéos sont-elles limitées au stockage du projet ? Repli : non. */
export function readProjectMediaOnly(): FlagGetter {
	return hasContext(PROJECT_MEDIA_ONLY_KEY)
		? getContext<FlagGetter>(PROJECT_MEDIA_ONLY_KEY)
		: () => false;
}

// ============================================================================
// FORMULES
// ============================================================================

/**
 * Commandes MathLive (0.10x, 0.111) qui écrivent dans le DOM autre chose que des
 * symboles : style CSS libre (`\htmlStyle`, alias `\style`), classe
 * (`\class`, `\htmlClass`), identifiant (`\cssId`, `\htmlId`), attributs
 * `data-` (`\htmlData`), lien (`\href`, `\url` par précaution), cadres dont
 * les paramètres sont recopiés dans le style (`\enclose` : `mathbackground`,
 * `padding`, `shadow` ; `\bbox`). Et les définitions de macros, qui
 * permettraient de les cacher.
 */
export const UNSAFE_MATH_COMMANDS = [
	// Style, classes, attributs, liens : posés tels quels dans le DOM
	'htmlStyle',
	'style',
	'class',
	'htmlClass',
	'cssId',
	'htmlId',
	'htmlData',
	'href',
	'url',
	'enclose',
	'bbox',
	// Couleurs : une couleur non reconnue est recopiée TELLE QUELLE dans `style=`
	// (`\colorbox{zz;background-image:url(…)}` — audit du 2026-10-03)
	'color',
	'textcolor',
	'colorbox',
	'fcolorbox',
	// Polices : la valeur devient `font-family` / `font-weight` / `font-style`
	'fontfamily',
	'fontseries',
	'fontshape',
	// Dimensions et déplacements : une valeur libre finit en marge / position
	'raise',
	'lower',
	'raisebox',
	'rule',
	'hskip',
	'hspace',
	'hspace*',
	'kern',
	'mkern',
	'mskip',
	'mspace',
	'the',
	// Épaisseur de trait libre (MathLive 0.111) : une barre de fraction géante
	'genfrac',
	// Définitions de macros : contourneraient toute liste
	'def',
	'gdef',
	'edef',
	'xdef',
	'let',
	'newcommand',
	'renewcommand',
	'providecommand',
	'DeclareMathOperator',
	'csname'
] as const;

/**
 * Commandes MathLive à argument libre EXAMINÉES et sûres : l'argument n'atteint
 * jamais un style ni un attribut. Accents (un caractère), code de caractère,
 * option d'alignement (`\cfrac[l]`, `\smash[t]`).
 * Garde : `mathlive-commandes-a-valeur.test.ts` échoue si MathLive ajoute une
 * commande à argument libre absente des deux listes.
 */
export const REVIEWED_SAFE_MATH_COMMANDS = [
	'"',
	"'",
	'.',
	'=',
	'^',
	'`',
	'~',
	'c',
	'char',
	'unicode',
	'cfrac',
	'smash'
] as const;

/**
 * Macros par défaut de MathLive (0.111.4) dont le DÉVELOPPEMENT contient une commande
 * interdite, EXAMINÉES et sûres : les valeurs y sont fixes (`\enclose{actuarial}`,
 * `\enclose{phasorangle}`, `\mkern-1.2mu`, `\rule` et `\raise` de dimensions fixes) ;
 * `#1` n'est que le contenu de la formule, jamais un style ni un attribut. Le filtre
 * lit le texte écrit, pas le développement : une macro nouvelle à valeur libre
 * passerait sous son nom. Un seul niveau de développement est regardé : chaque macro
 * listée doit être sûre quel que soit son argument (une macro qui en appelle une autre
 * de la liste l'est aussi). Garde : `restricted-rendering-macros.test.ts` échoue si
 * MathLive ajoute une telle macro absente de cette liste (ancien écart T26).
 */
export const REVIEWED_SAFE_MATHLIVE_MACROS = [
	'strut',
	'phase',
	'angl',
	'angln',
	'anglr',
	'anglk',
	'colondash',
	'Colondash',
	'dashcolon',
	'Dashcolon',
	'simcolon',
	'Simcolon',
	'simcoloncolon',
	'approxcolon',
	'Approxcolon',
	'approxcoloncolon',
	'tripledash'
] as const;

// `\nom` suivi d'autre chose qu'une lettre (`\displaystyle` ≠ `\style`)
// Les noms peuvent contenir `*` (`hspace*`) : échappés pour la regex
const escapeRegex = (name: string): string => name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const UNSAFE_MATH_REGEX = new RegExp(
	`\\\\(?:${UNSAFE_MATH_COMMANDS.map(escapeRegex).join('|')})(?![A-Za-z])`
);

/** La formule contient-elle une commande interdite en mode restreint ? */
export function hasUnsafeMathCommand(latex: string): boolean {
	return UNSAFE_MATH_REGEX.test(latex);
}

/**
 * La formule est-elle refusée en mode restreint (rendue en TEXTE, jamais par
 * MathLive) ? Commande interdite (S1), ou formule hors bornes de rendu — trop
 * longue ou trop imbriquée : `\left(\dfrac{…}{1}\right)` ×13 fait produire
 * 4 Mo de HTML et bloque la page du lecteur (PR #832, mêmes plafonds que la
 * réponse d'élève lue par le prof : `exceedsMathNestingLimits`).
 */
export function isRefusedRestrictedFormula(latex: string): boolean {
	return hasUnsafeMathCommand(latex) || exceedsMathNestingLimits(latex);
}

// ============================================================================
// IMAGES
// ============================================================================

/**
 * L'image vient-elle du stockage Supabase du projet ? Seule source admise en
 * mode restreint : même origine que `supabaseUrl`, chemin sous
 * `/storage/v1/object/` (public, signé ou authentifié). `src` est l'adresse
 * BRUTE du contenu : un chemin relatif, `//hôte/…` ou `data:` n'est pas une URL
 * absolue, donc refusé.
 */
export function isProjectStorageImage(src: string, supabaseUrl: string): boolean {
	try {
		const base = new URL(supabaseUrl);
		const url = new URL(src);
		return (
			(url.protocol === 'https:' || url.protocol === 'http:') &&
			url.origin === base.origin &&
			url.pathname.startsWith('/storage/v1/object/')
		);
	} catch {
		return false;
	}
}

// ============================================================================
// BLOCS SPÉCIAUX
// ============================================================================

/**
 * Ouverture de bloc de code (` ``` ` ou `~~~`), éventuellement en retrait, dans
 * une citation ou un item de liste, suivie d'une langue.
 */
const FENCE_WITH_INFO_REGEX =
	/^((?:[ \t]*>)*[ \t]*(?:(?:[-*+]|\d+[.)])[ \t]+)*)(`{3,}|~{3,})[ \t]*[^`\s][^`\n]*$/gm;

/**
 * Retirer la langue de toutes les ouvertures de blocs de code : ```trig,
 * ```figure, ```courbe… deviennent de simples blocs de code, affichés en
 * texte. (Les clôtures n'ont pas de langue : intactes.)
 */
export function stripFenceLanguages(markdown: string): string {
	return markdown.replace(FENCE_WITH_INFO_REGEX, '$1$2');
}

/** Types de nœuds ubumark admis tels quels en mode restreint (liste blanche). */
const ALLOWED_NODE_TYPES: ReadonlySet<string> = new Set([
	'document',
	'paragraph',
	'heading',
	'list',
	'list-item',
	'blockquote',
	'code-block',
	'math-block',
	'horizontal-rule',
	'table',
	'image',
	'video'
]);

/** Libellé du bloc remplacé (rendu en bloc de code, donc échappé). */
export const RESTRICTED_BLOCK_PLACEHOLDER = '[bloc non affiché dans la discussion]';

/**
 * Filet de sécurité : tout nœud de BLOC hors liste blanche qui aurait échappé
 * à `stripFenceLanguages` (figure, courbe, cercle trigo, arbre…) devient un
 * bloc de code neutre. Copie : l'AST mis en cache n'est jamais modifié.
 * Les nœuds en ligne (texte, formule, lien…) ne sont pas concernés : seuls les
 * conteneurs de blocs sont parcourus.
 */
export function restrictDocument(doc: DocumentNode): DocumentNode {
	return withoutInlineColor({ ...doc, children: doc.children.map(restrictBlock) });
}

/**
 * Texte coloré `[…]{.orange}` (ADR 0042) : le chat n'affiche aucune couleur.
 * Les composants l'ignorent déjà en rendu restreint ; on la retire aussi de
 * l'arbre (seconde défense, audit de #2933). Copie : l'entrée n'est pas modifiée.
 */
function withoutInlineColor<T>(value: T): T {
	if (Array.isArray(value)) return value.map(withoutInlineColor) as T;
	if (value === null || typeof value !== 'object') return value;
	const copy: Record<string, unknown> = {};
	for (const [key, child] of Object.entries(value)) {
		if (key === 'color' || key === 'unknownClasses') {
			const type = (value as { type?: unknown }).type;
			if (type === 'text' || type === 'math-inline') continue;
		}
		copy[key] = withoutInlineColor(child);
	}
	return copy as T;
}

function restrictBlock(node: BlockNode): BlockNode {
	return replaceBlocks(node, (block) =>
		ALLOWED_NODE_TYPES.has(block.type) ? null : RESTRICTED_BLOCK_PLACEHOLDER
	);
}

/** Libellé d'un bloc spécial du cahier écarté (rendu en bloc de code, donc échappé). */
export const CAHIER_BLOCK_PLACEHOLDER = '[bloc non affiché : mise en forme non autorisée]';

/**
 * Cahier de texte (page élève et lien public, lecteurs anonymes) : décision de David du
 * 2026-11-08, comme les vidéos (2026-11-06). Un bloc spécial (cercle trigo, tableau de
 * variations…) dont une chaîne porte une commande MathLive à attributs (`\htmlStyle`,
 * `\href`… : `UNSAFE_MATH_COMMANDS`) ferait charger une adresse choisie chez le lecteur :
 * il devient un bloc de code neutre. Les autres blocs, et les formules (refusées à leur
 * rendu, `MathInline` / `MathBlock`), sont gardés. Copie : l'AST en cache n'est pas modifié.
 */
export function neutralizeUnsafeBlocks(doc: DocumentNode): DocumentNode {
	return {
		...doc,
		children: doc.children.map((node) =>
			replaceBlocks(node, (block) =>
				!ALLOWED_NODE_TYPES.has(block.type) && hasUnsafeMathCommand(JSON.stringify(block))
					? CAHIER_BLOCK_PLACEHOLDER
					: null
			)
		)
	};
}

/**
 * Parcourt les conteneurs de blocs (racine, citations, items de liste) ; `placeholderFor`
 * rend le libellé du bloc de code qui remplace un bloc, ou `null` pour le garder.
 */
function replaceBlocks(
	node: BlockNode,
	placeholderFor: (block: BlockNode) => string | null
): BlockNode {
	const placeholder = placeholderFor(node);
	if (placeholder !== null) return { type: 'code-block', code: placeholder };
	if (node.type === 'blockquote') {
		return {
			...node,
			children: node.children.map((child) => replaceBlocks(child, placeholderFor))
		};
	}
	if (node.type === 'list') {
		return {
			...node,
			items: node.items.map((item) => ({
				...item,
				children: item.children.map((child: ASTNode) =>
					isBlockLike(child) ? replaceBlocks(child, placeholderFor) : child
				)
			}))
		};
	}
	return node;
}

const INLINE_NODE_TYPES: ReadonlySet<string> = new Set([
	'text',
	'math-inline',
	'link',
	'line-break',
	'blank',
	'hashtag',
	'mention',
	'hint-reference',
	'internal-link',
	'curriculum-point'
]);

function isBlockLike(node: ASTNode): node is BlockNode {
	return !INLINE_NODE_TYPES.has(node.type);
}
