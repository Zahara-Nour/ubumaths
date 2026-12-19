<!--
	RayerCorrige.svelte
	===================

	Corrigé d'une grille à rayer (bloc ```rayer, `rayer: oui`) : copie corrigée, verso de la
	carte flash, bonne réponse affichée.

	- Avec la réponse de l'élève : sa grille (cadre vert si c'est juste, rouge sinon, les totaux
	  des lignes et colonnes fausses en rouge) et pourquoi c'est faux ; faux : la grille juste
	  dessous.
	- Sans réponse : la grille juste.
	- Sous la grille juste : le calcul de chaque ligne (« −3 + 5 + 4 = 6 »).

	@module components/markdown/nodes/RayerCorrige
-->
<script lang="ts">
	import {
		calculDeLigne,
		casesRayees,
		ecrireRayees,
		lireRayees,
		rayerAnswerVerdict,
		readExpectedRayerAnswer,
		type RayerAttendu
	} from '#lib/ubumark/utils/rayer-answer.ts';
	import { RAYER_UNAVAILABLE, type RayerNode } from '#lib/ubumark/types/rayer.ts';
	import RayerGrille from './RayerGrille.svelte';

	interface Props {
		node: RayerNode;
		/** Cases rayées par l'élève (texte) ; null : le corrigé seul */
		answer: string | null;
		/** Verdict de la réponse (sans réponse : ignoré) */
		correct?: boolean;
		/** Réponse attendue de la case (JSON) */
		expected?: string;
	}

	let { node, answer, correct = false, expected }: Props = $props();

	let spec = $derived(node.spec);
	let attendu = $derived.by((): RayerAttendu | null => {
		if (spec === null) return null;
		const lu = expected !== undefined ? readExpectedRayerAnswer(expected) : null;
		return (
			lu ?? {
				echelle: spec.nombres.echelle,
				valeurs: spec.valeurs,
				lignes: spec.totauxLignes,
				colonnes: spec.totauxColonnes,
				rayees: casesRayees(spec.rayees)
			}
		);
	});
	let detail = $derived.by(() => {
		if (answer === null || attendu === null) return null;
		const verdict = correct
			? null
			: rayerAnswerVerdict(
					answer,
					expected ?? JSON.stringify({ ...attendu, rayees: ecrireRayees(attendu.rayees) })
				);
		return { rayees: lireRayees(answer) ?? [], verdict };
	});
	let calculs = $derived(
		attendu === null ? [] : attendu.valeurs.map((_, l) => calculDeLigne(attendu, l))
	);
</script>

{#if spec === null || attendu === null}
	<div
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		{RAYER_UNAVAILABLE}
	</div>
{:else}
	<div class="rayer-corrige flex w-full flex-col gap-2">
		{#if detail !== null}
			<div class="rounded-md border-2 p-2 {correct ? 'rayer-cadre-juste' : 'rayer-cadre-faux'}">
				<RayerGrille
					echelle={attendu.echelle}
					valeurs={attendu.valeurs}
					totauxLignes={attendu.lignes}
					totauxColonnes={attendu.colonnes}
					rayees={detail.rayees}
					verdict={correct}
					lignesFausses={detail.verdict?.lignesFausses ?? []}
					colonnesFausses={detail.verdict?.colonnesFausses ?? []}
					label="Ta grille"
				/>
			</div>
			{#if detail.verdict?.message}
				<p class="text-center text-sm text-destructive">{detail.verdict.message}</p>
			{/if}
		{/if}
		{#if detail === null || !correct}
			{#if detail !== null}
				<p class="text-center text-sm text-muted-foreground">La grille juste :</p>
			{/if}
			<RayerGrille
				echelle={attendu.echelle}
				valeurs={attendu.valeurs}
				totauxLignes={attendu.lignes}
				totauxColonnes={attendu.colonnes}
				rayees={attendu.rayees}
				verdict={true}
				label="La grille juste"
			/>
		{/if}
		<ul class="mx-auto text-sm" aria-label="Le calcul de chaque ligne">
			{#each calculs as calcul, l (l)}
				<li class="tabular-nums">{calcul}</li>
			{/each}
		</ul>
	</div>
{/if}

<style>
	.rayer-cadre-juste {
		border-color: var(--color-success);
	}

	.rayer-cadre-faux {
		border-color: var(--color-destructive);
	}
</style>
