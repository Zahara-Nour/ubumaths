/**
 * List Parser - Parse Ordered and Unordered Lists
 * ================================================
 *
 * This module parses markdown lists (both ordered and unordered) with support
 * for nested lists and different numbering styles.
 *
 * Supported formats:
 * - Ordered lists: 1. 2. 3. or 1) 2) 3) or a. b. c. or a) b) c)
 * - Unordered lists: - or * or +
 * - Nested lists with indentation (2 or 4 spaces)
 *
 * @module ubumark/parser/list-parser
 */

import type { ListNode, ListItemNode, ParagraphNode } from '../types';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Raw list item before AST conversion
 */
interface RawListItem {
	content: string; // Text content (without marker)
	indent: number; // Indentation level (0, 1, 2, ...)
	column: number; // Espaces écrits avant le marqueur
	ordered: boolean; // true for numbered lists
	startNumber?: number; // Starting number for ordered lists
	marker: string; // Original marker (e.g., '1.', '-', 'a)')
	continuations: string[]; // Additional paragraphs for this item (loose list support)
	hasBlankBeforeNested: boolean; // true if there's a blank line before nested content
	lateContinations: string[]; // Continuations that come AFTER nested items
	// Pour chaque entrée de `lateContinations` : le dernier item écrit avant elle ; le
	// paragraphe se place juste après lui, entre deux sous-listes (écart V315)
	lateAfter: (RawListItem | undefined)[];
	columnsBefore?: number; // `:colonnes N` placé juste avant cet item (ouvre une sous-liste)
}

// ============================================================================
// REGULAR EXPRESSIONS
// ============================================================================

/**
 * Regex for ordered list markers: 1. 2. 3. or 1) 2) 3)
 * Also supports letter numbering: a. b. c. or a) b) c)
 * Allows empty content (CommonMark: list item starting with block)
 */
const ORDERED_LIST_REGEX = /^(\s*)(\d+|[a-z])[.)](?:\s+(.*))?$/;

/**
 * Regex for unordered list markers: - or * or +
 * Allows empty content (CommonMark: list item starting with block)
 */
const UNORDERED_LIST_REGEX = /^(\s*)([-*+])(?:\s+(.*))?$/;

/**
 * Combined regex to detect any list item
 * Allows empty content (CommonMark: list item starting with block)
 */
const LIST_ITEM_REGEX = /^(\s*)(?:(\d+|[a-z])[.)]|([-*+]))(?:\s+(.*))?$/;

/**
 * Ouverture de bloc (``` ou ~~~, langue facultative) seule sur la ligne de l'item.
 * Un ```x``` en ligne ou un `~~~ texte` n'en sont pas : rien qu'un nom de langue après.
 */
