<!--
	TraverserCorrige.svelte
	=======================

	Corrigé d'une grille à traverser (bloc ```traverser, `traverser: oui`) : copie corrigée, verso
	de la carte flash, bonne réponse affichée.

	- Réponse fausse : le chemin de l'élève en rouge, la case où il casse en rouge vif, pourquoi,
	  puis le bon chemin en vert avec le nombre après chaque case.
	- Réponse juste, ou sans réponse : le chemin en vert avec le nombre après chaque case.
	- Dessous, toujours : le calcul, « 5 → 9 → 14 → 16 ».

	@module components/markdown/nodes/TraverserCorrige
-->
<script lang="ts">
	import { lireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
	import {
		calculDuChemin,
		cheminDit,
		readExpectedTraverserAnswer,
		traverserAnswerVerdict
	} from '#lib/ubumark/utils/traverser-answer.ts';
	import { TRAVERSER_UNAVAILABLE, type TraverserNode } from '#lib/ubumark/types/traverser.ts';
	import TraverserGrille from './TraverserGrille.svelte';

	interface Props {
		node: TraverserNode;
		/** Chemin de l'élève (texte) ; null : le corrigé seul */
		answer: string | null;
		/** Verdict de la réponse (sans réponse : ignoré) */
		correct?: boolean;
		/** Réponse attendue de la case (grille et chemin) */
		expected?: string;
	}

	let { node, answer, correct = false, expected }: Props = $props();

	let attendu = $derived(
		(expected !== undefined ? readExpectedTraverserAnswer(expected) : null) ?? node.spec
	);
	/** Le chemin faux de l'élève, à montrer au-dessus du bon */
	let faux = $derived.by(() => {
		if (answer === null || correct) return null;
		const chemin = lireChemin(answer) ?? [];
		const verdict = expected === undefined ? null : traverserAnswerVerdict(answer, expected);
		const faute = verdict?.rang === undefined ? null : (chemin[verdict.rang] ?? null);
		return { chemin, faute, message: verdict?.message ?? null };
	});
</script>

{#if attendu === null}
	<div
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		{TRAVERSER_UNAVAILABLE}
	</div>
{:else}
	<div class="traverser-corrige flex w-full flex-col gap-2">
		{#if faux !== null}
			<TraverserGrille
				grille={attendu}
				chemin={faux.chemin}
				verdict={false}
				faute={faux.faute}
				label="Ton chemin"
			/>
			{#if faux.message}
				<p class="text-center text-sm text-destructive">{faux.message}</p>
			{/if}
			<p class="text-center text-sm text-muted-foreground">Le bon chemin :</p>
		{/if}
		<TraverserGrille
			grille={attendu}
			chemin={attendu.chemin}
			verdict={true}
			valeurs={calculDuChemin(attendu).map((p) => p.valeur)}
			label="Le bon chemin : {cheminDit(attendu)}"
		/>
		<p class="text-center text-sm tabular-nums">{cheminDit(attendu)}</p>
	</div>
{/if}
