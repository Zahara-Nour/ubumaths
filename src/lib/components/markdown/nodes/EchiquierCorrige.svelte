<!--
	EchiquierCorrige.svelte
	=======================

	Corrigé d'un échiquier à construire : copie corrigée, verso de la carte flash, bonne
	réponse affichée.

	- Avec la réponse de l'élève : son tableau (bord vert si c'est juste, rouge sinon), en-têtes
	  et cases fausses en rouge, son grisage (PR 2) et pourquoi c'est faux.
	- Sans réponse : le tableau de l'auteur, et « L'ordre des lignes et des colonnes ne compte
	  pas. »

	@module components/markdown/nodes/EchiquierCorrige
-->
<script lang="ts">
	import { ECHIQUIER_UNAVAILABLE, type EchiquierNode } from '#lib/ubumark/types/echiquier.ts';
	import {
		echiquierAnswerVerdict,
		lireReponseEchiquier,
		readExpectedEchiquierAnswer,
		TABLEAU_VIDE,
		tableauDeLAuteur,
		type TableauEchiquier
	} from '#lib/ubumark/utils/echiquier-answer.ts';
	import EchiquierTableau from './EchiquierTableau.svelte';

	interface Props {
		node: EchiquierNode;
		/** Réponse de l'élève (JSON) ; null : le corrigé seul */
		answer: string | null;
		/** Verdict de la réponse (sans réponse : ignoré) */
		correct?: boolean;
		/** Réponse attendue de la case */
		expected?: string;
	}

	let { node, answer, correct = false, expected }: Props = $props();

	/** Le tableau de l'auteur : la réponse attendue (l'énoncé masqué ne l'a plus), sinon le bloc */
	let attendu = $derived.by((): TableauEchiquier | null => {
		const lu = expected !== undefined ? readExpectedEchiquierAnswer(expected) : null;
		if (lu !== null) return lu;
		const spec = node.spec;
		if (spec === null || spec.masque) return null;
		return tableauDeLAuteur(spec);
	});

	let tableau = $derived(
		answer === null ? attendu : (lireReponseEchiquier(answer) ?? TABLEAU_VIDE)
	);

	let detail = $derived(
		answer !== null && !correct && expected !== undefined
			? echiquierAnswerVerdict(answer, expected)
			: null
	);
</script>

{#if tableau === null}
	<div
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		{ECHIQUIER_UNAVAILABLE}
	</div>
{:else}
	<div class="echiquier-corrige flex w-full flex-col gap-2">
		<EchiquierTableau
			{tableau}
			verdict={answer === null ? null : correct}
			lignesFausses={detail?.lignesFausses ?? []}
			colonnesFausses={detail?.colonnesFausses ?? []}
			casesFausses={detail?.casesFausses ?? []}
			lignesGrisFausses={detail?.lignesGrisFausses ?? []}
			colonnesGrisFausses={detail?.colonnesGrisFausses ?? []}
			label={answer === null ? 'Un échiquier juste' : 'Ton échiquier'}
		/>
		{#if detail?.message}
			<p class="text-center text-sm text-destructive">{detail.message}</p>
		{/if}
		{#if answer === null}
			<p class="text-center text-sm text-muted-foreground">
				L'ordre des lignes et des colonnes ne compte pas.
			</p>
		{/if}
	</div>
{/if}
