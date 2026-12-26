<!--
	Traverser.svelte
	================

	Bloc ```traverser (chantier `peages`, journal `docs/wip/peages-progress.md`). Sans
	`traverser:` : la grille seule (`solution: oui` : le bon chemin teinté et ses valeurs). Avec
	`traverser: oui` : l'élève trace le chemin de la première case à la dernière.

	- Il touche d'abord la case en haut à gauche, puis une case voisine de la dernière, jamais une
	  case déjà prise ; les cases qu'il peut toucher sont cerclées. Toucher la dernière case
	  l'efface ; « Tout effacer ». Arrivé à la sortie, il ne peut plus qu'effacer.
	- Pendant qu'il cherche, ni le nombre en cours, ni la réaction d'un contrôle (David,
	  2026-12-26) : c'est à lui de calculer.
	- Réponse de la case : le chemin en texte (`ecrireChemin`), jugé par le serveur.
	- Après la validation : le chemin vert s'il est juste, rouge sinon, la case où il casse en
	  rouge vif, le bon chemin cerclé en pointillés.
	- Hors question (aperçu, cours) : le geste libre, rien de jugé.

	@module components/markdown/nodes/Traverser
-->
<script lang="ts">
	import { ecrireChemin, lireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
	import {
		calculDuChemin,
		ecrireNombre,
		readExpectedTraverserAnswer,
		traverserAnswerVerdict
	} from '#lib/ubumark/utils/traverser-answer.ts';
	import {
		TRAVERSER_UNAVAILABLE,
		type Case,
		type TraverserNode
	} from '#lib/ubumark/types/traverser.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import TraverserGrille from './TraverserGrille.svelte';

	interface Props {
		node: TraverserNode;
		/** La case de la question ; absente : geste libre, rien de jugé */
		answer?: BuildCase;
		/** Réponse attendue de la case (grille et chemin) : le bon chemin après une erreur */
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

	/** Chemin du geste libre (sans case) */
	let libre = $state('');

	let spec = $derived(node.spec);
	let valeur = $derived(answer ? answer.value : libre);
	let chemin = $derived(lireChemin(valeur) ?? []);
	let verdict = $derived(answer?.isCorrect ?? null);
	let verrouille = $derived((answer?.disabled ?? false) || verdict !== null);
	let derniere = $derived(chemin.length > 0 ? chemin[chemin.length - 1] : null);
	let arrive = $derived(
		spec !== null && derniere?.col === spec.colonnes && derniere.ligne === spec.lignes
	);

	/** Les cases que l'élève peut toucher : l'entrée, puis la dernière et ses voisines libres */
	let touchables = $derived.by((): Case[] | null => {
		if (spec === null) return null;
		// Verrouillé : les cases restent des boutons (le focus ne se perd pas), aucune ne répond
		if (verrouille) return [];
		if (derniere === null) return [{ ligne: 1, col: 1 }];
		if (arrive) return [derniere];
		const pris = new Set(chemin.map((c) => `${c.ligne},${c.col}`));
		const voisines = [
			{ ligne: derniere.ligne - 1, col: derniere.col },
			{ ligne: derniere.ligne + 1, col: derniere.col },
			{ ligne: derniere.ligne, col: derniere.col - 1 },
			{ ligne: derniere.ligne, col: derniere.col + 1 }
		].filter(
			(v) =>
				v.ligne >= 1 &&
				v.ligne <= spec.lignes &&
				v.col >= 1 &&
				v.col <= spec.colonnes &&
				!pris.has(`${v.ligne},${v.col}`)
		);
		return [derniere, ...voisines];
	});

	/** Après la validation : la grille et le bon chemin (la réponse attendue, sinon le bloc) */
	let attendu = $derived(
		(expected !== undefined ? readExpectedTraverserAnswer(expected) : null) ?? spec
	);
	let faute = $derived.by(() => {
		if (verdict !== false || expected === undefined) return null;
		const rang = traverserAnswerVerdict(valeur, expected).rang;
		return rang === undefined ? null : (chemin[rang] ?? null);
	});

	let etat = $derived.by(() => {
		if (chemin.length === 0) return 'Touche la case en haut à gauche pour commencer.';
		if (arrive) return 'Tu es à la sortie. Avec quel nombre ?';
		return `${chemin.length} case${chemin.length > 1 ? 's' : ''} dans ton chemin.`;
	});

	// =============================================================================
	// Fonctions
	// =============================================================================

	function emit(next: Case[]) {
		const texte = ecrireChemin(next);
		if (answer) answer.onChange(texte);
		else libre = texte;
	}

	function toucher(c: Case) {
		if (derniere !== null && derniere.ligne === c.ligne && derniere.col === c.col) {
			emit(chemin.slice(0, -1));
		} else {
			emit([...chemin, c]);
		}
	}
</script>

{#if spec === null || node.errors.length > 0}
	{#if errorsVisible}
		<div class="rounded-md border border-destructive p-3 text-sm text-foreground {className}">
			<p class="font-medium text-destructive">Bloc traverser : question non affichée</p>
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
			{TRAVERSER_UNAVAILABLE}
		</div>
	{/if}
{:else if !spec.traverser}
	<div class="traverser my-3 w-full {className}">
		<TraverserGrille
			grille={spec}
			chemin={spec.solution ? spec.chemin : []}
			verdict={spec.solution ? true : null}
			valeurs={spec.solution ? calculDuChemin(spec).map((p) => p.valeur) : null}
		/>
	</div>
{:else}
	<div
		class="traverser my-3 flex w-full flex-col items-stretch gap-2 rounded-md border-2 p-2 {verdict ===
		true
			? 'traverser-cadre-juste'
			: verdict === false
				? 'traverser-cadre-faux'
				: 'border-transparent'} {className}"
		role="group"
		aria-labelledby="{uid}-consigne"
	>
		<p id="{uid}-consigne" class="sr-only">
			Trace le chemin qui transforme {ecrireNombre(spec.depart)} en {ecrireNombre(spec.cible)}, de
			la case en haut à gauche à la case en bas à droite.
		</p>
		<TraverserGrille
			grille={spec}
			{chemin}
			{verdict}
			{faute}
			attendu={verdict === false ? (attendu?.chemin ?? null) : null}
			{touchables}
			ontoucher={toucher}
		/>
		{#if !verrouille}
			<div class="flex flex-wrap items-center justify-center gap-3">
				<p class="text-sm text-muted-foreground" aria-live="polite">{etat}</p>
				<button
					type="button"
					class="traverser-action"
					disabled={chemin.length === 0}
					onclick={() => emit([])}
				>
					Tout effacer
				</button>
			</div>
		{/if}
	</div>
{/if}

<style>
	.traverser-cadre-juste {
		border-color: var(--color-success);
	}

	.traverser-cadre-faux {
		border-color: var(--color-destructive);
	}

	.traverser-action {
		min-height: 2.5rem;
		padding: 0 0.9rem;
		border: 1px solid var(--color-border);
		border-radius: 0.5rem;
		background: var(--color-background);
		font-size: 0.875rem;
	}

	.traverser-action:disabled {
		opacity: 0.5;
	}
</style>
