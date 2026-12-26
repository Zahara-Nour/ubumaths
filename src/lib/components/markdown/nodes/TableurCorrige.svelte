<!--
	TableurCorrige.svelte
	=====================

	Corrigé d'une question « formule de tableur » (bloc ```tableur) : la feuille, avec dans
	chaque cellule `?` la formule de l'élève (cadre vert ou rouge) ou celle de l'auteur ; puis,
	pour chaque cellule :

	- avec la réponse de l'élève : sa formule et la raison si elle est fausse, une formule juste,
	  « D'autres formules sont justes. », et le tableau des essais (les nombres changés, ce que
	  donne sa formule, ce qu'il fallait), comme `CalculCorrige` ;
	- sans réponse : une formule juste et « D'autres formules sont justes. ».

	Les formules de l'auteur viennent des réponses attendues (`expected`) : l'énoncé masqué
	d'une évaluation notée ne les dit plus (`attendu B2: ?`).

	@module components/markdown/nodes/TableurCorrige
-->
<script lang="ts">
	import { TABLEUR_UNAVAILABLE, type TableurNode } from '#lib/ubumark/types/tableur.ts';
	import {
		formuleAttendueTableur,
		tableurAnswerVerdict,
		type EssaiTableur
	} from '#lib/ubumark/utils/tableur-answer.ts';
	import TableurGrille, { type CaseTableur } from './TableurGrille.svelte';

	// =============================================================================
	// Types
	// =============================================================================

	interface ReponseCase {
		answer: string;
		correct: boolean;
	}

	interface Props {
		node: TableurNode;
		/** La formule de l'élève et son verdict, une par cellule `?` ; absente : le corrigé seul */
		answers?: readonly ReponseCase[];
		/** Réponse attendue de chaque case (formules de l'auteur), prime sur le bloc */
		expected?: readonly string[];
	}

	interface Detail {
		adresse: string;
		eleve: ReponseCase | null;
		reference: string | null;
		message: string | null;
		essais: EssaiTableur[];
	}

	// =============================================================================
	// Props
	// =============================================================================

	let { node, answers, expected }: Props = $props();

	// =============================================================================
	// État dérivé
	// =============================================================================

	let spec = $derived(node.spec);

	let details = $derived.by((): Detail[] => {
		if (spec === null) return [];
		const s = spec;
		return s.cases.map((adresse, k) => {
			const attendu = expected?.[k];
			const reference =
				(attendu !== undefined ? formuleAttendueTableur(attendu) : null) ??
				s.attendus[adresse] ??
				null;
			const eleve = answers?.[k] ?? null;
			const verdict =
				eleve !== null && attendu !== undefined
					? tableurAnswerVerdict(eleve.answer, attendu)
					: null;
			return {
				adresse,
				eleve,
				reference,
				message: eleve !== null && !eleve.correct ? (verdict?.message ?? null) : null,
				essais: verdict?.essais ?? []
			};
		});
	});

	let cases = $derived(
		details.map((d): CaseTableur => ({
			texte: d.eleve !== null ? d.eleve.answer : (d.reference ?? ''),
			champ: false,
			verdict: d.eleve !== null ? d.eleve.correct : null
		}))
	);

	// =============================================================================
	// Fonctions
	// =============================================================================

	/** La colonne des nombres changés : « Ici », « A2 = 3 », ou « Essai 2 » au-delà de 3 cellules */
	function libelle(essai: EssaiTableur): string {
		if (essai.rang === 0) return 'Ici';
		if (essai.cellules.length === 0 || essai.cellules.length > 3) return `Essai ${essai.rang}`;
		return essai.cellules.map((c) => `${c.adresse} = ${c.texte}`).join(' ; ');
	}
</script>

{#if spec === null}
	<div
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		{TABLEUR_UNAVAILABLE}
	</div>
{:else}
	<div
		class="tableur-corrige flex max-w-xl flex-col gap-3 text-sm"
		data-tableur
		data-tableur-corrige
		data-etat={answers === undefined || answers.length === 0
			? undefined
			: answers.every((a) => a.correct)
				? 'juste'
				: 'faux'}
	>
		<TableurGrille {spec} {cases} verrouille label="Feuille de tableur corrigée" />
		{#each details as detail (detail.adresse)}
			<div class="flex flex-col gap-1">
				{#if details.length > 1}
					<p class="font-medium">Cellule {detail.adresse}</p>
				{/if}
				{#if detail.eleve !== null}
					<p>
						<span class="text-muted-foreground">Ta formule :</span>
						<code class="tableur-code" data-etat={detail.eleve.correct ? 'juste' : 'faux'}
							>{detail.eleve.answer}</code
						>
					</p>
					{#if detail.message !== null}
						<p class="text-destructive">{detail.message}</p>
					{/if}
				{/if}
				{#if detail.reference !== null}
					<p>
						<span class="text-muted-foreground">Une formule juste :</span>
						<code class="tableur-code">{detail.reference}</code>
					</p>
				{/if}
				<p class="text-muted-foreground">D’autres formules sont justes.</p>
				{#if detail.essais.length > 0}
					<table class="tableur-essais w-auto border-collapse">
						<caption class="sr-only">
							Ce que donnent les formules quand les nombres changent
						</caption>
						<thead>
							<tr>
								<th scope="col">Nombres</th>
								<th scope="col">Ta formule donne</th>
								<th scope="col">Il fallait</th>
							</tr>
						</thead>
						<tbody>
							{#each detail.essais as essai (essai.rang)}
								<tr data-juste={essai.juste}>
									<th scope="row">{libelle(essai)}</th>
									<td class={essai.juste ? '' : 'tableur-essai-faux'}>{essai.eleve ?? 'erreur'}</td>
									<td>{essai.attendu}</td>
								</tr>
							{/each}
						</tbody>
					</table>
				{/if}
			</div>
		{/each}
	</div>
{/if}

<style>
	.tableur-code {
		overflow-wrap: anywhere;
		white-space: pre-wrap;
		padding: 0.05rem 0.3rem;
		border-radius: 0.25rem;
		border: 2px solid transparent;
	}

	.tableur-code[data-etat='juste'] {
		border-color: var(--color-success);
	}

	.tableur-code[data-etat='faux'] {
		border-color: var(--color-destructive);
	}

	.tableur-essais th,
	.tableur-essais td {
		border: 1px solid var(--color-border);
		padding: 0.25rem 0.75rem;
		text-align: center;
	}

	.tableur-essais thead th {
		font-weight: 500;
	}

	.tableur-essai-faux {
		color: var(--color-destructive);
		font-weight: 600;
	}
</style>
