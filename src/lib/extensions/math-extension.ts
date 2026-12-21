/**
 * TipTap Extensions for Mathematical Formula Support
 * ===================================================
 *
 * Custom TipTap node extensions that integrate MathLive for interactive
 * mathematical formula editing within rich text content.
 *
 * Features:
 * - Inline math formulas (within text flow)
 * - Block math formulas (centered, larger)
 * - Automatic pattern detection via InputRules
 * - Interactive MathLive fields with keyboard navigation
 * - Read-only mode for display
 *
 * Supported Syntax:
 * - $...$ : LaTeX syntax for inline math (e.g., $x^2$)
 * - ~...~ : Custom syntax for inline math (e.g., ~x^2~)
 * - $$...$$ : LaTeX syntax for block math
 * - ~~...~~ : Custom syntax for block math
 *
 * IMPORTANT - Keyboard Behavior on French Keyboards:
 * The tilde (~) character is a dead key on French keyboards, requiring a
 * space or another character after the closing ~ to complete the composition.
 * This is a limitation of the InputRule system which triggers after composition
 * events complete. Example: type "~x~ " (with trailing space) to convert.
 *
 * @see https://tiptap.dev/docs/editor/extensions/custom-extensions
 * @see https://cortexjs.io/mathlive/
 * @module extensions/math-extension
 */

import { Node, mergeAttributes, InputRule } from '@tiptap/core';
import type { NodeViewRendererProps } from '@tiptap/core';
import { Plugin, PluginKey, Selection, NodeSelection, TextSelection } from '@tiptap/pm/state';
import { parseCustomSafe, toLatex, parseLatexSafe, toCustom } from '#lib/mathAST/index.ts';
import { bareDecimalCommasToLatex } from '#lib/utils/french-math.ts';
import {
	ajouterLigne,
	aRelationARanger,
	aUneLigneVide,
	CALCUL_ALIGNE_VIDE,
	effacerRelation,
	estCalculCentre,
	MARQUEUR_CURSEUR,
	normaliserCalcul,
	RACCOURCIS_MOTS,
	rangerRelation,
	relationEnCours,
	retirerLigneVide
} from './calcul-aligne';

// ============================================================================
// TYPE DECLARATIONS
// ============================================================================

declare module '@tiptap/core' {
	interface Commands<ReturnType> {
		mathInline: {
			/**
			 * Insert an inline math field
			 */
			insertMathInline: (
				latex?: string,
				syntax?: string,
				originalExpression?: string
			) => ReturnType;
		};
		mathBlock: {
			/**
			 * Insert a block math field
			 */
			insertMathBlock: (latex?: string, syntax?: string, originalExpression?: string) => ReturnType;
			/**
			 * Insère un calcul aligné d'une ligne, le curseur dedans
			 */
			insertCalculAligne: () => ReturnType;
		};
	}
}

/**
 * MathField type with MathLive methods
 */
interface MathFieldElement extends HTMLElement {
	value: string;
	readOnly: boolean;
	position: number;
	readonly lastOffset: number;
	readonly selectionIsCollapsed: boolean;
	inlineShortcuts: Record<string, string | { value: string; after?: string }>;
	focus(): void;
	executeCommand(command: string): void;
	insert(latex: string): boolean;
	getValue(start: number, end: number, format: 'latex'): string;
}

/**
 * Donne au champ un LaTeX contenant {@link MARQUEUR_CURSEUR} et pose le curseur
 * à la place du marqueur, qui disparaît.
 */
function poserAvecCurseur(mathfield: MathFieldElement, latex: string): void {
	mathfield.value = latex;
	for (let p = 0; p < mathfield.lastOffset; p++) {
		if (mathfield.getValue(p, p + 1, 'latex') === MARQUEUR_CURSEUR) {
			mathfield.position = p + 1;
			mathfield.executeCommand('deleteBackward');
			return;
		}
	}
	mathfield.value = latex.replace(MARQUEUR_CURSEUR, '');
}

/**
 * Pose {@link MARQUEUR_CURSEUR} au curseur, sélection d'abord repliée : le
 * marqueur ne doit rien remplacer.
 */
function insererMarqueur(mathfield: MathFieldElement): void {
	const position = mathfield.position;
	mathfield.position = position;
	mathfield.insert(MARQUEUR_CURSEUR);
}

/** Retour arrière seul. */
function estEffacement(event: KeyboardEvent): boolean {
	return (
		event.key === 'Backspace' &&
		!event.shiftKey &&
		!event.metaKey &&
		!event.ctrlKey &&
		!event.altKey
	);
}

/** Cmd+Entrée, Ctrl+Entrée ou Alt+Entrée : nouvelle ligne de calcul aligné. */
function estNouvelleLigne(event: KeyboardEvent): boolean {
	return (
		event.key === 'Enter' && !event.shiftKey && (event.metaKey || event.ctrlKey || event.altKey)
	);
}

/**
 * Move-out event detail from MathLive
 */
interface MoveOutDetail {
	direction: 'forward' | 'backward' | 'upward' | 'downward';
}

/**
 * Convert LaTeX to custom syntax if possible.
 * Falls back to LaTeX if parsing fails.
 *
 * @param latex - LaTeX string from MathLive
 * @returns Object with expression and syntax
 */
function latexToCustomSyntax(latex: string): { expression: string; syntax: 'latex' | 'custom' } {
	const parseResult = parseLatexSafe(latex);
	if (parseResult.ast !== null) {
		try {
			const customExpr = toCustom(parseResult.ast);
			return { expression: customExpr, syntax: 'custom' };
		} catch {
			// toCustom failed, fall back to latex
			return { expression: latex, syntax: 'latex' };
		}
	}
	// Parsing failed, keep as latex
	return { expression: latex, syntax: 'latex' };
}

/**
 * Math Keyboard Navigation Plugin
 * ================================
 * Must be defined at module level (both key AND plugin instance)
 * to avoid "duplicate keyed plugin" errors with multiple editors.
 */
