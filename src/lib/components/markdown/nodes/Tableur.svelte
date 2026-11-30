<!--
	Tableur.svelte
	==============

	Bloc ```tableur (chantier `outil-formule-tableur`, outil n° 105) : une feuille de tableur ;
	dans chaque cellule `?`, l'élève tape une formule (champ texte d'une ligne, pas MathLive),
	aidé d'une rangée de touches `=  +  −  ×  ÷  (  )  :` pour le téléphone.

	- Réponse de chaque case : la formule tapée, telle quelle ; le juge la recalcule avec celle
	  de l'auteur sur la grille et sur des grilles d'essai (`tableur-answer.ts`).
	- Après la validation : cellule verte si c'est juste, rouge sinon, et la raison dessous.
	- Hors question (cours, aperçu) : la cellule `?` reste vide, ou montre la formule de
	  l'auteur (`solution: oui`) ; aucun champ.

	@module components/markdown/nodes/Tableur
-->
<script lang="ts">
	import { TABLEUR_UNAVAILABLE, type TableurNode } from '#lib/ubumark/types/tableur.ts';
	import { tableurAnswerVerdict } from '#lib/ubumark/utils/tableur-answer.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import TableurGrille, { type CaseTableur } from './TableurGrille.svelte';

	interface Props {
		node: TableurNode;
		/** Les cases de la question, une par cellule `?` ; absentes : rien à taper, rien de jugé */
		answers?: BuildCase[];
		/** Réponse attendue de chaque case : pourquoi c'est faux */
		expected?: readonly (string | undefined)[];
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer */
		showErrors?: boolean;
		class?: string;
	}

	let { node, answers, expected, showErrors, class: className = '' }: Props = $props();

	/** Les touches du téléphone : ce qu'elles écrivent */
	const TOUCHES = ['=', '+', '−', '×', '÷', '(', ')', ':'] as const;

	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());

	let spec = $derived(node.spec);
	let question = $derived(answers !== undefined && answers.length > 0);
	let verrouille = $derived(
		answers === undefined ||
			answers.every((a) => a.disabled) ||
			answers.some((a) => a.isCorrect !== null)
	);

	/** Le dernier champ touché : les touches écrivent dedans */
	let actif = $state<{ rang: number; champ: HTMLInputElement } | null>(null);

	let cases = $derived.by((): CaseTableur[] => {
		if (spec === null) return [];
		const s = spec;
		return s.cases.map((adresse, k) => {
			const a = answers?.[k];
			if (a === undefined) {
				return {
					texte: s.solution ? (s.attendus[adresse] ?? '') : '',
					champ: false,
					verdict: null
				};
			}
			return { texte: a.value, champ: true, verdict: a.isCorrect };
		});
	});

	/** Pourquoi chaque case fausse l'est (« B2 : … » quand il y a plusieurs cellules) */
	let raisons = $derived.by((): string[] => {
		if (spec === null || answers === undefined) return [];
		const plusieurs = spec.cases.length > 1;
		return spec.cases.flatMap((adresse, k) => {
			const a = answers[k];
			const attendu = expected?.[k];
			if (a?.isCorrect !== false || attendu === undefined) return [];
			const message = tableurAnswerVerdict(a.value, attendu).message;
			if (message === undefined) return [];
			return [plusieurs ? `${adresse} : ${message}` : message];
		});
	});

	function ecrire(rang: number, valeur: string) {
		answers?.[rang]?.onChange(valeur);
	}

	/** Une touche : son texte à la place de la sélection du dernier champ touché */
	function taper(touche: string) {
		const cible = actif ?? premierChamp();
		if (cible === null) return;
		const { rang, champ } = cible;
		const debut = champ.selectionStart ?? champ.value.length;
		const fin = champ.selectionEnd ?? champ.value.length;
		const valeur = `${champ.value.slice(0, debut)}${touche}${champ.value.slice(fin)}`;
		champ.value = valeur;
		ecrire(rang, valeur);
		const curseur = debut + touche.length;
		champ.focus();
		champ.setSelectionRange(curseur, curseur);
	}

	let racine = $state<HTMLElement | null>(null);

	function premierChamp(): { rang: number; champ: HTMLInputElement } | null {
		const champ = racine?.querySelector<HTMLInputElement>('input.tableur-champ');
		return champ ? { rang: 0, champ } : null;
	}
</script>

{#if spec === null || node.errors.length > 0}
	{#if errorsVisible}
		<div class="rounded-md border border-destructive p-3 text-sm text-foreground {className}">
			<p class="font-medium text-destructive">Bloc tableur : question non affichée</p>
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
			{TABLEUR_UNAVAILABLE}
		</div>
	{/if}
{:else}
	<div
		bind:this={racine}
		class="tableur-bloc my-3 flex flex-col items-stretch gap-2 {className}"
		data-tableur
		data-etat={answers?.every((a) => a.isCorrect === true)
			? 'juste'
			: answers?.some((a) => a.isCorrect === false)
				? 'faux'
				: undefined}
	>
		<TableurGrille
			{spec}
			{cases}
			{verrouille}
			oninput={(rang, valeur) => ecrire(rang, valeur)}
			onfocus={(rang, champ) => (actif = { rang, champ })}
			label="Feuille de tableur"
		/>
		{#if question && !verrouille}
			<div class="tableur-touches" role="group" aria-label="Touches du tableur">
				{#each TOUCHES as touche (touche)}
					<button
						type="button"
						class="tableur-touche"
						aria-label="Écrire {touche}"
						onpointerdown={(e) => e.preventDefault()}
						onclick={() => taper(touche)}>{touche}</button
					>
				{/each}
			</div>
		{/if}
		{#each raisons as raison, i (i)}
			<p class="text-center text-sm text-destructive">{raison}</p>
		{/each}
	</div>
{/if}

<style>
	.tableur-touches {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.35rem;
	}

	.tableur-touche {
		min-width: 2.5rem;
		min-height: 2.5rem;
		padding: 0 0.5rem;
		border: 1px solid var(--color-border);
		border-radius: 0.4rem;
		background: var(--color-muted);
		color: var(--color-foreground);
		font-size: 1.1rem;
		font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
	}

	.tableur-touche:active {
		background: var(--color-border);
	}
</style>
