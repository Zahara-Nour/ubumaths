<!--
	Rayer.svelte
	============

	Bloc ```rayer (chantier `comptes-mere-ubu`, journal `docs/archive/wip/comptes-mere-ubu-progress.md`).
	Sans `rayer:` : la grille seule (`solution: oui` : les bonnes cases rayées). Avec
	`rayer: oui` : l'élève raye des nombres.

	- Il touche une case : elle est rayée ; la retoucher la remet ; « Tout remettre ». Rien ne
	  change dans les totaux pendant qu'il cherche (phase 0, Q3 : l'appli ne calcule pas à sa
	  place).
	- Réponse de la case : les cases rayées en texte (`ecrireRayees`), jugées par le serveur.
	- Après la validation : cadre vert s'il est juste, rouge sinon, et les totaux des lignes et
	  colonnes qui ne tombent pas juste en rouge.
	- Hors question (aperçu, cours) : le geste libre, rien de jugé.

	@module components/markdown/nodes/Rayer
-->
<script lang="ts">
	import {
		ecrireRayees,
		lireRayees,
		rayerAnswerVerdict,
		casesRayees
	} from '#lib/ubumark/utils/rayer-answer.ts';
	import { RAYER_UNAVAILABLE, type Case, type RayerNode } from '#lib/ubumark/types/rayer.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import RayerGrille from './RayerGrille.svelte';

	interface Props {
		node: RayerNode;
		/** La case de la question ; absente : geste libre, rien de jugé */
		answer?: BuildCase;
		/** Réponse attendue de la case (JSON) : les totaux faux après une erreur */
		expected?: string;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer */
		showErrors?: boolean;
		class?: string;
	}

	let { node, answer, expected, showErrors, class: className = '' }: Props = $props();

	const uid = $props.id();
	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());

	// =============================================================================
	// Variables
	// =============================================================================

	/** Cases rayées du geste libre (sans case) */
	let libre = $state('');

	let spec = $derived(node.spec);
	let valeur = $derived(answer ? answer.value : libre);
	let rayees = $derived(lireRayees(valeur) ?? []);
	let verdict = $derived(answer?.isCorrect ?? null);
	let verrouille = $derived((answer?.disabled ?? false) || verdict !== null);

	/** Après une erreur : les lignes et colonnes qui ne tombent pas juste */
	let detail = $derived(
		verdict === false && expected !== undefined ? rayerAnswerVerdict(valeur, expected) : null
	);

	let etat = $derived(
		rayees.length === 0
			? 'Touche un nombre pour le rayer.'
			: `${rayees.length} case${rayees.length > 1 ? 's rayées' : ' rayée'}.`
	);

	// =============================================================================
	// Fonctions
	// =============================================================================

	function emit(next: Case[]) {
		const texte = ecrireRayees(next);
		if (answer) answer.onChange(texte);
		else libre = texte;
	}

	function toucher(c: Case) {
		const deja = rayees.some((r) => r.ligne === c.ligne && r.col === c.col);
		emit(deja ? rayees.filter((r) => r.ligne !== c.ligne || r.col !== c.col) : [...rayees, c]);
	}
</script>

{#if spec === null || node.errors.length > 0}
	{#if errorsVisible}
		<div class="rounded-md border border-destructive p-3 text-sm text-foreground {className}">
			<p class="font-medium text-destructive">Bloc rayer : question non affichée</p>
			<ul class="mt-1 list-disc pl-5">
				{#each node.errors as issue, i (i)}
					<li>{issue.message}</li>
				{/each}
			</ul>
		</div>
	{:else}
		<div
			class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
		>
			{RAYER_UNAVAILABLE}
		</div>
	{/if}
{:else if !spec.rayer}
	<div class="rayer my-3 {className}">
		<RayerGrille
			echelle={spec.nombres.echelle}
			valeurs={spec.valeurs}
			totauxLignes={spec.totauxLignes}
			totauxColonnes={spec.totauxColonnes}
			rayees={spec.solution ? casesRayees(spec.rayees) : []}
		/>
	</div>
{:else}
	<div
		class="rayer my-3 flex flex-col items-stretch gap-2 rounded-md border-2 p-2 {verdict === true
			? 'rayer-cadre-juste'
			: verdict === false
				? 'rayer-cadre-faux'
				: 'border-transparent'} {className}"
		role="group"
		aria-labelledby="{uid}-consigne"
	>
		<p id="{uid}-consigne" class="sr-only">
			Raye des nombres pour que chaque ligne et chaque colonne donne son total : le total d’une
			ligne est à sa droite, celui d’une colonne en dessous.
		</p>
		<RayerGrille
			echelle={spec.nombres.echelle}
			valeurs={spec.valeurs}
			totauxLignes={spec.totauxLignes}
			totauxColonnes={spec.totauxColonnes}
			{rayees}
			{verdict}
			lignesFausses={detail?.lignesFausses ?? []}
			colonnesFausses={detail?.colonnesFausses ?? []}
			ontoucher={toucher}
			{verrouille}
		/>
		{#if !verrouille}
			<div class="flex flex-wrap items-center justify-center gap-3">
				<p class="text-sm text-muted-foreground" aria-live="polite">{etat}</p>
				<button
					type="button"
					class="rayer-action"
					disabled={rayees.length === 0}
					onclick={() => emit([])}
				>
					Tout remettre
				</button>
			</div>
		{/if}
	</div>
{/if}

<style>
	.rayer-cadre-juste {
		border-color: var(--color-success);
	}

	.rayer-cadre-faux {
		border-color: var(--color-destructive);
	}

	.rayer-action {
		min-height: 2.5rem;
		padding: 0 0.9rem;
		border: 1px solid var(--color-border);
		border-radius: 0.5rem;
		background: var(--color-background);
		font-size: 0.875rem;
	}

	.rayer-action:disabled {
		opacity: 0.5;
	}
</style>