const mathKeyboardNavKey = new PluginKey('mathKeyboardNav');
const mathNodeTypes = ['mathInline', 'mathBlock'];

const mathKeyboardNavPlugin = new Plugin({
	key: mathKeyboardNavKey,
	props: {
		handleKeyDown: (view, event) => {
			// Only handle arrow keys for navigation into/out of math nodes
			if (
				event.key !== 'ArrowRight' &&
				event.key !== 'ArrowLeft' &&
				event.key !== 'ArrowDown' &&
				event.key !== 'ArrowUp'
			) {
				return false;
			}

			const { state } = view;
			const { selection } = state;

			// Only handle text selections (not node selections)
			if (selection instanceof NodeSelection) {
				return false;
			}

			const { $from } = selection;
			const pos = $from.pos;

			// Helper function to focus a mathfield at a given position
			const focusMathfield = (nodePos: number, atStart: boolean): boolean => {
				const domNode = view.nodeDOM(nodePos) as
					(HTMLElement & { mathfield?: MathFieldElement }) | null;

				// If mathfield reference is on wrapper, use it
				if (domNode?.mathfield) {
					event.preventDefault();
					domNode.mathfield.focus();
					domNode.mathfield.executeCommand(atStart ? 'moveToMathfieldStart' : 'moveToMathfieldEnd');
					return true;
				}

				// Fallback: search for math-field element inside the wrapper
				if (domNode) {
					const mathFieldElement = domNode.querySelector('math-field') as MathFieldElement | null;
					if (mathFieldElement) {
						event.preventDefault();
						mathFieldElement.focus();
						mathFieldElement.executeCommand(
							atStart ? 'moveToMathfieldStart' : 'moveToMathfieldEnd'
						);
						return true;
					}
				}
				return false;
			};

			// =================================================================
			// INLINE MATH NAVIGATION (ArrowRight/ArrowLeft within paragraph)
			// =================================================================
			if (event.key === 'ArrowRight') {
				// Check if there's a math node immediately after cursor (inline)
				const nodeAfter = $from.nodeAfter;
				if (nodeAfter && mathNodeTypes.includes(nodeAfter.type.name)) {
					return focusMathfield(pos, true);
				}
			} else if (event.key === 'ArrowLeft') {
				// Check if there's a math node immediately before cursor (inline)
				const nodeBefore = $from.nodeBefore;
				if (nodeBefore && mathNodeTypes.includes(nodeBefore.type.name)) {
					const nodeStartPos = pos - nodeBefore.nodeSize;
					return focusMathfield(nodeStartPos, false);
				}
			}

			// =================================================================
			// BLOCK MATH NAVIGATION (ArrowDown/ArrowUp or ArrowRight/Left at edges)
			// =================================================================
			// Only handle navigation TO mathBlocks. For all other cases, let
			// ProseMirror handle vertical navigation with its default behavior.

			// For ArrowDown/ArrowUp: only proceed if we're at the visual edge
			// of the textblock. This prevents interfering with intra-paragraph
			// navigation (e.g., moving between lines in a multi-line paragraph).
			if (event.key === 'ArrowDown') {
				if (!view.endOfTextblock('down')) {
					return false; // Not at visual bottom - let ProseMirror handle
				}
			} else if (event.key === 'ArrowUp') {
				if (!view.endOfTextblock('up')) {
					return false; // Not at visual top - let ProseMirror handle
				}
			}

			const parent = $from.parent;
			const parentStart = $from.start();
			const parentEnd = parentStart + parent.content.size;
			const isAtEndOfBlock = pos === parentEnd;
			const isAtStartOfBlock = pos === parentStart;

			// Get the depth in the document tree
			const depth = $from.depth;
			if (depth < 1) return false;

			// Check if current paragraph contains inline math nodes.
			// ProseMirror's coordsAtPos can return incorrect values near inline atoms,
			// so we only do manual navigation when inline math is present.
			const hasInlineMath = parent.content.content.some((node) => node.type.name === 'mathInline');

			// Navigate forward (ArrowDown at visual end, or ArrowRight at text end)
			if (event.key === 'ArrowDown' || (event.key === 'ArrowRight' && isAtEndOfBlock)) {
				// Find the next block to navigate to, climbing up the tree if needed.
				// This handles cases like navigating from the last paragraph of a
				// list item to the next list item or the block after the list.
				let nextBlockInfo: { block: typeof parent; pos: number } | null = null;

				for (let d = depth; d >= 1; d--) {
					const ancestorPos = $from.before(d);
					const ancestorParent = $from.node(d - 1);
					const ancestorIndex = $from.index(d - 1);

					if (ancestorIndex < ancestorParent.childCount - 1) {
						// Found a sibling at this level
						const nextSibling = ancestorParent.child(ancestorIndex + 1);
						const nextSiblingPos = ancestorPos + $from.node(d).nodeSize;
						nextBlockInfo = { block: nextSibling, pos: nextSiblingPos };
						break;
					}
				}

				if (nextBlockInfo) {
					const { block: nextBlock, pos: nextBlockPos } = nextBlockInfo;

					if (nextBlock.type.name === 'mathBlock') {
						// Navigate into mathBlock
						return focusMathfield(nextBlockPos, true);
					}

					// For ArrowDown: only manually navigate when current paragraph has
					// inline math (where ProseMirror's default navigation can fail).
					// Otherwise, let ProseMirror handle it normally.
					if (event.key === 'ArrowDown' && hasInlineMath) {
						event.preventDefault();

						// Get current cursor X coordinate
						const currentCoords = view.coordsAtPos(pos);

						// Find the first text position in the next block (could be nested)
						const $nextBlockStart = state.doc.resolve(nextBlockPos + 1);
						const firstTextPos = Selection.near($nextBlockStart, 1);
						const targetStartPos = firstTextPos.$from.pos;
						const nextBlockCoords = view.coordsAtPos(targetStartPos);

						// Try to find a position in the next block at the same X
						const targetPos = view.posAtCoords({
							left: currentCoords.left,
							top: nextBlockCoords.top + 5 // Small offset into the line
						});

						// Verify the found position is actually within the next block's subtree
						if (
							targetPos &&
							targetPos.pos >= nextBlockPos &&
							targetPos.pos <= nextBlockPos + nextBlock.nodeSize
						) {
							view.dispatch(
								state.tr
									.setSelection(TextSelection.create(state.doc, targetPos.pos))
									.scrollIntoView()
							);
						} else {
							// Fallback: use Selection.near to find first valid position
							view.dispatch(state.tr.setSelection(firstTextPos).scrollIntoView());
						}
						return true;
					}
				}
			}

			// Navigate backward (ArrowUp at visual start, or ArrowLeft at text start)
			if (event.key === 'ArrowUp' || (event.key === 'ArrowLeft' && isAtStartOfBlock)) {
				// Find the previous block to navigate to, climbing up the tree if needed.
				// This handles cases like navigating from the first paragraph of a
				// list item to the previous list item or the block before the list.
				let prevBlockInfo: { block: typeof parent; pos: number } | null = null;

				for (let d = depth; d >= 1; d--) {
					const ancestorPos = $from.before(d);
					const ancestorParent = $from.node(d - 1);
					const ancestorIndex = $from.index(d - 1);

					if (ancestorIndex > 0) {
						// Found a previous sibling at this level
						const prevSibling = ancestorParent.child(ancestorIndex - 1);
						const prevSiblingPos = ancestorPos - prevSibling.nodeSize;
						prevBlockInfo = { block: prevSibling, pos: prevSiblingPos };
						break;
					}
				}

				if (prevBlockInfo) {
					const { block: prevBlock, pos: prevBlockPos } = prevBlockInfo;

					if (prevBlock.type.name === 'mathBlock') {
						// Navigate into mathBlock
						return focusMathfield(prevBlockPos, false);
					}

					// For ArrowUp: only manually navigate when current paragraph has
					// inline math (where ProseMirror's default navigation can fail).
					// Otherwise, let ProseMirror handle it normally.
					if (event.key === 'ArrowUp' && hasInlineMath) {
						event.preventDefault();

						// Get current cursor X coordinate
						const currentCoords = view.coordsAtPos(pos);

						// Find the last text position in the previous block (could be nested)
						const prevBlockEndPos = prevBlockPos + prevBlock.nodeSize - 1;
						const $prevBlockEnd = state.doc.resolve(prevBlockEndPos);
						const lastTextPos = Selection.near($prevBlockEnd, -1);
						const targetEndPos = lastTextPos.$from.pos;
						const prevBlockCoords = view.coordsAtPos(targetEndPos);

						// Try to find a position in the previous block at the same X
						const targetPos = view.posAtCoords({
							left: currentCoords.left,
							top: prevBlockCoords.bottom - 5 // Small offset into the line from bottom
						});

						// Verify the found position is actually within the previous block's subtree
						if (
							targetPos &&
							targetPos.pos >= prevBlockPos &&
							targetPos.pos <= prevBlockPos + prevBlock.nodeSize
						) {
							view.dispatch(
								state.tr
									.setSelection(TextSelection.create(state.doc, targetPos.pos))
									.scrollIntoView()
							);
						} else {
							// Fallback: use Selection.near to find last valid position
							view.dispatch(state.tr.setSelection(lastTextPos).scrollIntoView());
						}
						return true;
					}
				}
			}

			return false;
		}
	}
});

