<!--
	AssocierContenu — un élément (ou une étiquette) d'un ```associer
	=================================================================

	Texte et formules : `InlineMarkdown`, sur une ligne. Élément qui contient un bloc
	d'affichage (```courbe au lot 2 du chantier `associer`, ```figure, ```variation… à
	l'outil 27) : rendu en blocs, en petit (180 px au plus, 300 px pour un bloc large comme
	un tableau de variation ; la largeur de sa case sinon), pour que deux colonnes tiennent
	au téléphone.

	@module components/markdown/nodes/AssocierContenu
-->
<script lang="ts">
	import { associerItemHasBlock } from '#lib/ubumark/parser/associer-parser.ts';
	import { associerItemIsWide } from '#lib/ubumark/utils/associer.ts';
	import InlineMarkdown from '../InlineMarkdown.svelte';
	import MarkdownRenderer from '../MarkdownRenderer.svelte';

	// Types
	interface Props {
		content: string;
	}

	let { content }: Props = $props();

	// Variables
	let hasBlock = $derived(associerItemHasBlock(content));
	let wide = $derived(hasBlock && associerItemIsWide(content));
</script>

{#if hasBlock}
	<span class="associer-bloc" class:large={wide} data-associer-bloc>
		<MarkdownRenderer {content} />
	</span>
{:else}
	<InlineMarkdown {content} />
{/if}

<style>
	.associer-bloc {
		display: block;
		width: 180px;
		max-width: 100%;
		text-align: left;
		/* Le geste (trait, pose) se fait sur la case entière, pas dans la figure */
		pointer-events: none;
	}

	.associer-bloc.large {
		width: 300px;
	}

	.associer-bloc :global(> *) {
		margin-block: 0;
	}
</style>