const FENCE_OPENING_REGEX = /^(`{3,}|~{3,})[\w-]*\s*$/;

/** Ouverture ou fermeture d'un bloc de code ; un ```x``` en ligne n'en est pas une */
const FENCE_MARKER_REGEX = /^( {0,3})(`{3,}(?!.*`)|~{3,})/;

/** Ligne finie par un saut de ligne dur : `\` ou deux espaces */
const HARD_BREAK_REGEX = /(?:\\| {2})$/;

/** Texte dont la dernière ligne est une ligne de tableau (`| … |`) */
const TABLE_LINE_REGEX = /(?:^|\n) {0,3}\|[^\n]*\|\s*$/;

/**
 * Marqueur `:colonnes N` (N de 1 à 4) sur sa propre ligne, avant une liste.
 * N hors de 1..4 ou non numérique : pas un marqueur, la ligne reste du texte.
 */
const COLUMNS_MARKER_REGEX = /^:colonnes[ \t]+([1-4])[ \t]*$/;

/**
 * Lit un marqueur `:colonnes N` (retrait ignoré) ; null si la ligne n'en est pas un.
 */
export function parseColumnsMarker(line: string): number | null {
	const match = line.trim().match(COLUMNS_MARKER_REGEX);
	return match ? Number(match[1]) : null;
}

// ============================================================================
// LIST DETECTION
// ============================================================================

/**
 * Check if a line is a list item
 *
 * @param line - Line to check
 * @returns true if line is a list item, false otherwise
 */
export function isListItem(line: string): boolean {
	return LIST_ITEM_REGEX.test(line);
}

/**
 * Get indentation level from leading spaces
 *
 * CommonMark specifies different indentation for bullet vs ordered lists:
 * - Bullet lists (- * +): marker takes 2 chars ("- "), so indent is 2 spaces per level
 * - Ordered lists (1. 2.): marker takes 3 chars ("1. "), so indent is 3 spaces per level
 *
 * This function detects the pattern and computes the correct level:
 * - 0 spaces = level 0
 * - 2 spaces = level 1 (bullet) or could be level 0.67 (ordered, rounded to 1)
 * - 3 spaces = level 1 (ordered) or level 1.5 (bullet, rounded to 1)
 * - 4 spaces = level 2 (bullet)
 * - 6 spaces = level 2 (ordered) or level 3 (bullet)
 *
 * We use a heuristic: if divisible by 3 with remainder 0, treat as ordered (3 spaces/level)
 * Otherwise, treat as bullet (2 spaces/level)
 *
 * @param spaces - Leading spaces
 * @returns Indent level (0, 1, 2, ...)
 */
function getIndentLevel(spaces: string): number {
	const count = spaces.length;
	if (count === 0) return 0;

	// Heuristic: if divisible by 3, it's likely ordered list indent
	// Otherwise treat as bullet list (2 spaces per level)
	if (count % 3 === 0) {
		return count / 3;
	}
	// For 2, 4, 5, 7, 8... spaces, use 2-space rule
	return Math.floor((count + 1) / 2);
}

/**
 * Parse a single list item line
 *
 * @param line - List item line
 * @returns Parsed list item or null if not a valid list item
 */
function parseListItemLine(line: string): RawListItem | null {
	// Try ordered list first
	const orderedMatch = line.match(ORDERED_LIST_REGEX);
	if (orderedMatch) {
		const [, spaces, marker, content] = orderedMatch;
		const indent = getIndentLevel(spaces);

		// Determine start number
		let startNumber = 1;
		if (/^\d+$/.test(marker)) {
			// Numeric marker
			startNumber = Number.parseInt(marker, 10);
		} else {
			// Letter marker (a=1, b=2, etc.)
			startNumber = marker.charCodeAt(0) - 'a'.charCodeAt(0) + 1;
		}

		return {
			// Content may be undefined for list items with only a marker (CommonMark block-first syntax)
			// Only trim leading whitespace - trailing spaces may be significant for hardbreaks
			content: content?.trimStart() ?? '',
			indent,
			column: spaces.length,
			ordered: true,
			startNumber,
			marker: `${marker}.`,
			continuations: [],
			hasBlankBeforeNested: false,
			lateContinations: [],
			lateAfter: []
		};
	}

	// Try unordered list
	const unorderedMatch = line.match(UNORDERED_LIST_REGEX);
	if (unorderedMatch) {
		const [, spaces, marker, content] = unorderedMatch;
		const indent = getIndentLevel(spaces);

		return {
			// Content may be undefined for list items with only a marker (CommonMark block-first syntax)
			// Only trim leading whitespace - trailing spaces may be significant for hardbreaks
			content: content?.trimStart() ?? '',
			indent,
			column: spaces.length,
			ordered: false,
			marker,
			continuations: [],
			hasBlankBeforeNested: false,
			lateContinations: [],
			lateAfter: []
		};
	}

	return null;
}

// ============================================================================
// LIST PARSING
// ============================================================================

/** Paragraphe écrit après des sous-items : retient le dernier item écrit avant lui */
function pushLate(item: RawListItem, content: string, rawItems: readonly RawListItem[]): void {
	item.lateContinations.push(content);
	item.lateAfter.push(rawItems[rawItems.length - 1]);
}

/**
 * Parse consecutive list items into a list structure
 *
 * This function takes an array of lines and parses them into a hierarchical
 * list structure with nested lists. Supports "loose lists" where items can
 * have additional paragraphs separated by blank lines.
 *
 * @param lines - Array of markdown lines (may include list items, blank lines, and continuation content)
 * @returns Array of ListNode AST nodes
 *
 * @example Simple list
 * const lines = [
 *   '1. First item',
 *   '2. Second item',
 *   '   a. Nested item',
 *   '   b. Another nested',
 *   '3. Third item'
 * ];
 * const lists = parseList(lines);
 *
 * @example Loose list with continuation
 * const lines = [
 *   '1. First paragraph of item 1',
 *   '',
 *   '   Second paragraph of item 1',
 *   '2. Item 2'
 * ];
 * const lists = parseList(lines);
 */
export function parseList(lines: string[]): ListNode[] {
	if (lines.length === 0) return [];

	// Parse lines into raw items, collecting continuation content
	const rawItems: RawListItem[] = [];
	let currentItem: RawListItem | null = null;
	let pendingContinuation: string[] = [];

	// Track code fence state to handle blank lines inside code blocks
	let inCodeFence = false;
	let codeFenceChar = '';
	let codeFenceIndent = 0; // Retrait de l'ouverture

	// Track if we're in "late continuation mode" (content after nested items at parent level)
	let inLateContination = false;
	// Aucune ligne vide depuis le dernier paragraphe de ce mode : il peut encore s'allonger
	let lateParagraphOpen = false;

	// `:colonnes N` en retrait consommé : index de l'item qui ouvre sa sous-liste
	let columnsForItemAt: { index: number; columns: number } | null = null;

	for (let lineIndex = 0; lineIndex < lines.length; lineIndex++) {
		const line = lines[lineIndex];
		const isBlank = line.trim() === '';
		// Bloc ouvert : une ligne `- …` au retrait de son corps est une ligne du bloc
		// (```ranger, ```choix), pas un sous-item ; à la marge de l'item, c'est un
		// nouvel item (bloc non fermé)
		const fenceBodyIndent: number = currentItem
			? (currentItem.indent + 1) * (currentItem.ordered ? 3 : 2)
			: 0;
		const inFenceBody: boolean =
			inCodeFence && (line.match(/^ */)?.[0].length ?? 0) >= fenceBodyIndent;
		const parsed: RawListItem | null = inFenceBody ? null : parseListItemLine(line);

		// `:colonnes N` en retrait : ne vaut que s'il annonce une NOUVELLE sous-liste du
		// dernier item (lignes vides tolérées). Sinon, aucun traitement particulier : il
		// suit le chemin du texte ordinaire et reste visible, à sa place.
		const columns =
			!parsed && currentItem && !inCodeFence && !isBlank ? parseColumnsMarker(line) : null;
		if (columns !== null) {
			let next = lineIndex + 1;
			while (next < lines.length && lines[next].trim() === '') next++;
			const nextItem = next < lines.length ? parseListItemLine(lines[next]) : null;
			const lastItem = rawItems[rawItems.length - 1];
			if (nextItem && lastItem && nextItem.indent > lastItem.indent) {
				columnsForItemAt = { index: next, columns };
				lineIndex = next - 1;
				continue;
			}
		}
		if (parsed && columnsForItemAt?.index === lineIndex) {
			if (columnsForItemAt.columns > 1) parsed.columnsBefore = columnsForItemAt.columns;
			columnsForItemAt = null;
		}

		if (parsed) {
			// This is a new list item
			// First, save any pending continuation to the previous item
			if (currentItem && pendingContinuation.length > 0) {
				if (inLateContination) {
					pushLate(currentItem, pendingContinuation.join('\n').trim(), rawItems);
				} else {
					currentItem.continuations.push(pendingContinuation.join('\n').trim());
				}
				pendingContinuation = [];
			}
			currentItem = parsed;
			rawItems.push(currentItem);
			// Reset code fence and late continuation state for new item
			inCodeFence = false;
			codeFenceChar = '';
			codeFenceIndent = 0;
			inLateContination = false;
			// Bloc ouvert sur la ligne même de l'item (`- ```cubes`) : l'ouverture rejoint
			// son corps dans la continuation, sinon les deux finissent dans deux
			// paragraphes et le bloc est lu vide (« bloc non fermé »)
			const openingFence = parsed.content.match(FENCE_OPENING_REGEX);
			if (openingFence) {
				pendingContinuation.push(parsed.content);
				parsed.content = '';
				inCodeFence = true;
				codeFenceChar = openingFence[1][0];
				// Marge réelle du contenu, moins celle que retire la lecture des lignes suivantes
				const contentColumn = parsed.column + parsed.marker.length + 1;
				codeFenceIndent = Math.max(
					0,
					contentColumn - (parsed.indent + 1) * (parsed.ordered ? 3 : 2)
				);
			}
		} else if (currentItem && !isBlank) {
			// This is a continuation line (indented content after a list item)
			// Remove the list continuation indent based on current item's indent level and type
			// - Bullet lists: 2 spaces per level (for "- " prefix)
			// - Ordered lists: 3 spaces per level (for "1. " prefix)
			const baseIndentSize = currentItem.ordered ? 3 : 2;
			const continuationIndentSize = (currentItem.indent + 1) * baseIndentSize;

			// Get the actual indent of this line
			const actualIndentMatch = line.match(/^(\s*)/);
			const actualIndent = actualIndentMatch ? actualIndentMatch[1].length : 0;

			// If the line's indent is LESS than expected, it might belong to a parent level
			// In that case, find the appropriate parent item to attach to
			// `continuationIndentSize` suppose tous les parents du même type : une puce sous
			// « 1. / a. » y attend 6 espaces, la marge de la sous-question. Une ligne qui ne
			// dépasse pas le marqueur n'est donc jamais dans l'item (écart V388)
			// — sauf après un saut de ligne dur, qui promet la suite du même paragraphe
			const previousLine: string = pendingContinuation.at(-1) ?? currentItem.content;
			const notPastMarker: boolean =
				!inCodeFence && actualIndent <= currentItem.column && !HARD_BREAK_REGEX.test(previousLine);
			if (
				(actualIndent < continuationIndentSize || notPastMarker) &&
				currentItem.indent > 0 &&
				!inLateContination
			) {
				// Find the parent-level item in rawItems (last item at a lower indent)
				let parentItem: RawListItem | null = null;
				for (let idx = rawItems.length - 1; idx >= 0; idx--) {
					const parentBaseIndent = rawItems[idx].ordered ? 3 : 2;
					const parentContinuationIndent = (rawItems[idx].indent + 1) * parentBaseIndent;
					if (
						actualIndent >= parentContinuationIndent &&
						rawItems[idx].indent < currentItem.indent
					) {
						parentItem = rawItems[idx];
						// Save current item's pending continuation first
						if (pendingContinuation.length > 0) {
							currentItem.continuations.push(pendingContinuation.join('\n').trim());
							pendingContinuation = [];
						}
						currentItem = parentItem;
						inLateContination = true; // Enter late continuation mode
						lateParagraphOpen = false;
						break;
					}
				}
			}

			// Marqueur plus large que « 1. » (« 10. », « 100. ») : le contenu commence plus
			// loin, ses lignes suivantes sont en retrait d'autant (sinon un ``` décalé d'un
			// espace n'ouvre plus de bloc de code)
			const markerExtra = currentItem.ordered ? Math.max(0, currentItem.marker.length + 1 - 3) : 0;
			const indentPattern = new RegExp(
				`^[ ]{${(currentItem.indent + 1) * (currentItem.ordered ? 3 : 2)}}[ ]{0,${markerExtra}}`
			);
			const trimmed = line.replace(indentPattern, '');

			// Check if this continuation follows a hardbreak (line ending with \ or 2+ spaces)
			// If so, append to the existing content/continuation instead of starting new paragraph
			const lastContent = inLateContination
				? currentItem.lateContinations[currentItem.lateContinations.length - 1] || ''
				: pendingContinuation.length > 0
					? pendingContinuation[pendingContinuation.length - 1]
					: currentItem.content;

			if (HARD_BREAK_REGEX.test(lastContent)) {
				// Hardbreak continuation - append to the same paragraph
				if (inLateContination) {
					if (currentItem.lateContinations.length > 0) {
						currentItem.lateContinations[currentItem.lateContinations.length - 1] += '\n' + trimmed;
					} else {
						pushLate(currentItem, trimmed, rawItems);
					}
				} else if (pendingContinuation.length > 0) {
					pendingContinuation[pendingContinuation.length - 1] += '\n' + trimmed;
				} else {
					currentItem.content += '\n' + trimmed;
				}
			} else {
				// Normal continuation - add to pending or late
				if (inLateContination) {
					// Bloc de code et lignes d'un même tableau restent ensemble ; tout autre voisin
					// (image, formule, texte) garde son propre paragraphe
					const sameTable = TABLE_LINE_REGEX.test(trimmed) && TABLE_LINE_REGEX.test(lastContent);
					if (lateParagraphOpen && (inCodeFence || sameTable)) {
						currentItem.lateContinations[currentItem.lateContinations.length - 1] += '\n' + trimmed;
					} else {
						pushLate(currentItem, trimmed, rawItems);
						lateParagraphOpen = true;
					}
				} else {
					pendingContinuation.push(trimmed);
				}
			}

			// Check for code fence markers (``` or ~~~)
			// Retrait toléré : sous « 1. / a. », le contenu d'une puce garde 2 espaces ici
			const fenceMatch = trimmed.match(FENCE_MARKER_REGEX);
			if (fenceMatch) {
				const fenceType = fenceMatch[2][0]; // Get the fence character (` or ~)
				if (!inCodeFence) {
					// Opening fence
					inCodeFence = true;
					codeFenceChar = fenceType;
					codeFenceIndent = fenceMatch[1].length;
				} else if (fenceType === codeFenceChar && fenceMatch[1].length <= codeFenceIndent) {
					// Plus en retrait que l'ouverture : bloc intérieur (courbe dans un ````associer)
					// Closing fence (must match opening type)
					// For late continuations, append the closing fence to complete the block
					if (inLateContination && currentItem.lateContinations.length > 0) {
						// The closing fence was already added above, so no need to do anything
					}
					inCodeFence = false;
					codeFenceChar = '';
				}
				// If fenceType doesn't match codeFenceChar, it's content inside the code block
			}
		} else if (isBlank && pendingContinuation.length > 0) {
			// Blank line - behavior depends on whether we're inside a code fence
			if (inCodeFence) {
				// Inside a code fence, blank lines are part of the code
				pendingContinuation.push('');
			} else {
				// Outside code fence - save current continuation paragraph
				if (currentItem) {
					currentItem.continuations.push(pendingContinuation.join('\n').trim());
					pendingContinuation = [];
				}
			}
		} else if (isBlank && currentItem && inCodeFence && lateParagraphOpen) {
			// Ligne vide d'un bloc de code écrit après des sous-items : elle en fait partie
			currentItem.lateContinations[currentItem.lateContinations.length - 1] += '\n';
		} else if (isBlank && currentItem && pendingContinuation.length === 0) {
			lateParagraphOpen = false;
			// Blank line with no pending continuation - this indicates a loose list
			// Mark the current item as having a blank line before its next nested/sibling content
			currentItem.hasBlankBeforeNested = true;
		}
	}

	// Don't forget to save the last pending continuation
	if (currentItem && pendingContinuation.length > 0) {
		if (inLateContination) {
			pushLate(currentItem, pendingContinuation.join('\n').trim(), rawItems);
		} else {
			currentItem.continuations.push(pendingContinuation.join('\n').trim());
		}
	}

	if (rawItems.length === 0) return [];

	// Build hierarchical structure
	return buildListHierarchy(rawItems);
}