/**
 * MathInline Extension
 * ====================
 *
 * Creates inline mathematical formulas that flow within text.
 * Example: "La formule x² + y² s'insère dans le texte."
 *
 * Node Configuration:
 * - group: 'inline' - Can appear within paragraphs
 * - inline: true - Flows with text (not a block)
 * - atom: true - Treated as single unit (can't edit inside as text)
 *
 * Attributes:
 * - latex: string - The LaTeX formula (e.g., "x^2 + y^2")
 *
 * Usage:
 *   editor.commands.insertMathInline('\\frac{a}{b}')
 *
 * Automatic Detection:
 *   Type: $$x^2$$ → Automatically converts to math field
 */
export const MathInline = Node.create({
	name: 'mathInline',
	group: 'inline',
	inline: true,
	atom: true,

	/**
	 * Define node attributes
	 * - latex: The LaTeX formula string (transpiled or raw)
	 * - syntax: Which syntax was used ('latex' for $...$ or 'custom' for ~...~)
	 * - originalExpression: The raw expression before transpilation (for round-trip)
	 */
	addAttributes() {
		return {
			latex: {
				default: ''
			},
			syntax: {
				default: 'latex' // Default for backward compatibility
			},
			originalExpression: {
				default: '' // Default for backward compatibility
			}
		};
	},

	/**
	 * HTML parsing rules
	 * Recognizes <span data-math-inline> tags when loading from HTML
	 * Extracts data-math-syntax and data-math-original attributes
	 */
	parseHTML() {
		return [
			{
				tag: 'span[data-math-inline]',
				getAttrs: (node) => {
					const element = node as HTMLElement;
					return {
						syntax: element.getAttribute('data-math-syntax') || 'latex',
						originalExpression: element.getAttribute('data-math-original') || ''
					};
				}
			}
		];
	},

	/**
	 * HTML rendering rules
	 * Converts node to <span data-math-inline> when serializing to HTML
	 * Includes data-math-syntax and data-math-original for round-trip support
	 */
	renderHTML({ node, HTMLAttributes }) {
		return [
			'span',
			mergeAttributes(
				{
					'data-math-inline': '',
					'data-math-syntax': node.attrs.syntax,
					'data-math-original': node.attrs.originalExpression
				},
				HTMLAttributes
			)
		];
	},

	/**
	 * Custom Node View (DOM representation)
	 * =====================================
	 *
	 * Creates a MathLive <math-field> element for interactive formula editing.
	 *
	 * Process:
	 * 1. Create wrapper span with class 'math-inline-wrapper'
	 * 2. Create <math-field> custom element (from MathLive)
	 * 3. Set initial LaTeX value from node attributes
	 * 4. Configure as read-only if editor is not editable
	 * 5. Listen for input events to sync formula changes back to node
	 *
	 * @param props - NodeViewRendererProps containing node, editor, and getPos
	 */
	addNodeView() {
		return ({ node, editor, getPos }: NodeViewRendererProps) => {
			// Create wrapper element
			const dom = document.createElement('span');
			dom.classList.add('math-inline-wrapper');

			// Create MathLive field (custom web component)
			const mathfield = document.createElement('math-field') as MathFieldElement;

			// Valeur initiale. Virgule nue entre deux chiffres montrée en virgule
			// décimale `{,}`, comme à l'aperçu (ADR 0059) ; le nœud n'est réécrit qu'à
			// la prochaine modification (aucune transaction à l'ouverture).
			mathfield.value = bareDecimalCommasToLatex(node.attrs.latex as string);

			// Style as inline element (CSS handles styling via .math-inline-wrapper)
			mathfield.style.display = 'inline-block';

			// Store mathfield reference on DOM for keyboard navigation plugin
			(dom as unknown as HTMLElement & { mathfield: MathFieldElement }).mathfield = mathfield;

			// If editor is read-only (display mode), make math field read-only too
			if (!editor.isEditable) {
				mathfield.readOnly = true;
				mathfield.setAttribute('readonly', ''); // For CSS targeting
			}

			// Listen for formula changes and update node attributes
			mathfield.addEventListener('input', (e) => {
				const target = e.target as MathFieldElement;
				const pos = getPos();

				// Only update if we have a valid position
				if (typeof pos === 'number') {
					// IMPORTANT: Use a transaction that targets THIS specific node by position
					// Do NOT use updateAttributes() as it operates on the current selection,
					// which may be a different math node, causing state corruption
					const { tr } = editor.state;
					const nodeAtPos = editor.state.doc.nodeAt(pos);

					if (nodeAtPos && nodeAtPos.type.name === 'mathInline') {
						// When user edits via math-field, MathLive returns LaTeX.
						// If original syntax was 'custom', convert back to custom syntax if possible.
						const originalSyntax = nodeAtPos.attrs.syntax as string;
						let newExpression: string;
						let newSyntax: 'latex' | 'custom';

						if (originalSyntax === 'custom') {
							// Try to convert to custom syntax
							const converted = latexToCustomSyntax(target.value);
							newExpression = converted.expression;
							newSyntax = converted.syntax;
						} else {
							// Keep as latex
							newExpression = target.value;
							newSyntax = 'latex';
						}

						tr.setNodeMarkup(pos, undefined, {
							...nodeAtPos.attrs,
							latex: target.value,
							originalExpression: newSyntax === 'custom' ? newExpression : '',
							syntax: newSyntax
						});
						editor.view.dispatch(tr);
					}
				}
			});

			/**
			 * Handle move-out event from MathLive
			 * When user navigates out of mathfield with arrow keys,
			 * return focus to TipTap editor at the appropriate position
			 */
			mathfield.addEventListener('move-out', (e: Event) => {
				const detail = (e as CustomEvent<MoveOutDetail>).detail;
				const pos = getPos();

				if (typeof pos !== 'number') return;

				e.preventDefault();

				const { doc, tr } = editor.state;
				const view = editor.view;

				// Handle vertical navigation (upward/downward) - go to prev/next line
				if (detail.direction === 'upward' || detail.direction === 'downward') {
					// Strategy: Exit mathfield to a position that preserves horizontal context,
					// then dispatch a synthetic arrow key event to let ProseMirror handle
					// vertical navigation (which properly preserves horizontal position).

					const mathfieldRect = mathfield.getBoundingClientRect();
					const centerX = mathfieldRect.left + mathfieldRect.width / 2;
					const centerY = mathfieldRect.top + mathfieldRect.height / 2;

					// Try to find a text position at the horizontal center of the mathfield
					// This gives us a better starting point for vertical navigation
					let exitPos = pos; // Default: before the math node

					const posAtCenter = view.posAtCoords({ left: centerX, top: centerY });
					if (posAtCenter) {
						// Check if this position is on the same line (not inside the math node)
						if (posAtCenter.pos !== pos && posAtCenter.pos !== pos + 1) {
							const coords = view.coordsAtPos(posAtCenter.pos);
							// Verify it's on the same line as the mathfield
							if (coords.top < mathfieldRect.bottom && coords.bottom > mathfieldRect.top) {
								exitPos = posAtCenter.pos;
							}
						}
					}

					// If we couldn't find a position at center, use before/after math node
					// based on direction (gives slightly better X preservation)
					if (exitPos === pos) {
						exitPos = detail.direction === 'downward' ? pos + 1 : pos;
					}

					// Exit mathfield and set cursor
					const selection = TextSelection.create(doc, exitPos);
					view.dispatch(tr.setSelection(selection));
					view.focus();

					// Dispatch synthetic arrow key event to trigger ProseMirror's
					// vertical navigation, which properly handles X position preservation
					setTimeout(() => {
						const keyEvent = new KeyboardEvent('keydown', {
							key: detail.direction === 'downward' ? 'ArrowDown' : 'ArrowUp',
							code: detail.direction === 'downward' ? 'ArrowDown' : 'ArrowUp',
							keyCode: detail.direction === 'downward' ? 40 : 38,
							which: detail.direction === 'downward' ? 40 : 38,
							bubbles: true,
							cancelable: true
						});
						view.dom.dispatchEvent(keyEvent);
					}, 0);

					return;
				}

				// Handle horizontal navigation (forward/backward)
				const targetPos =
					detail.direction === 'forward'
						? pos + 1 // After the math node
						: pos; // Before the math node

				// Check if the position is valid for text selection
				const clampedPos = Math.min(targetPos, doc.content.size);
				const $pos = doc.resolve(clampedPos);

				// Only set text selection if position is inside inline content
				if ($pos.parent.inlineContent) {
					editor.chain().focus().setTextSelection(clampedPos).run();
				} else {
					// Fallback: find nearest valid selection using Selection.near
					const bias = detail.direction === 'forward' ? 1 : -1;
					const nearSelection = Selection.near($pos, bias);
					editor.view.dispatch(tr.setSelection(nearSelection).scrollIntoView());
					editor.view.focus();
				}
			});

			dom.appendChild(mathfield);

			return {
				dom,
				/**
				 * Handle node updates without recreating the DOM.
				 * This preserves focus when the user is typing in the mathfield.
				 */
				update: (updatedNode: typeof node) => {
					// Only handle updates for the same node type
					if (updatedNode.type.name !== 'mathInline') return false;

					// Only update mathfield if the value actually differs
					// (avoid updating when we're the source of the change)
					// Comparés une fois les virgules décimales posées : le champ montre `{,}`
					// là où le nœud a une virgule nue, sans que ce soit une modification.
					const shown = bareDecimalCommasToLatex(updatedNode.attrs.latex as string);
					if (shown !== bareDecimalCommasToLatex(mathfield.value)) {
						mathfield.value = shown;
					}

					return true; // View can be reused
				},
				/**
				 * Tell ProseMirror to ignore events from within the math-field.
				 * This prevents the editor from stealing focus when clicking
				 * on complex formulas like fractions.
				 */
				stopEvent: (event: Event) => {
					// Check if the event target is within the mathfield
					const target = event.target;
					if (target instanceof HTMLElement || target instanceof Element) {
						// Check if target is the mathfield or inside it
						if (target === mathfield || mathfield.contains(target)) {
							return true; // Stop ProseMirror from handling this event
						}
					}
					return false;
				}
			};
		};
	},

	/**
	 * Custom Commands
	 * ===============
	 *
	 * Adds editor.commands.insertMathInline() command for programmatic insertion.
	 *
	 * Usage:
	 *   editor.commands.insertMathInline('x^2 + y^2')
	 *   editor.commands.insertMathInline('x^2', 'custom', 'x^2') // With syntax
	 */
	addCommands() {
		return {
			insertMathInline:
				(latex = '', syntax = 'latex', originalExpression = '') =>
				// eslint-disable-next-line @typescript-eslint/no-explicit-any
				({ commands }: any) => {
					return commands.insertContent({
						type: this.name,
						attrs: { latex, syntax, originalExpression }
					});
				}
		};
	},

	/**
	 * Input Rules (Automatic Pattern Detection)
	 * =========================================
	 *
	 * Detects $formula$ and ~formula~ patterns and converts to math nodes.
	 * The formula content is parsed using mathAST custom syntax and
	 * transpiled to LaTeX before creating the math field.
	 *
	 * Regex Patterns:
	 * - /(?<!\$)\$([^$]+)\$$/  : Matches $...$ (not preceded by $)
	 * - /(?<!~)~([^~]+)~$/     : Matches ~...~ (not preceded by ~)
	 *
	 * Examples:
	 *   User types: "$x^2$" → LaTeX syntax, creates math node
	 *   User types: "~x^2~ " → Custom syntax, creates math node (space required)
	 *   User types: "$2/3$" → Transpiles to "\frac{2}{3}"
	 *   User types: "~2/3~ " → Transpiles to "\frac{2}{3}" (space required)
	 *
	 * IMPORTANT - French Keyboard Behavior:
	 * The tilde (~) is a dead key on French keyboards. InputRules trigger
	 * after composition events complete, so users must type a space or
	 * another character after the closing ~ to trigger conversion.
	 * This is a limitation of the browser's composition event system.
	 *
	 * @see https://tiptap.dev/docs/editor/extensions/functionality#input-rules
	 * @see src/lib/mathAST for custom syntax documentation
	 */
	addInputRules() {
		return [
			// LaTeX syntax: $...$ (but not $$...$ which is the start of a block)
			new InputRule({
				find: /(?<!\$)\$([^$]+)\$$/,
				handler: ({ state, range, match }) => {
					const { tr } = state;
					const input = match[1]?.trim();
					if (input) {
						// Try to parse as mathAST custom syntax and convert to LaTeX
						// If parsing fails (ast is null), use raw input as fallback (assumes LaTeX)
						const parseResult = parseCustomSafe(input);
						const latex = parseResult.ast ? toLatex(parseResult.ast) : input;
						tr.replaceWith(
							range.from,
							range.to,
							this.type.create({
								latex,
								syntax: 'latex',
								originalExpression: input
							})
						);
					}
				}
			}),
			// Custom syntax: ~...~ (but not ~~...~ which is the start of a block)
			// Note: On French keyboards, ~ is a dead key. Users must type a space or
			// another character after the closing ~ to complete composition and trigger
			// this rule. Example: "~x^2~ " (with trailing space)
			new InputRule({
				find: /(?<!~)~([^~]+)~$/,
				handler: ({ state, range, match }) => {
					const { tr } = state;
					const input = match[1]?.trim();
					if (input) {
						const parseResult = parseCustomSafe(input);
						const latex = parseResult.ast ? toLatex(parseResult.ast) : input;
						tr.replaceWith(
							range.from,
							range.to,
							this.type.create({
								latex,
								syntax: 'custom',
								originalExpression: input
							})
						);
					}
				}
			})
		];
	},

	/**
	 * ProseMirror Plugins
	 * ===================
	 *
	 * Includes keyboard navigation plugin for arrow key navigation
	 * into and out of math nodes.
	 */
	addProseMirrorPlugins() {
		return [mathKeyboardNavPlugin];
	}
});

