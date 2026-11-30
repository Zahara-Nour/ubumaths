<!--
	BranchWheel — roue des branches du niveau (travail libre)
	=========================================================
	Une part par branche, dans l'ordre de l'arbre ; un toucher (ou Entrée,
	Espace au clavier) ouvre le nuage des notions de la branche. Au centre :
	le niveau et le nombre de notions.
-->
<script lang="ts">
	import { wheelSlices, wrapLabel } from './layout.ts';

	interface WheelBranch {
		id: string;
		name: string;
		color: string;
		notionCount: number;
	}

	interface Props {
		branches: WheelBranch[];
		gradeLabel: string;
		onselect: (branchId: string) => void;
	}

	let { branches, gradeLabel, onselect }: Props = $props();

	const SIZE = 360;
	const INNER = 70;
	const OUTER = 176;

	let slices = $derived(wheelSlices(branches.length, SIZE, INNER, OUTER));
	let notionTotal = $derived(branches.reduce((sum, b) => sum + b.notionCount, 0));

	function labelLines(name: string, rotated: boolean): string[] {
		// À plat, la part est large ; le long du rayon, la ligne suit la couronne
		return wrapLabel(name, rotated ? 13 : 11);
	}

	function handleKeydown(event: KeyboardEvent, branchId: string) {
		if (event.key === 'Enter' || event.key === ' ') {
			event.preventDefault();
			onselect(branchId);
		}
	}
</script>

<svg
	viewBox="0 0 {SIZE} {SIZE}"
	class="mx-auto block w-full max-w-[26rem]"
	role="group"
	aria-label="Branches du programme"
>
	{#each branches as branch, i (branch.id)}
		{@const slice = slices[i]}
		{@const lines = labelLines(branch.name, slice.labelRotation !== 0)}
		<g
			class="wheel-slice cursor-pointer outline-none"
			role="button"
			tabindex="0"
			aria-label="{branch.name}, {branch.notionCount} notion{branch.notionCount > 1 ? 's' : ''}"
			onclick={() => onselect(branch.id)}
			onkeydown={(event) => handleKeydown(event, branch.id)}
		>
			<path
				d={slice.path}
				fill={branch.color}
				fill-opacity="0.3"
				stroke={branch.color}
				stroke-width="1.5"
			/>
			<text
				x={slice.labelX}
				y={slice.labelY}
				transform="rotate({slice.labelRotation} {slice.labelX} {slice.labelY})"
				text-anchor="middle"
				class="fill-foreground text-[12.5px] font-semibold"
			>
				{#each lines as line, k (k)}
					<tspan x={slice.labelX} dy={k === 0 ? `${0.35 - (lines.length - 1) * 0.6}em` : '1.2em'}
						>{line}</tspan
					>
				{/each}
			</text>
		</g>
	{/each}
	<text
		x={SIZE / 2}
		y={SIZE / 2 - 4}
		text-anchor="middle"
		class="fill-foreground text-[17px] font-semibold">{gradeLabel}</text
	>
	<text
		x={SIZE / 2}
		y={SIZE / 2 + 16}
		text-anchor="middle"
		class="fill-muted-foreground text-[12px]">{notionTotal} notion{notionTotal > 1 ? 's' : ''}</text
	>
</svg>

<style>
	.wheel-slice:hover path {
		fill-opacity: 0.5;
	}
	.wheel-slice:focus-visible path {
		stroke: var(--color-ring);
		stroke-width: 3;
	}
</style>
