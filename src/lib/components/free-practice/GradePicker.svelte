<!--
	GradePicker — choix du niveau (travail libre)
	=============================================
	Les niveaux qui ont des modèles publiés, rangés école / collège / lycée.
	Le visiteur (ou l'élève sans niveau) le choisit une fois ; la page s'en
	souvient dans le navigateur.
-->
<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { GRADES, HIGH_GRADES, MIDDLE_GRADES, PRIMARY_GRADES } from '#lib/types/grades.ts';
	import type { GradeCode } from '#lib/types/grades.ts';

	interface Props {
		/** Niveaux qui ont des modèles publiés */
		available: readonly GradeCode[];
		current: GradeCode | null;
		onselect: (grade: GradeCode) => void;
	}

	let { available, current, onselect }: Props = $props();

	const GROUPS: { label: string; grades: GradeCode[] }[] = [
		{ label: 'École', grades: PRIMARY_GRADES },
		{ label: 'Collège', grades: MIDDLE_GRADES },
		{ label: 'Lycée', grades: HIGH_GRADES }
	];

	let groups = $derived(
		GROUPS.map((group) => ({
			label: group.label,
			grades: group.grades.filter((g) => available.includes(g))
		})).filter((group) => group.grades.length > 0)
	);
</script>

<div class="space-y-4">
	{#each groups as group (group.label)}
		<div role="group" aria-label={group.label}>
			<p class="mb-2 text-sm font-medium text-muted-foreground">{group.label}</p>
			<div class="flex flex-wrap gap-2">
				{#each group.grades as grade (grade)}
					<Button
						variant={current === grade ? 'default' : 'outline'}
						aria-pressed={current === grade}
						class="min-h-11 rounded-full"
						onclick={() => onselect(grade)}>{GRADES[grade].displayName}</Button
					>
				{/each}
			</div>
		</div>
	{/each}
</div>
