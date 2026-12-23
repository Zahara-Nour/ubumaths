<!--
	Tri — bloc ```tri
	=================

	Des barres portant leur nombre, triées pas à pas (outil n° 127). Barres et
	boutons : `TriBarres.svelte`. Animé partout où il est écrit, énoncé compris.

	Bloc en erreur : messages pour le prof, cadre neutre pour l'élève (Q48).

	@module components/markdown/nodes/Tri
-->
<script lang="ts">
	import type { TriNode } from '#lib/ubumark/types/tri.ts';
	import { TRI_UNAVAILABLE } from '#lib/ubumark/types/tri.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import TriBarres from './TriBarres.svelte';

	interface Props {
		node: TriNode;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer (élève par défaut) */
		showErrors?: boolean;
		class?: string;
	}

	let { node, showErrors, class: className = '' }: Props = $props();

	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());
</script>

{#if node.errors.length > 0 || node.values === null}
	{#if errorsVisible}
		<div class="tri-erreur rounded-md border border-destructive p-3 text-sm {className}">
			<p class="font-medium text-destructive">Bloc tri : barres non dessinées</p>
			<ul class="mt-1 list-disc pl-5">
				{#each node.errors as issue, i (i)}
					<li>{issue.message}</li>
				{/each}
			</ul>
		</div>
	{:else}
		<div
			class="tri-indisponible rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
		>
			{TRI_UNAVAILABLE}
		</div>
	{/if}
{:else}
	<!-- Clé = les nombres : le tri repart quand ils changent, pas à chaque frappe ailleurs -->
	{#key node.values.join(';')}
		<TriBarres values={node.values} caption={node.caption} class={className} />
	{/key}
{/if}
