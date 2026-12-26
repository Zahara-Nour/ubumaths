<!--
	ListNode Component
	==================

	Renders an ordered or unordered list with support for:
	- Nested lists (recursive rendering)
	- Custom starting number for ordered lists
	- Rich content in list items (paragraphs, nested lists, images, videos, etc.)
	- Configurable numbering schemes via CSS classes

	The component handles recursive rendering by importing BlockRenderer
	which in turn can render nested ListNode components.

	Numbering scheme support:
	- enumerateDepth: Current depth of ordered lists (itemize is transparent)
	- effectiveScheme: The numbering scheme to use (e.g., '1-a-i', 'a-i')
	- CSS classes: .scheme-{id} .enumerate-depth-{n} control numbering

	@see ExerciseDisplay.svelte for original renderList() implementation
-->
<script lang="ts">
	import type { ListItemNode, ASTNode, InlineNode } from '#lib/ubumark/index.ts';
	import type { SchemeId } from '#lib/types/list-numbering.ts';
	import type { GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
	import type { ExerciseHint } from '#lib/exercises/types.ts';
	import ParagraphNode from './ParagraphNode.svelte';
	import MathBlock from './MathBlock.svelte';
	import ImageDisplay from './ImageDisplay.svelte';
	import VideoDisplay from './VideoDisplay.svelte';
	import HorizontalRule from './HorizontalRule.svelte';
	import HeadingNode from './HeadingNode.svelte';
	import TableNode from './TableNode.svelte';
	import CodeBlock from './CodeBlock.svelte';
	import VariationTable from './VariationTable.svelte';
	import ProbabilityTree from './ProbabilityTree.svelte';
	import TrigCircle from './TrigCircle.svelte';
	import NumberLine from './NumberLine.svelte';
	import Courbe from './Courbe.svelte';
	import FigureBlock from './FigureBlock.svelte';
	import StatChart from './StatChart.svelte';
	import RangerPlacer from './RangerPlacer.svelte';
	import QrBlock from './QrBlock.svelte';
	import Engrenages from './Engrenages.svelte';
	import Tri from './Tri.svelte';
	import ScratchBlock from './ScratchBlock.svelte';
	import Horloge from './Horloge.svelte';
	import Partage from './Partage.svelte';
	import Espace from './Espace.svelte';
	import Operation from './Operation.svelte';
	import Collection from './Collection.svelte';
	import Monnaie from './Monnaie.svelte';
	import SchemaBarres from './SchemaBarres.svelte';
	// Self-import for recursive rendering (Svelte 5 pattern)
	import ListNode from './ListNode.svelte';
	import type { VariationTableNode } from '#lib/ubumark/types/variation-table.ts';
	import type { ProbabilityTreeNode } from '#lib/ubumark/types/probability-tree.ts';
	import type { TrigCircleNode } from '#lib/ubumark/types/trig-circle.ts';
	import type { NumberLineNode } from '#lib/ubumark/types/number-line.ts';
	import type { CourbeNode } from '#lib/ubumark/types/courbe.ts';
	import type { FigureNode } from '#lib/ubumark/types/figure.ts';
	import type { StatChartNode } from '#lib/ubumark/types/stat-chart.ts';
	import type { QrNode } from '#lib/ubumark/types/qr.ts';
	import type { EngrenagesNode } from '#lib/ubumark/types/engrenages.ts';
	import type { TriNode } from '#lib/ubumark/types/tri.ts';
	import type { ScratchNode } from '#lib/ubumark/types/scratch.ts';
	import type { HorlogeNode } from '#lib/ubumark/types/horloge.ts';
	import type { PartageNode } from '#lib/ubumark/types/partage.ts';
	import type { EspaceNode } from '#lib/ubumark/types/espace.ts';
	import type { OperationNode } from '#lib/ubumark/types/operation.ts';
	import type { CollectionNode } from '#lib/ubumark/types/collection.ts';
	import type { MonnaieNode } from '#lib/ubumark/types/monnaie.ts';
	import type { SchemaBarresNode } from '#lib/ubumark/types/schema-barres.ts';

	interface Props {
		ordered: boolean;
		start?: number;
		items: ListItemNode[];
		/** `:colonnes N` : nombre de colonnes (2 à 4), items lus en lignes */
		columns?: number;
		class?: string;
		/** Current enumerate depth (ordered lists only increment this) */
		enumerateDepth?: number;
		/** Effective numbering scheme to apply */
		effectiveScheme?: SchemeId | null;
		/** Callback when a hashtag is clicked */
		onHashtagClick?: (tag: string) => void;
		/** Callback when a mention is clicked */
		onMentionClick?: (username: string) => void;
		/** Configuration for generic function names in math parsing */
		genericFunctions?: GenericFunctionConfig | null;
		/** Available hints for {{hint:id}} references */
		hints?: ExerciseHint[];
		/** Callback when a hint is opened */
		onHintOpen?: (hintId: string) => void;
	}

	let {
		ordered,
		start = 1,
		items,
		columns,
		class: className = '',
		enumerateDepth = 0,
		effectiveScheme = null,
		onHashtagClick,
		onMentionClick,
		genericFunctions,
		hints = [],
		onHintOpen
	}: Props = $props();

	// `:colonnes N` : grille remplie ligne par ligne (même ordre que le PDF). L'écart
	// vertical passe par row-gap : la marge haute des items décalerait la 2e colonne.
	const isGrid = $derived(!!columns && columns > 1);
	const gridStyle = $derived(
		isGrid
			? `display: grid; grid-template-columns: repeat(${columns}, minmax(0, 1fr)); column-gap: 1.5rem; row-gap: 1.5rem;`
			: undefined
	);
	// Départ d'une liste numérotée (« 3. ») : le compteur CSS du schéma ignore
	// l'attribut `start`, il reçoit le départ par `--list-start` (list-numbering.css)
	const orderedStyle = $derived(
		[gridStyle, start > 1 ? `--list-start: ${start - 1};` : undefined].filter(Boolean).join(' ') ||
			undefined
	);
	const itemClass = $derived(isGrid ? 'text-foreground' : 'mt-6 text-foreground first:mt-0');

	// Compute depth for this list (only ordered lists increment depth)
	const currentDepth = $derived(ordered ? enumerateDepth + 1 : enumerateDepth);

	// CSS classes for list type and numbering scheme
	const listClasses = $derived.by(() => {
		const classes: string[] = [];

		if (ordered && effectiveScheme) {
			// Use custom numbering scheme
			classes.push(`scheme-${effectiveScheme}`);
			classes.push(`enumerate-depth-${currentDepth}`);
		} else if (ordered) {
			// Fallback to default decimal
			classes.push('list-decimal');
		} else {
			// Unordered list
			classes.push('list-disc');
		}

		return classes.join(' ');
	});

	/**
	 * Check if node is a list node for recursive rendering
	 */
	function isListNode(
		node: ASTNode
	): node is { type: 'list'; ordered: boolean; start?: number; items: ListItemNode[] } {
		return node.type === 'list';
	}

	/**
	 * Check if node is an image node
	 */
	function isImageNode(node: ASTNode): node is {
		type: 'image';
		src: string;
		alt?: string;
		title?: string;
		sizeClass?: 'inline' | 'small' | 'medium' | 'large' | 'full';
		widthPercent?: number;
		alignment?: 'left' | 'center' | 'right';
		caption?: string;
		originalWidth?: number;
		originalHeight?: number;
	} {
		return node.type === 'image';
	}

	/**
	 * Check if node is a paragraph node
	 */
	function isParagraphNode(node: ASTNode): node is { type: 'paragraph'; children: InlineNode[] } {
		return node.type === 'paragraph';
	}

	/**
	 * Check if node is a heading node
	 */
	function isHeadingNode(
		node: ASTNode
	): node is { type: 'heading'; level: 1 | 2 | 3 | 4 | 5 | 6; children: InlineNode[] } {
		return node.type === 'heading';
	}

	/**
	 * Check if node is a math-block node
	 */
	function isMathBlockNode(
		node: ASTNode
	): node is { type: 'math-block'; expression: string; syntax: 'latex' | 'custom' } {
		return node.type === 'math-block';
	}

	/**
	 * Check if node is a table node
	 */
	function isTableNode(node: ASTNode): node is {
		type: 'table';
		header: { content: string; align?: 'left' | 'center' | 'right' }[];
		rows: { content: string; align?: 'left' | 'center' | 'right' }[][];
		alignments: ('left' | 'center' | 'right')[];
		transpose?: boolean;
		cross?: boolean;
	} {
		return node.type === 'table';
	}

	/**
	 * Check if node is a code-block node
	 */
	function isCodeBlockNode(
		node: ASTNode
	): node is { type: 'code-block'; code: string; language?: string } {
		return node.type === 'code-block';
	}

	/**
	 * Check if node is a variation-table node
	 */
	function isVariationTableNode(node: ASTNode): node is VariationTableNode {
		return node.type === 'variation-table';
	}

	/**
	 * Check if node is a probability-tree node
	 */
	function isProbabilityTreeNode(node: ASTNode): node is ProbabilityTreeNode {
		return node.type === 'probability-tree';
	}

	/**
	 * Cercle trigonométrique (```trig en retrait dans un item de liste)
	 */
	function isTrigCircleNode(node: ASTNode): node is TrigCircleNode {
		return node.type === 'trig-circle';
	}

	/**
	 * Droite graduée (```line en retrait dans un item de liste)
	 */
	function isNumberLineNode(node: ASTNode): node is NumberLineNode {
		return node.type === 'number-line';
	}

	/**
	 * Bloc ```courbe en retrait dans un item de liste
	 */
	function isCourbeNode(node: ASTNode): node is CourbeNode {
		return node.type === 'courbe';
	}

	/**
	 * Bloc ```figure en retrait dans un item de liste
	 */
	function isFigureNode(node: ASTNode): node is FigureNode {
		return node.type === 'figure';
	}

	/**
	 * Bloc ```barres / ```circulaire en retrait dans un item de liste
	 */
	function isStatChartNode(node: ASTNode): node is StatChartNode {
		return node.type === 'stat-chart';
	}

	/**
	 * Bloc ```qr en retrait dans un item de liste
	 */
	function isQrNode(node: ASTNode): node is QrNode {
		return node.type === 'qr';
	}

	/** Bloc ```engrenages en retrait dans un item de liste */
	function isEngrenagesNode(node: ASTNode): node is EngrenagesNode {
		return node.type === 'engrenages';
	}

	/** Bloc ```tri en retrait dans un item de liste */
	function isTriNode(node: ASTNode): node is TriNode {
		return node.type === 'tri';
	}

	/**
	 * Bloc ```scratch en retrait dans un item de liste
	 */
	function isScratchNode(node: ASTNode): node is ScratchNode {
		return node.type === 'scratch';
	}

	/**
	 * Bloc ```horloge en retrait dans un item de liste
	 */
	function isHorlogeNode(node: ASTNode): node is HorlogeNode {
		return node.type === 'horloge';
	}

	/**
	 * Bloc ```operation en retrait dans un item de liste
	 */
	function isOperationNode(node: ASTNode): node is OperationNode {
		return node.type === 'operation';
	}

	/**
	 * Bloc ```collection en retrait dans un item de liste
	 */
	function isCollectionNode(node: ASTNode): node is CollectionNode {
		return node.type === 'collection';
	}

	/**
	 * Bloc ```monnaie en retrait dans un item de liste
	 */
	function isMonnaieNode(node: ASTNode): node is MonnaieNode {
		return node.type === 'monnaie';
	}

	/**
	 * Bloc ```schema-barres en retrait dans un item de liste
	 */
	function isSchemaBarresNode(node: ASTNode): node is SchemaBarresNode {
		return node.type === 'schema-barres';
	}

	/**
	 * Bloc ```partage en retrait dans un item de liste
	 */
	function isPartageNode(node: ASTNode): node is PartageNode {
		return node.type === 'partage';
	}

	/**
	 * Bloc d'espace (```cubes) en retrait dans un item de liste
	 */
	function isEspaceNode(node: ASTNode): node is EspaceNode {
		return node.type === 'espace';
	}

	/**
	 * Check if node is a block-level element (for hardbreak removal)
	 */
	function isBlockNode(node: ASTNode): boolean {
		return [
			'math-block',
			'code-block',
			'list',
			'image',
			'video',
			'table',
			'horizontal-rule',
			'variation-table',
			'probability-tree',
			'trig-circle',
			'number-line',
			'courbe',
			'figure',
			'stat-chart',
			'qr',
			'engrenages',
			'tri',
			'scratch',
			'horloge',
			'partage',
			'espace',
			'operation',
			'collection',
			'monnaie',
			'schema-barres',
			'ranger'
		].includes(node.type);
	}

	/**
	 * Remove leading/trailing hardbreaks from paragraphs at block boundaries.
	 * This prevents visual double line breaks when a paragraph is adjacent to a block.
	 *
	 * @param itemChildren - Array of block nodes in a list item
	 * @returns Processed array with boundary hardbreaks removed from paragraphs
	 */
	function removeBlockBoundaryHardbreaks(itemChildren: ASTNode[]): ASTNode[] {
		return itemChildren.map((child, index) => {
			if (!isParagraphNode(child)) return child;

			const prev = index > 0 ? itemChildren[index - 1] : null;
			const next = index < itemChildren.length - 1 ? itemChildren[index + 1] : null;
			const prevIsBlock = prev && isBlockNode(prev);
			const nextIsBlock = next && isBlockNode(next);

			// If no adjacent blocks, return as-is
			if (!prevIsBlock && !nextIsBlock) return child;

			// Clone children array to avoid mutation
			let newChildren = [...child.children];

			// Remove leading line-break if preceded by block
			if (prevIsBlock && newChildren.length > 0 && newChildren[0].type === 'line-break') {
				newChildren = newChildren.slice(1);
			}

			// Remove trailing line-break if followed by block
			if (
				nextIsBlock &&
				newChildren.length > 0 &&
				newChildren[newChildren.length - 1].type === 'line-break'
			) {
				newChildren = newChildren.slice(0, -1);
			}

			// Return modified paragraph
			return { ...child, children: newChildren };
		});
	}
</script>

{#if ordered}
	<ol
		class="{listClasses} my-1 text-foreground {className}"
		start={start > 1 ? start : undefined}
		style={orderedStyle}
	>
		{#each items as item, itemIndex (itemIndex)}
			{@const processedChildren = removeBlockBoundaryHardbreaks(item.children)}
			<li class={itemClass}>
				{#each processedChildren as child, childIndex (childIndex)}
					{#if isListNode(child)}
						<!-- Recursive list rendering with depth tracking -->
						<ListNode
							ordered={child.ordered}
							start={child.start}
							items={child.items}
							columns={child.columns}
							enumerateDepth={currentDepth}
							{effectiveScheme}
							{onHashtagClick}
							{onMentionClick}
							{genericFunctions}
							{hints}
							{onHintOpen}
						/>
					{:else if isParagraphNode(child)}
						<ParagraphNode
							children={child.children}
							{onHashtagClick}
							{onMentionClick}
							{genericFunctions}
							{hints}
							{onHintOpen}
						/>
					{:else if isHeadingNode(child)}
						<HeadingNode
							level={child.level}
							children={child.children}
							{onHashtagClick}
							{onMentionClick}
							{hints}
							{onHintOpen}
						/>
					{:else if isMathBlockNode(child)}
						<MathBlock expression={child.expression} syntax={child.syntax} {genericFunctions} />
					{:else if isImageNode(child)}
						<ImageDisplay
							src={child.src}
							alt={child.alt}
							title={child.title}
							sizeClass={child.sizeClass}
							widthPercent={child.widthPercent}
							alignment={child.alignment}
							caption={child.caption}
							originalWidth={child.originalWidth}
							originalHeight={child.originalHeight}
						/>
					{:else if child.type === 'video'}
						<VideoDisplay
							src={child.src}
							alt={child.alt}
							provider={child.provider}
							videoId={child.videoId}
							sizeClass={child.sizeClass}
							widthPercent={child.widthPercent}
							alignment={child.alignment}
							controls={child.controls}
							autoplay={child.autoplay}
							loop={child.loop}
							muted={child.muted}
						/>
					{:else if isTableNode(child)}
						<TableNode
							header={child.header}
							rows={child.rows}
							alignments={child.alignments}
							transpose={child.transpose}
							cross={child.cross}
						/>
					{:else if isCodeBlockNode(child)}
						<CodeBlock code={child.code} language={child.language} />
					{:else if isVariationTableNode(child)}
						<VariationTable node={child} />
					{:else if isProbabilityTreeNode(child)}
						<ProbabilityTree node={child} />
					{:else if isTrigCircleNode(child)}
						<TrigCircle node={child} />
					{:else if isNumberLineNode(child)}
						<NumberLine node={child} />
					{:else if isCourbeNode(child)}
						<Courbe node={child} />
					{:else if isFigureNode(child)}
						<FigureBlock node={child} />
					{:else if isStatChartNode(child)}
						<StatChart node={child} />
					{:else if isQrNode(child)}
						<QrBlock node={child} />
					{:else if isEngrenagesNode(child)}
						<Engrenages node={child} />
					{:else if isTriNode(child)}
						<Tri node={child} />
					{:else if isScratchNode(child)}
						<ScratchBlock node={child} />
					{:else if isHorlogeNode(child)}
						<Horloge node={child} />
					{:else if isPartageNode(child)}
						<Partage node={child} />
					{:else if isEspaceNode(child)}
						<Espace node={child} />
					{:else if isOperationNode(child)}
						<Operation node={child} />
					{:else if isCollectionNode(child)}
						<Collection node={child} />
					{:else if isMonnaieNode(child)}
						<Monnaie node={child} />
					{:else if isSchemaBarresNode(child)}
						<SchemaBarres node={child} />
					{:else if child.type === 'ranger'}
						<!-- Étiquettes à ranger dans un item de liste de cours (écart L89) -->
						<RangerPlacer node={child} />
					{:else if child.type === 'horizontal-rule'}
						<HorizontalRule />
					{/if}
				{/each}
			</li>
		{/each}
	</ol>
{:else}
	<ul class="{listClasses} my-1 ml-4 text-foreground {className}" style={gridStyle}>
		{#each items as item, itemIndex (itemIndex)}
			{@const processedChildren = removeBlockBoundaryHardbreaks(item.children)}
			<li class={itemClass}>
				{#each processedChildren as child, childIndex (childIndex)}
					{#if isListNode(child)}
						<!-- Recursive list rendering with depth tracking (itemize doesn't increment depth) -->
						<ListNode
							ordered={child.ordered}
							start={child.start}
							items={child.items}
							columns={child.columns}
							enumerateDepth={currentDepth}
							{effectiveScheme}
							{onHashtagClick}
							{onMentionClick}
							{genericFunctions}
							{hints}
							{onHintOpen}
						/>
					{:else if isParagraphNode(child)}
						<ParagraphNode
							children={child.children}
							{onHashtagClick}
							{onMentionClick}
							{genericFunctions}
							{hints}
							{onHintOpen}
						/>
					{:else if isHeadingNode(child)}
						<HeadingNode
							level={child.level}
							children={child.children}
							{onHashtagClick}
							{onMentionClick}
							{hints}
							{onHintOpen}
						/>
					{:else if isMathBlockNode(child)}
						<MathBlock expression={child.expression} syntax={child.syntax} {genericFunctions} />
					{:else if isImageNode(child)}
						<ImageDisplay
							src={child.src}
							alt={child.alt}
							title={child.title}
							sizeClass={child.sizeClass}
							widthPercent={child.widthPercent}
							alignment={child.alignment}
							caption={child.caption}
							originalWidth={child.originalWidth}
							originalHeight={child.originalHeight}
						/>
					{:else if child.type === 'video'}
						<VideoDisplay
							src={child.src}
							alt={child.alt}
							provider={child.provider}
							videoId={child.videoId}
							sizeClass={child.sizeClass}
							widthPercent={child.widthPercent}
							alignment={child.alignment}
							controls={child.controls}
							autoplay={child.autoplay}
							loop={child.loop}
							muted={child.muted}
						/>
					{:else if isTableNode(child)}
						<TableNode
							header={child.header}
							rows={child.rows}
							alignments={child.alignments}
							transpose={child.transpose}
							cross={child.cross}
						/>
					{:else if isCodeBlockNode(child)}
						<CodeBlock code={child.code} language={child.language} />
					{:else if isVariationTableNode(child)}
						<VariationTable node={child} />
					{:else if isProbabilityTreeNode(child)}
						<ProbabilityTree node={child} />
					{:else if isTrigCircleNode(child)}
						<TrigCircle node={child} />
					{:else if isNumberLineNode(child)}
						<NumberLine node={child} />
					{:else if isCourbeNode(child)}
						<Courbe node={child} />
					{:else if isFigureNode(child)}
						<FigureBlock node={child} />
					{:else if isStatChartNode(child)}
						<StatChart node={child} />
					{:else if isQrNode(child)}
						<QrBlock node={child} />
					{:else if isEngrenagesNode(child)}
						<Engrenages node={child} />
					{:else if isTriNode(child)}
						<Tri node={child} />
					{:else if isScratchNode(child)}
						<ScratchBlock node={child} />
					{:else if isHorlogeNode(child)}
						<Horloge node={child} />
					{:else if isPartageNode(child)}
						<Partage node={child} />
					{:else if isEspaceNode(child)}
						<Espace node={child} />
					{:else if isOperationNode(child)}
						<Operation node={child} />
					{:else if isCollectionNode(child)}
						<Collection node={child} />
					{:else if isMonnaieNode(child)}
						<Monnaie node={child} />
					{:else if isSchemaBarresNode(child)}
						<SchemaBarres node={child} />
					{:else if child.type === 'ranger'}
						<!-- Étiquettes à ranger dans un item de liste de cours (écart L89) -->
						<RangerPlacer node={child} />
					{:else if child.type === 'horizontal-rule'}
						<HorizontalRule />
					{/if}
				{/each}
			</li>
		{/each}
	</ul>
{/if}
