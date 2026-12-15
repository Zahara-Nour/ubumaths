<!--
	Champs de rangement d'une construction dans la bibliothèque (`/constructions`) :
	niveau, groupe des manières, rang. Saisis par le prof dans l'éditeur
	(chantier constructions-bibliotheque, 2026-12-09).
-->

<script lang="ts">
	import MySelect from '#lib/components/MySelect.svelte';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { GRADE_LABELS, LIBRARY_GRADES } from './library.ts';

	// ===== Types =====

	interface Props {
		/** Code de niveau, ou '' pour « hors programme ». */
		grade: string;
		groupLabel: string;
		/** Rang saisi ; null (ou undefined) quand le champ est vide. */
		rank: number | null | undefined;
	}

	// ===== Constantes =====

	const NO_GRADE = 'aucun';

	const GRADE_ITEMS = [
		{ value: NO_GRADE, label: 'Hors programme (pour aller plus loin)' },
		...LIBRARY_GRADES.map((g) => ({ value: g, label: GRADE_LABELS[g] }))
	];

	// ===== Variables =====

	let { grade = $bindable(), groupLabel = $bindable(), rank = $bindable() }: Props = $props();

	let gradeValue = $derived(grade === '' ? NO_GRADE : grade);

	// ===== Functions =====

	function handleGradeChange(value: string) {
		grade = value === NO_GRADE ? '' : value;
	}
</script>

<div class="mb-6 grid gap-4 sm:grid-cols-3">
	<div>
		<Label for="grade">Niveau</Label>
		<div class="mt-1">
			<MySelect
				id="grade"
				type="single"
				value={gradeValue}
				items={GRADE_ITEMS}
				onValueChange={handleGradeChange}
				triggerAriaLabel="Niveau"
			/>
		</div>
	</div>
	<div>
		<Label for="group-label">Groupe des manières (optionnel)</Label>
		<Input
			id="group-label"
			bind:value={groupLabel}
			maxlength={80}
			placeholder="Médiatrice"
			class="mt-1"
		/>
	</div>
	<div>
		<Label for="rank">Rang (simple → complexe)</Label>
		<Input
			id="rank"
			type="number"
			min={0}
			max={100000}
			step={1}
			bind:value={rank}
			placeholder="120"
			class="mt-1"
		/>
	</div>
</div>
