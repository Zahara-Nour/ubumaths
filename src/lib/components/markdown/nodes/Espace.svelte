<!--
	Espace — blocs d'espace (nœud `espace`)
	=======================================

	Aiguillage par genre : ```cubes → `Cubes.svelte` ; assemblage à geste
	(`dessiner:`, `retrouver:`) hors question (cours, aperçu) → `CubesGeste.svelte`,
	le geste sans jugement ; ```solide → `Solide.svelte`, ou `SolideGeste.svelte` pour un vecteur à tracer
	(`tracer:`, chantier `solide-vecteur`), la flèche juste seule avec `solution: oui` (outil 24) ; ```patron →
	`Patron.svelte`, ou `PatronGeste.svelte` pour un patron à geste (`designer:`,
	`completer:`) hors question (chantier `solides`, ADR 0034). Assemblage et patron à geste
	avec `solution: oui` (outil 112, corrigé d'une série imprimée) : la réponse, sans geste.

	@module components/markdown/nodes/Espace
-->
<script lang="ts">
	import type { EspaceNode } from '#lib/ubumark/types/espace.ts';
	import Cubes from './Cubes.svelte';
	import CubesGeste from './CubesGeste.svelte';
	import PatronGeste from './PatronGeste.svelte';
	import Solide from './Solide.svelte';
	import SolideGeste from './SolideGeste.svelte';
	import Patron from './Patron.svelte';

	interface Props {
		node: EspaceNode;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer (élève par défaut) */
		showErrors?: boolean;
		class?: string;
	}

	let { node, showErrors, class: className = '' }: Props = $props();
</script>

{#if node.genre === 'solide' && node.spec?.kind === 'solide' && node.spec.task && node.errors.length === 0}
	<SolideGeste {node} solution={node.spec.solution === true} class={className} />
{:else if node.genre === 'solide'}
	<Solide {node} {showErrors} class={className} />
{:else if node.genre === 'patron' && node.spec?.kind === 'patron' && node.spec.task && node.errors.length === 0}
	<PatronGeste {node} solution={node.spec.solution === true} class={className} />
{:else if node.genre === 'patron'}
	<Patron {node} {showErrors} class={className} />
{:else if node.genre === 'cubes' && node.spec?.kind === 'cubes' && node.spec.task && node.errors.length === 0}
	<CubesGeste {node} {showErrors} solution={node.spec.solution === true} class={className} />
{:else if node.genre === 'cubes'}
	<Cubes {node} {showErrors} class={className} />
{/if}
