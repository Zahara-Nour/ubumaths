<!--
	Echiquier.svelte
	================

	Bloc ```echiquier (chantier `outil-echiquier`, outil n° 67) : l'échiquier d'un problème,
	grandeurs en lignes, objets en colonnes, données dans les cases.

	- Sans `construire: oui` (ou avec `solution: oui`) : le tableau de l'auteur, en lecture.
	- Question (`construire: oui` et sa case) : l'élève part d'une ligne et d'une colonne, choisit
	  les en-têtes et les données dans des listes, ajoute et retire des lignes et des colonnes.
	  Sa réponse est le tableau en JSON (`ecrireTableau`), jugé par le serveur (ordre
	  indifférent). Après la validation : bord vert ou rouge, en-têtes et cases fausses en rouge,
	  la raison dessous.
	- `griser:` (PR 2) : en question, un bouton « Griser » sous chaque en-tête ; le tableau de
	  l'auteur montre ses lignes et colonnes à griser hachurées.
	- `construire: oui` hors question (cours, aperçu) : un tableau vide et les listes en texte,
	  comme sur la fiche PDF.

	@module components/markdown/nodes/Echiquier
-->
<script lang="ts">
	import {
		ECHIQUIER_CONSIGNE_HACHURE,
		ECHIQUIER_UNAVAILABLE,
		type EchiquierNode
	} from '#lib/ubumark/types/echiquier.ts';
	import {
		echiquierAnswerVerdict,
		ecrireTableau,
		lireReponseEchiquier,
		TABLEAU_VIDE,
		tableauDeLAuteur,
		tableauVide,
		type TableauEchiquier
	} from '#lib/ubumark/utils/echiquier-answer.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import EchiquierTableau from './EchiquierTableau.svelte';

	interface Props {
		node: EchiquierNode;
		/** La case de la question ; absente : rien à construire, rien de jugé */
		answer?: BuildCase;
		/** Réponse attendue de la case : pourquoi c'est faux */
		expected?: string;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer */
		showErrors?: boolean;
		class?: string;
	}

	let { node, answer, expected, showErrors, class: className = '' }: Props = $props();

	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());

	let spec = $derived(node.spec);
	let tableauEleve = $derived(lireReponseEchiquier(answer?.value ?? '') ?? TABLEAU_VIDE);
	let verdict = $derived(answer?.isCorrect ?? null);
	let verrouille = $derived((answer?.disabled ?? false) || verdict !== null);
	let detail = $derived(
		verdict === false && expected !== undefined && answer !== undefined
			? echiquierAnswerVerdict(answer.value, expected)
			: null
	);

	/** Le tableau de l'auteur */
	let tableauAuteur = $derived(spec === null ? null : tableauDeLAuteur(spec));

	/** Hors question, à construire : un tableau vide d'une ligne et d'une colonne de plus (Q4) */
	let tableauAVide = $derived.by((): TableauEchiquier => {
		const nl = (spec?.lignes.length || 2) + 1;
		const nc = (spec?.colonnes.length || 2) + 1;
		return {
			lignes: Array.from({ length: nl }, () => ''),
			colonnes: Array.from({ length: nc }, () => ''),
			cases: Array.from({ length: nl }, () => Array.from({ length: nc }, () => ''))
		};
	});

	function ecrire(tableau: TableauEchiquier) {
		// Tableau revenu au départ (une ligne, une colonne, rien de choisi) : réponse vide
		// (« Tu n'as rien construit. »), pas un tableau faux. Une ligne ou une colonne ajoutée
		// à vide reste écrite, sinon le bouton serait sans effet.
		const depart =
			tableau.lignes.length === 1 &&
			tableau.colonnes.length === 1 &&
			tableauVide(tableau) &&
			(tableau.lignesGrises ?? []).length === 0 &&
			(tableau.colonnesGrises ?? []).length === 0;
		answer?.onChange(depart ? '' : ecrireTableau(tableau));
	}
</script>

{#if spec === null || node.errors.length > 0}
	{#if errorsVisible}
		<div class="rounded-md border border-destructive p-3 text-sm text-foreground {className}">
			<p class="font-medium text-destructive">Bloc echiquier : question non affichée</p>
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
			{ECHIQUIER_UNAVAILABLE}
		</div>
	{/if}
{:else if spec.construire && answer !== undefined}
	<div class="echiquier-bloc my-3 flex flex-col items-stretch gap-2 {className}">
		<EchiquierTableau
			tableau={tableauEleve}
			saisie={{
				choixLignes: spec.choixLignes,
				choixColonnes: spec.choixColonnes,
				donnees: spec.donnees,
				griser: spec.griser,
				onchange: ecrire
			}}
			{verdict}
			lignesFausses={detail?.lignesFausses ?? []}
			colonnesFausses={detail?.colonnesFausses ?? []}
			casesFausses={detail?.casesFausses ?? []}
			lignesGrisFausses={detail?.lignesGrisFausses ?? []}
			colonnesGrisFausses={detail?.colonnesGrisFausses ?? []}
			{verrouille}
			label="Échiquier à construire : grandeurs en lignes, objets en colonnes"
		/>
		{#if detail?.message}
			<p class="text-center text-sm text-destructive">{detail.message}</p>
		{/if}
	</div>
{:else if spec.construire && !spec.solution}
	<div class="echiquier-bloc my-3 flex flex-col items-stretch gap-2 {className}">
		<EchiquierTableau tableau={tableauAVide} label="Échiquier à construire" />
		<dl class="echiquier-choix mx-auto text-sm">
			<div>
				<dt>Grandeurs</dt>
				<dd>{spec.choixLignes.join(' ; ')}</dd>
			</div>
			<div>
				<dt>Objets</dt>
				<dd>{spec.choixColonnes.join(' ; ')}</dd>
			</div>
			<div>
				<dt>Données</dt>
				<dd>{spec.donnees.join(' ; ')}</dd>
			</div>
		</dl>
		{#if spec.griser}
			<p class="text-center text-sm">{ECHIQUIER_CONSIGNE_HACHURE}</p>
		{/if}
	</div>
{:else if tableauAuteur !== null}
	<div class="echiquier-bloc my-3 {className}">
		<EchiquierTableau tableau={tableauAuteur} label="Échiquier du problème" />
	</div>
{/if}

<style>
	.echiquier-choix div {
		display: flex;
		gap: 0.4rem;
	}

	.echiquier-choix dt {
		font-weight: 600;
	}

	.echiquier-choix dt::after {
		content: ' :';
	}
</style>