/**
 * Build hierarchical list structure from flat raw items
 *
 * This is the core algorithm that converts flat list items with indent levels
 * into a nested list structure.
 *
 * Algorithm:
 * 1. Group consecutive items at the same indent level and type
 * 2. For each group, create a ListNode
 * 3. Recursively process nested items within each item
 *
 * @param items - Flat array of raw list items
 * @param baseIndent - Base indentation level (for recursion)
 * @returns Array of ListNode AST nodes
 */
function buildListHierarchy(items: RawListItem[], baseIndent: number = 0): ListNode[] {
	const lists: ListNode[] = [];
	let currentList: ListNode | null = null;

	let i = 0;
	while (i < items.length) {
		const item = items[i];

		// Skip items that are more indented than expected (will be handled as nested)
		if (item.indent < baseIndent) {
			// This item belongs to a parent level, stop here
			break;
		}

		if (item.indent > baseIndent) {
			// This is a nested item, should be handled by parent
			i++;
			continue;
		}

		// Item at current level
		// Check if we need to start a new list (different type)
		if (!currentList || currentList.ordered !== item.ordered) {
			// Create new list
			currentList = {
				type: 'list',
				ordered: item.ordered,
				start: item.ordered ? item.startNumber : undefined,
				items: []
			};
			if (item.columnsBefore) currentList.columns = item.columnsBefore;
			lists.push(currentList);
		}

		// Create list item
		const listItem: ListItemNode = {
			type: 'list-item',
			children: [],
			loose: item.hasBlankBeforeNested || undefined
		};

		// Add text content as a paragraph (simplified - will be enhanced in main parser)
		// Skip if content is empty (CommonMark: list item starting with block)
		if (item.content) {
			listItem.children.push({
				type: 'paragraph',
				children: [
					{
						type: 'text',
						content: item.content
					}
				]
			});
		}

		// Add continuation paragraphs (for loose lists)
		for (const continuation of item.continuations) {
			if (continuation) {
				listItem.children.push({
					type: 'paragraph',
					children: [
						{
							type: 'text',
							content: continuation
						}
					]
				});
			}
		}

		// Look ahead for nested items
		const nestedItems: RawListItem[] = [];
		let j = i + 1;
		while (j < items.length && items[j].indent > item.indent) {
			nestedItems.push(items[j]);
			j++;
		}

		// Sous-listes et paragraphes écrits après elles, dans l'ordre du texte : un
		// paragraphe entre deux sous-listes reste entre elles (écart V315)
		let start = 0;
		const paragraph = (content: string): ParagraphNode => ({
			type: 'paragraph',
			children: [{ type: 'text', content }]
		});
		// Paragraphes qu'on ne sait pas placer entre deux sous-listes : à la fin, comme avant
		const atEnd: string[] = [];
		item.lateContinations.forEach((lateCont, index) => {
			if (!lateCont) return;
			const after = item.lateAfter[index];
			const cut = after === undefined ? -1 : nestedItems.indexOf(after) + 1;
			const next = nestedItems[cut];
			// Coupe seulement devant un enfant direct (sinon ses sous-items seraient perdus)
			const placeable =
				cut > 0 && cut >= start && (next === undefined || next.indent === item.indent + 1);
			if (!placeable || atEnd.length > 0) {
				atEnd.push(lateCont);
				return;
			}
			if (cut > start) {
				listItem.children.push(
					...buildListHierarchy(nestedItems.slice(start, cut), item.indent + 1)
				);
				start = cut;
			}
			listItem.children.push(paragraph(lateCont));
		});
		if (start < nestedItems.length) {
			listItem.children.push(...buildListHierarchy(nestedItems.slice(start), item.indent + 1));
		}
		listItem.children.push(...atEnd.map(paragraph));
		i = nestedItems.length > 0 ? j : i + 1;

		currentList.items.push(listItem);
	}

	return lists;
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Check if a line is a continuation of a list item (indented content)
 *
 * In CommonMark, a line with 2+ spaces of indentation following a list item
 * is considered a continuation of that item (loose list support).
 * This includes code fence markers (``` or ~~~) that are indented.
 *
 * @param line - Line to check
 * @returns true if line is indented continuation content
 */
function isListContinuation(line: string): boolean {
	// Check if line starts with at least 2 spaces and has non-whitespace content
	// This includes indented code fences like "   ```python"
	return /^[ ]{2,}\S/.test(line);
}

/**
 * Extract all list blocks from lines
 *
 * This function identifies consecutive list item lines and groups them
 * into separate blocks. Supports "loose lists" where items can have
 * blank lines followed by indented continuation paragraphs.
 *
 * @param lines - Array of all markdown lines
 * @returns Array of line index ranges for each list block
 *
 * @example
 * const lines = [
 *   'Some text',
 *   '1. Item 1',
 *   '2. Item 2',
 *   '',
 *   'More text',
 *   '- Item A',
 *   '- Item B'
 * ];
 * const blocks = findListBlocks(lines);
 * // Returns: [[1, 2], [5, 6]]
 *
 * @example Loose list with continuation
 * const lines = [
 *   '1. First item',
 *   '',
 *   '   Continuation paragraph',
 *   '2. Second item'
 * ];
 * const blocks = findListBlocks(lines);
 * // Returns: [[0, 3]] - all lines belong to the same list
 */
export function findListBlocks(lines: string[]): [number, number][] {
	const blocks: [number, number][] = [];
	let blockStart: number | null = null;
	let lastItemEnd: number = -1;
	let currentListOrdered: boolean | null = null;

	for (let i = 0; i < lines.length; i++) {
		const line = lines[i];
		const isBlank = line.trim() === '';

		if (isListItem(line)) {
			const isOrdered = ORDERED_LIST_REGEX.test(line);
			const lineIndent = getIndentLevel(line.match(/^(\s*)/)?.[1] ?? '');

			if (blockStart === null) {
				blockStart = i;
				currentListOrdered = isOrdered;
			} else if (currentListOrdered !== isOrdered && lineIndent === 0) {
				// Different list type AT BASE LEVEL - start new block
				// Nested items of different type are still part of the same block
				blocks.push([blockStart, lastItemEnd]);
				blockStart = i;
				currentListOrdered = isOrdered;
			}
			lastItemEnd = i;
		} else if (blockStart !== null) {
			if (isBlank) {
				// Blank line - check if the list continues
				let j = i + 1;
				while (j < lines.length && lines[j].trim() === '') {
					j++; // Skip multiple blank lines
				}

				if (j < lines.length) {
					const nextLine = lines[j];
					if (isListContinuation(nextLine)) {
						// List continues with indented continuation paragraph
						continue;
					} else if (isListItem(nextLine)) {
						// Check if it's the same list type
						const nextIsOrdered = ORDERED_LIST_REGEX.test(nextLine);
						if (nextIsOrdered === currentListOrdered) {
							// Same type - continue the list (loose list)
							continue;
						}
					}
				}
				// List ends here
				blocks.push([blockStart, lastItemEnd]);
				blockStart = null;
				currentListOrdered = null;
			} else if (isListContinuation(line)) {
				// Indented continuation content - extend the block
				lastItemEnd = i;
			} else {
				// Non-list, non-indented content - end the block
				blocks.push([blockStart, lastItemEnd]);
				blockStart = null;
				currentListOrdered = null;
			}
		}
	}

	// Handle case where list goes to end of document
	if (blockStart !== null) {
		blocks.push([blockStart, lastItemEnd]);
	}

	return blocks;
}

/**
 * Check if a list is completely ordered or unordered
 *
 * Useful for validation and normalization.
 *
 * @param list - ListNode to check
 * @returns 'ordered' | 'unordered' | 'mixed'
 */
export function getListType(list: ListNode): 'ordered' | 'unordered' | 'mixed' {
	const hasOrdered = list.ordered;

	// Check nested lists
	const nestedTypes = new Set<boolean>();
	nestedTypes.add(hasOrdered);

	function checkNested(items: ListItemNode[]) {
		for (const item of items) {
			for (const child of item.children) {
				if (child.type === 'list') {
					nestedTypes.add(child.ordered);
					checkNested(child.items);
				}
			}
		}
	}

	checkNested(list.items);

	if (nestedTypes.size === 1) {
		return hasOrdered ? 'ordered' : 'unordered';
	}

	return 'mixed';
}

/**
 * Get the total number of items in a list (including nested)
 *
 * @param list - ListNode to count
 * @returns Total item count
 */
export function countListItems(list: ListNode): number {
	let count = list.items.length;

	for (const item of list.items) {
		for (const child of item.children) {
			if (child.type === 'list') {
				count += countListItems(child);
			}
		}
	}

	return count;
}

/**
 * Flatten a nested list into a flat array of items
 *
 * Useful for converting nested lists to a simple enumeration.
 *
 * @param list - ListNode to flatten
 * @returns Array of item contents (strings)
 */
export function flattenList(list: ListNode): string[] {
	const items: string[] = [];

	function traverse(listNode: ListNode) {
		for (const item of listNode.items) {
			// Extract text content from paragraphs
			for (const child of item.children) {
				if (child.type === 'paragraph') {
					const text = child.children
						.filter((n) => n.type === 'text')
						.map((n) => (n.type === 'text' ? n.content : ''))
						.join('');
					if (text) items.push(text);
				} else if (child.type === 'list') {
					traverse(child);
				}
			}
		}
	}

	traverse(list);
	return items;
}