/**
 * MathBlock Extension
 * ===================
 *
 * Creates block-level mathematical formulas that appear centered and larger.
 * Example: A standalone equation on its own line.
 *
 * Node Configuration:
 * - group: 'block' - Takes up full width, can't be inline
 * - atom: true - Treated as single unit
 *
 * Attributes:
 * - latex: string - The LaTeX formula
 *
 * Usage:
 *   editor.commands.insertMathBlock('\\int_0^\\infty e^{-x^2} dx')
 *
 * Note: No automatic detection for block math (use button/command)
 */
export const MathBlock = Node.create({
	name: 'mathBlock',
	group: 'block',
	atom: true,

	/**
	 * Define node attributes
	 * - latex: The LaTeX formula string (transpiled or raw)
	 * - syntax: Which syntax was used ('latex' for manual or 'custom' for ~~...~~)
	 * - originalExpression: The raw expression before transpilation (for round-trip)
	 */
	addAttributes() {
		return {
			latex: {
				default: ''
			},
			syntax: {
				default: 'latex' // Default for backward compatibility
			},
			originalExpression: {
				default: '' // Default for backward compatibility
			}
		};
	},

	/**
	 * HTML parsing rules
	 * Extracts data-math-syntax and data-math-original attributes
	 */
	parseHTML() {
		return [
			{
				tag: 'div[data-math-block]',
				getAttrs: (node) => {
					const element = node as HTMLElement;
					return {
						syntax: element.getAttribute('data-math-syntax') || 'latex',
						originalExpression: element.getAttribute('data-math-original') || ''
					};
				}
			}
		];
	},

	/**
	 * HTML rendering rules
	 * Includes data-math-syntax and data-math-original for round-trip support
	 */
	renderHTML({ node, HTMLAttributes }) {
		return [
			'div',
			mergeAttributes(
				{
					'data-math-block': '',
					'data-math-syntax': node.attrs.syntax,
					'data-math-original': node.attrs.originalExpression
				},
				HTMLAttributes
			)
		];
	},

	/**
	 * Custom Node View for Block Math
	 * ================================
	 *
	 * Similar to inline math, but:
	 * - Uses <div> wrapper (block element)
	 * - Larger font size (1.2em)
	 * - Centered text alignment
	 * - More padding
	 */
	addNodeView() {
		return ({ node, editor, getPos }: NodeViewRendererProps) => {
			// Create outer wrapper for centering
			const dom = document.createElement('div');
			dom.classList.add('math-block-wrapper');

			// Create inner wrapper that shrinks to content
			const innerWrapper = document.createElement('div');
			innerWrapper.classList.add('math-block-inner');

			// Create MathLive field
			const mathfield = document.createElement('math-field') as MathFieldElement;

			// Valeur initiale. Un calcul centré écrit avant les fractions au grand format
			// est affiché dans la nouvelle forme ; le nœud, lui, n'est réécrit qu'à la
			// prochaine modification (aucune transaction à l'ouverture d'un document).
			// Virgule nue entre deux chiffres montrée en `{,}`, comme à l'aperçu (ADR 0059).
			let latexRecu = node.attrs.latex as string;
			mathfield.value = bareDecimalCommasToLatex(normaliserCalcul(latexRecu) ?? latexRecu);

			// Use display mode for block math (renders fractions vertically, not inline)
			mathfield.setAttribute('math-style', 'display');

			// Store mathfield reference on DOM for keyboard navigation plugin
			(dom as unknown as HTMLElement & { mathfield: MathFieldElement }).mathfield = mathfield;

			// Read-only mode for display
			if (!editor.isEditable) {
				mathfield.readOnly = true;
				mathfield.setAttribute('readonly', ''); // For CSS targeting
			}

			// Sync changes back to node
			const synchroniser = () => {
				const target = mathfield;
				// Marqueur du curseur posé le temps d'un geste de calcul aligné : état
				// transitoire, jamais écrit dans le nœud (ni dans l'historique)
				if (target.value.includes(MARQUEUR_CURSEUR)) return;
				const pos = getPos();

				if (typeof pos === 'number') {
					// IMPORTANT: Use a transaction that targets THIS specific node by position
					// Do NOT use updateAttributes() as it operates on the current selection,
					// which may be a different math node, causing state corruption
					const { tr } = editor.state;
					const nodeAtPos = editor.state.doc.nodeAt(pos);

					if (nodeAtPos && nodeAtPos.type.name === 'mathBlock') {
						// When user edits via math-field, MathLive returns LaTeX.
						// If original syntax was 'custom', convert back to custom syntax if possible.
						const originalSyntax = nodeAtPos.attrs.syntax as string;
						let newExpression: string;
						let newSyntax: 'latex' | 'custom';

						if (originalSyntax === 'custom') {
							// Try to convert to custom syntax
							const converted = latexToCustomSyntax(target.value);
							newExpression = converted.expression;
							newSyntax = converted.syntax;
						} else {
							// Keep as latex
							newExpression = target.value;
							newSyntax = 'latex';
						}

						tr.setNodeMarkup(pos, undefined, {
							...nodeAtPos.attrs,
							latex: target.value,
							originalExpression: newSyntax === 'custom' ? newExpression : '',
							syntax: newSyntax
						});
						editor.view.dispatch(tr);
					}
				}
			};
			mathfield.addEventListener('input', synchroniser);

			if (editor.isEditable) {
				// Calcul aligné : Cmd/Ctrl/Alt+Entrée ajoute une ligne. Écouté en capture,
				// avant MathLive, dont le `addRowAfter` natif enveloppe la formule dans un
				// `\displaylines{…}` quand le curseur est en fin de champ.
				// Retour arrière : sur une ligne vide, MathLive s'y arrête, on la retire ;
				// au début de la colonne de droite d'un calcul centré, MathLive ne fait
				// rien, on efface la relation du milieu. Le marqueur ne sert qu'à savoir
				// où est le curseur ; sinon il est effacé et MathLive traite la touche
				// comme d'habitude.
				const effacerDansLeCalcul = (event: KeyboardEvent) => {
					insererMarqueur(mathfield);
					const efface = retirerLigneVide(mathfield.value) ?? effacerRelation(mathfield.value);
					if (efface === null) {
						mathfield.executeCommand('deleteBackward');
						return;
					}
					event.preventDefault();
					event.stopPropagation();
					poserAvecCurseur(mathfield, efface);
				};

				const nouvelleLigne = (event: KeyboardEvent) => {
					event.preventDefault();
					event.stopPropagation();
					insererMarqueur(mathfield);
					poserAvecCurseur(mathfield, ajouterLigne(mathfield.value));
				};

				mathfield.addEventListener(
					'keydown',
					(event: KeyboardEvent) => {
						// Une sélection effacée reste l'affaire de MathLive : le marqueur la
						// replierait et un seul caractère partirait.
						const effacer =
							estEffacement(event) &&
							mathfield.selectionIsCollapsed &&
							(aUneLigneVide(mathfield.value) || estCalculCentre(mathfield.value));
						if (!effacer && !estNouvelleLigne(event)) return;
						try {
							if (effacer) effacerDansLeCalcul(event);
							else nouvelleLigne(event);
						} finally {
							// Jamais de marqueur oublié dans le champ ni dans le nœud, même
							// si une étape a levé.
							if (mathfield.value.includes(MARQUEUR_CURSEUR)) {
								mathfield.value = mathfield.value.replace(MARQUEUR_CURSEUR, '');
							}
							synchroniser();
						}
					},
					{ capture: true }
				);

				// Relation tapée en tête de la colonne de droite (l'ancienne effacée) :
				// rangée au milieu dès que la suite s'écrit, pour rester centrée sous
				// celles des autres lignes. Rien tant que l'atome avant le curseur peut
				// encore devenir une autre relation (`=` puis `>` → ⇒) : poser le
				// marqueur réécrit le champ et couperait le raccourci. Le drapeau écarte
				// l'`input` que MathLive émet pour le marqueur lui-même.
				let rangement = false;
				mathfield.addEventListener('input', () => {
					if (rangement || !aRelationARanger(mathfield.value)) return;
					const position = mathfield.position;
					if (relationEnCours(mathfield.getValue(position - 1, position, 'latex'))) return;
					rangement = true;
					try {
						insererMarqueur(mathfield);
						const range = rangerRelation(mathfield.value);
						if (range !== null) poserAvecCurseur(mathfield, range);
						else mathfield.executeCommand('deleteBackward');
					} finally {
						if (mathfield.value.includes(MARQUEUR_CURSEUR)) {
							mathfield.value = mathfield.value.replace(MARQUEUR_CURSEUR, '');
						}
						rangement = false;
						synchroniser();
					}
				});

				// Champ quitté : plus de raccourci en cours, toute relation restée en tête
				// de la colonne de droite (seule, ou retapée devant une suite) est rangée,
				// et un membre tapé dans une cellule restée vide passe au grand format.
				mathfield.addEventListener('blur', () => {
					const range = rangerRelation(mathfield.value, true) ?? normaliserCalcul(mathfield.value);
					if (range === null) return;
					mathfield.value = range;
					synchroniser();
				});

				// « ou », « et » d'un raisonnement : posés au premier focus, quand le
				// champ est monté (avant, MathLive n'a pas encore ses raccourcis).
				mathfield.addEventListener(
					'focus',
					() => {
						mathfield.inlineShortcuts = { ...mathfield.inlineShortcuts, ...RACCOURCIS_MOTS };
					},
					{ once: true }
				);
			}

			/**
			 * Handle move-out event from MathLive
			 * When user navigates out of mathfield with arrow keys,
			 * return focus to TipTap editor at the appropriate position
			 */
			mathfield.addEventListener('move-out', (e: Event) => {
				const detail = (e as CustomEvent<MoveOutDetail>).detail;
				const pos = getPos();

				if (typeof pos !== 'number') return;

				e.preventDefault();

				// Calculate target position based on direction
				// For block nodes, forward goes after, backward goes before
				const targetPos =
					detail.direction === 'forward' || detail.direction === 'downward'
						? pos + 1 // After the math node
						: pos; // Before the math node

				// Check if the position is valid for text selection
				const { doc, tr } = editor.state;
				const clampedPos = Math.min(targetPos, doc.content.size);
				const $pos = doc.resolve(clampedPos);

				// Only set text selection if position is inside inline content
				if ($pos.parent.inlineContent) {
					editor.chain().focus().setTextSelection(clampedPos).run();
				} else {
					// Fallback: find nearest valid selection using Selection.near
					// bias: 1 for forward/down, -1 for backward/up
					const bias = detail.direction === 'forward' || detail.direction === 'downward' ? 1 : -1;
					const nearSelection = Selection.near($pos, bias);
					editor.view.dispatch(tr.setSelection(nearSelection).scrollIntoView());
					editor.view.focus();
				}
			});

			innerWrapper.appendChild(mathfield);
			dom.appendChild(innerWrapper);

			return {
				dom,
				/**
				 * Handle node updates without recreating the DOM.
				 * This preserves focus when the user is typing in the mathfield.
				 */
				update: (updatedNode: typeof node) => {
					// Only handle updates for the same node type
					if (updatedNode.type.name !== 'mathBlock') return false;

					// Only update mathfield if the value actually differs
					// (avoid updating when we're the source of the change).
					// Comparé aussi au dernier LaTeX reçu : un calcul affiché dans sa
					// nouvelle forme diffère du nœud tant qu'il n'a pas été modifié.
					const latex = updatedNode.attrs.latex as string;
					if (latex !== mathfield.value && latex !== latexRecu) {
						mathfield.value = bareDecimalCommasToLatex(normaliserCalcul(latex) ?? latex);
					}
					latexRecu = latex;

					return true; // View can be reused
				},
				/**
				 * Tell ProseMirror to ignore events from within the math-field.
				 * This prevents the editor from stealing focus when clicking
				 * on complex formulas like fractions.
				 */
				stopEvent: (event: Event) => {
					// Check if the event target is within the mathfield
					const target = event.target;
					if (target instanceof HTMLElement || target instanceof Element) {
						// Check if target is the mathfield or inside it
						if (target === mathfield || mathfield.contains(target)) {
							return true; // Stop ProseMirror from handling this event
						}
					}
					return false;
				}
			};
		};
	},

	/**
	 * Custom Commands
	 * ===============
	 *
	 * Adds editor.commands.insertMathBlock() command.
	 *
	 * Usage:
	 *   editor.commands.insertMathBlock('\\int_0^\\infty e^{-x^2} dx')
	 *   editor.commands.insertMathBlock('\\sqrt{16}', 'custom', 'sqrt(16)') // With syntax
	 */
	addCommands() {
		return {
			insertMathBlock:
				(latex = '', syntax = 'latex', originalExpression = '') =>
				// eslint-disable-next-line @typescript-eslint/no-explicit-any
				({ commands }: any) => {
					return commands.insertContent({
						type: this.name,
						attrs: { latex, syntax, originalExpression }
					});
				},
			insertCalculAligne:
				() =>
				// eslint-disable-next-line @typescript-eslint/no-explicit-any
				({ commands, editor, tr }: any) => {
					const vide = CALCUL_ALIGNE_VIDE.replace(MARQUEUR_CURSEUR, '');
					if (!commands.insertContent({ type: this.name, attrs: { latex: vide } })) return false;
					// Le bloc inséré est le dernier mathBlock jusqu'à la sélection (qui peut
					// le sélectionner lui-même), lue dans la transaction : `editor.state` ne la
					// contient pas encore.
					let cible = -1;
					tr.doc.descendants((n: { type: { name: string } }, p: number) => {
						if (n.type.name === this.name && p <= tr.selection.from) cible = p;
					});
					if (cible < 0) return true;
					// Après le rendu du champ : avant, il n'existe pas.
					requestAnimationFrame(() => {
						const dom = editor.view.nodeDOM(cible) as { mathfield?: MathFieldElement } | null;
						const mathfield = dom?.mathfield;
						if (!mathfield) return;
						mathfield.focus();
						poserAvecCurseur(mathfield, CALCUL_ALIGNE_VIDE);
					});
					return true;
				}
		};
	},

	/**
	 * Input Rules for Block Math (~~...~~)
	 * ====================================
	 *
	 * Detects ~~formula~~ pattern and converts to block math node.
	 * The formula content is parsed using mathAST custom syntax and
	 * transpiled to LaTeX before creating the math field.
	 *
	 * Regex: /~~([^~]+)~~$/
	 * - ~~ - Opening double tilde
	 * - ([^~]+) - Capture group: one or more non-~ characters (the formula)
	 * - ~~ - Closing double tilde
	 * - $ - End of input (ensures we match at cursor position)
	 *
	 * Examples:
	 *   User types: "$$x^2$$" → LaTeX syntax block math
	 *   User types: "~~x^2~~" → Custom syntax block math
	 *   User types: "~~sqrt(16)~~" → Transpiles to "\sqrt{16}"
	 */
	addInputRules() {
		return [
			// LaTeX syntax block: $$...$$
			new InputRule({
				find: /\$\$([^$]+)\$\$$/,
				handler: ({ state, range, match }) => {
					const { tr } = state;
					const input = match[1]?.trim();
					if (input) {
						const parseResult = parseCustomSafe(input);
						const latex = parseResult.ast ? toLatex(parseResult.ast) : input;
						const mathBlockNode = this.type.create({
							latex,
							syntax: 'latex',
							originalExpression: input
						});

						// Check if paragraph only contains this pattern (is empty after removal)
						const $from = state.doc.resolve(range.from);
						const paragraph = $from.parent;
						const paragraphStart = $from.start();
						const paragraphEnd = paragraphStart + paragraph.content.size;
						const isOnlyContent = range.from === paragraphStart && range.to === paragraphEnd;

						if (isOnlyContent && paragraph.type.name === 'paragraph') {
							// Replace entire paragraph with mathBlock
							const blockStart = $from.before();
							const blockEnd = $from.after();
							tr.replaceWith(blockStart, blockEnd, mathBlockNode);
						} else {
							// Just replace the pattern
							tr.replaceWith(range.from, range.to, mathBlockNode);
						}
					}
				}
			}),
			// Custom syntax block: ~~...~~
			// Note: On French keyboards, ~ is a dead key. Users must type a space or
			// another character after the closing ~~ to complete composition and trigger
			// this rule. Example: "~~x^2~~ " (with trailing space)
			new InputRule({
				find: /~~([^~]+)~~$/,
				handler: ({ state, range, match }) => {
					const { tr } = state;
					const input = match[1]?.trim();
					if (input) {
						const parseResult = parseCustomSafe(input);
						const latex = parseResult.ast ? toLatex(parseResult.ast) : input;
						const mathBlockNode = this.type.create({
							latex,
							syntax: 'custom',
							originalExpression: input
						});

						// Check if paragraph only contains this pattern (is empty after removal)
						const $from = state.doc.resolve(range.from);
						const paragraph = $from.parent;
						const paragraphStart = $from.start();
						const paragraphEnd = paragraphStart + paragraph.content.size;
						const isOnlyContent = range.from === paragraphStart && range.to === paragraphEnd;

						if (isOnlyContent && paragraph.type.name === 'paragraph') {
							// Replace entire paragraph with mathBlock
							const blockStart = $from.before();
							const blockEnd = $from.after();
							tr.replaceWith(blockStart, blockEnd, mathBlockNode);
						} else {
							// Just replace the pattern
							tr.replaceWith(range.from, range.to, mathBlockNode);
						}
					}
				}
			})
		];
	}
});
