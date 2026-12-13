<!--
	CitedWorksheets
	===============
	Sous un travail à faire de l'éditeur du cahier : l'état de chaque fiche que
	la ligne cite (ADR 0053, « Fiche citée » ; mon-travail PR 2, points 1, 2, 11).

	- aucune distribution à la classe : « pas encore ouverte à la classe » et le
	  bouton « L'ouvrir à la classe » (une distribution, sans chapitre) ;
	- une distribution : la ligne la retient, rien à choisir ;
	- plusieurs : le prof choisit celle que retient la ligne (la plus récente
	  proposée d'abord).

	Le choix part à l'enregistrement ; le serveur le revérifie.
-->

<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { FileText } from '@lucide/svelte';
	import { format } from 'date-fns';
	import { fr } from 'date-fns/locale';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { extractResourceReferences } from '#lib/resources/references.ts';
	import type { ClassDistribution } from '#lib/types/journal.ts';

	interface Props {
		/** Texte courant de la ligne (ubumark). */
		content: string;
		classId: string;
		/** Distributions à la classe, par fiche ; fiche absente : pas encore lue. */
		distributions: Record<string, ClassDistribution[]>;
		/** Distribution retenue par fiche (choix du prof), liée à la ligne. */
		choices: Record<string, string>;
		/** Une fiche vient d'être ouverte à la classe : ses distributions. */
		onopened: (worksheetId: string, distributions: ClassDistribution[]) => void;
	}

	let { content, classId, distributions, choices = $bindable(), onopened }: Props = $props();

	const OPEN_ERROR = 'La fiche n’a pas pu être ouverte à la classe';

	let opening = $state<string | null>(null);

	/** Les fiches citées, une fois chacune, avec le libellé de leur première citation. */
	const cited = $derived.by(() => {
		const seen = new Map<string, string>();
		for (const reference of extractResourceReferences(content)) {
			if (reference.kind === 'worksheet' && !seen.has(reference.id)) {
				seen.set(reference.id, reference.label);
			}
		}
		return [...seen].map(([id, label]) => ({ id, label }));
	});

	function distributionLabel(d: ClassDistribution): string {
		const when = format(new Date(d.openedAt), 'd MMMM yyyy', { locale: fr });
		return d.title ? `${d.title} (ouverte le ${when})` : `Ouverte le ${when}`;
	}

	async function openToClass(worksheetId: string) {
		opening = worksheetId;
		try {
			const response = await fetch('/api/teacher/journal/open-worksheet', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ classId, worksheetId })
			});
			if (!response.ok) {
				// Un refus (400) dit pourquoi, par ex. un sujet d'évaluation pas encore
				// passé (L188) ; le reste garde le message générique.
				const body = (await response.json().catch(() => ({}))) as { error?: unknown };
				const raison =
					response.status === 400 && typeof body.error === 'string' ? body.error : OPEN_ERROR;
				toaster.error(raison);
				return;
			}
			const body = (await response.json()) as { distributions: ClassDistribution[] };
			onopened(worksheetId, body.distributions);
			if (body.distributions[0]) choices = { ...choices, [worksheetId]: body.distributions[0].id };
			toaster.success('Fiche ouverte à la classe');
		} catch {
			toaster.error(OPEN_ERROR);
		} finally {
			opening = null;
		}
	}
</script>

{#if cited.length > 0}
	<ul class="space-y-2" data-testid="cited-worksheets">
		{#each cited as fiche (fiche.id)}
			{@const list = distributions[fiche.id]}
			<li class="flex flex-wrap items-center gap-2 text-sm">
				<FileText class="h-4 w-4 flex-shrink-0 text-muted-foreground" />
				<span class="font-medium">{fiche.label}</span>
				{#if list === undefined}
					<!-- Pas encore lue : rien à dire -->
				{:else if list.length === 0}
					<span class="text-muted-foreground" data-testid="cited-worksheet-not-open">
						Fiche pas encore ouverte à la classe
					</span>
					<Button
						type="button"
						variant="outline"
						size="sm"
						disabled={opening !== null}
						onclick={() => openToClass(fiche.id)}
					>
						{opening === fiche.id ? 'Ouverture…' : 'L’ouvrir à la classe'}
					</Button>
				{:else if list.length === 1}
					<span class="text-muted-foreground">Ouverte à la classe</span>
				{:else}
					<span class="text-muted-foreground">Distribution :</span>
					<div class="min-w-[220px]">
						<MySelect
							type="single"
							value={list.some((d) => d.id === choices[fiche.id]) ? choices[fiche.id] : list[0].id}
							items={list.map((d) => ({ value: d.id, label: distributionLabel(d) }))}
							onValueChange={(value) => (choices = { ...choices, [fiche.id]: value })}
							triggerAriaLabel={`Distribution retenue pour ${fiche.label}`}
						/>
					</div>
				{/if}
			</li>
		{/each}
	</ul>
{/if}
