<!--
	Simulateur de moyennes : la saisie des notes, une ligne par note (note / barème × coefficient).
	Une ligne fausse passe en rouge avec sa raison et ne compte pas (phase 0, cas limites).
-->
<script lang="ts">
	import { Plus, X } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import type { EditableRow, GradeField, ParsedRow } from '#lib/averages/averages.ts';
	import { MAX_FIELD_LENGTH, MAX_ROWS } from '#lib/averages/scenarios.ts';

	interface Props {
		rows: EditableRow[];
		parsed: ParsedRow[];
		onadd: () => void;
		onremove: (id: number) => void;
		/** Une case a changé */
		onedit: () => void;
	}

	let { rows = $bindable(), parsed, onadd, onremove, onedit }: Props = $props();

	// Functions

	function invalidField(index: number): GradeField | null {
		const result = parsed[index];
		return result && !result.ok && 'field' in result ? result.field : null;
	}

	function reasonOf(index: number): string | null {
		const result = parsed[index];
		return result && !result.ok && 'reason' in result ? result.reason : null;
	}
</script>

<ol class="flex flex-col gap-3">
	{#each rows as row, index (row.id)}
		{@const field = invalidField(index)}
		{@const reason = reasonOf(index)}
		<li class="flex flex-col gap-1">
			<div class="flex items-center gap-2">
				<span class="w-14 shrink-0 text-sm text-muted-foreground">Note {index + 1}</span>
				<Input
					bind:value={row.score}
					oninput={onedit}
					inputmode="decimal"
					maxlength={MAX_FIELD_LENGTH}
					class="w-20 text-center"
					placeholder="12"
					aria-label="Note {index + 1}"
					aria-invalid={field === 'score'}
					aria-describedby={reason ? `note-erreur-${row.id}` : undefined}
				/>
				<span aria-hidden="true" class="text-muted-foreground">/</span>
				<Input
					bind:value={row.outOf}
					oninput={onedit}
					inputmode="decimal"
					maxlength={MAX_FIELD_LENGTH}
					class="w-20 text-center"
					aria-label="Barème de la note {index + 1}"
					aria-invalid={field === 'outOf'}
					aria-describedby={reason ? `note-erreur-${row.id}` : undefined}
				/>
				<span class="text-sm text-muted-foreground">coef.</span>
				<Input
					bind:value={row.coefficient}
					oninput={onedit}
					inputmode="decimal"
					maxlength={MAX_FIELD_LENGTH}
					class="w-16 text-center"
					aria-label="Coefficient de la note {index + 1}"
					aria-invalid={field === 'coefficient'}
					aria-describedby={reason ? `note-erreur-${row.id}` : undefined}
				/>
				<Button
					type="button"
					variant="ghost"
					size="icon-sm"
					aria-label="Retirer la note {index + 1}"
					onclick={() => onremove(row.id)}
				>
					<X />
				</Button>
			</div>
			{#if reason}
				<p id="note-erreur-{row.id}" class="ml-16 text-sm text-destructive">
					{reason} Cette note ne compte pas.
				</p>
			{/if}
		</li>
	{/each}
</ol>

<Button
	type="button"
	variant="outline"
	size="sm"
	class="self-start"
	disabled={rows.length >= MAX_ROWS}
	onclick={onadd}
>
	<Plus /> Ajouter une note
</Button>
