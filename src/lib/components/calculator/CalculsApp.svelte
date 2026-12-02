<!--
	L'application Calculs de la calculatrice (K1 du chantier calculatrice)
	=====================================================================

	L'historique au-dessus, la saisie en bas : le champ « Écriture mathématique »
	de l'Atelier (décision 24), borné par le préréglage (décisions 13 et 22). La
	réponse vient du registre (`calculs.ts`), habillée exacte et approchée
	(décision 14). Toucher une ligne la remet dans la saisie (décision 21) ;
	↑ ↓ rappellent les lignes tapées.
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { convertLatexToMarkup } from 'mathlive';
	import { tick } from 'svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import NaturalField from '#lib/components/atelier/NaturalField.svelte';
	import { isSafeLatex } from '#lib/atelier/safe-latex.ts';
	import { runCalculsLine, type CalculsEngine } from '#lib/calculator/calculs.ts';
	import type { CalculsLine } from '#lib/calculator/storage.ts';
	import type { Preset } from '#lib/calculator/presets.ts';
	import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

	// Types
	interface Props {
		engine: CalculsEngine;
		preset: Preset;
		angleUnit: AngleUnit;
		lines: readonly CalculsLine[];
		ans: string | null;
		/** Une ligne validée, et `Ans` après elle */
		online: (line: CalculsLine, ans: string | null) => void;
		onclear: () => void;
		onangleunit: (unit: AngleUnit) => void;
	}

	let { engine, preset, angleUnit, lines, ans, online, onclear, onangleunit }: Props = $props();

	// Variables
	let latex = $state('');
	let historyElement = $state<HTMLOListElement>();

	const words = $derived(engine.presetWords[preset]);

	// Fonctions
	function markup(source: string): string | null {
		if (source === '' || !isSafeLatex(source)) return null;
		try {
			return convertLatexToMarkup(source, { defaultMode: 'inline-math' });
		} catch {
			return null;
		}
	}

	function handleSubmit(typed: string): boolean {
		const outcome = runCalculsLine(typed, { engine, preset, angleUnit, ans });
		if (outcome.kind === 'answer') {
			const { ans: nextAns, ...shown } = outcome;
			online({ input: typed, outcome: shown }, nextAns);
		} else {
			online({ input: typed, outcome }, ans);
		}
		// Q11 : après un refus, la ligne reste dans le champ, à corriger
		return outcome.kind !== 'refusal';
	}

	/** « Reprendre le calcul » : la ligne revient dans la saisie. */
	function resume(line: CalculsLine) {
		latex = line.input;
		document.querySelector<HTMLElement>('.calculatrice-saisie math-field')?.focus();
	}

	// La dernière ligne reste visible ; lue par la DERNIÈRE ligne, pas la longueur,
	// qui ne bouge plus une fois les 100 lignes atteintes (revue de K1)
	$effect(() => {
		void lines.at(-1);
		tick().then(() => {
			historyElement?.lastElementChild?.scrollIntoView({ block: 'nearest' });
		});
	});
</script>

{#snippet math(source: string)}
	{@const html = markup(source)}
	{#if html}
		<!-- eslint-disable-next-line svelte/no-at-html-tags -- liste blanche `isSafeLatex` -->
		{@html html}
	{:else}
		<span class="font-mono text-sm">{source}</span>
	{/if}
{/snippet}

<div class="flex min-h-0 flex-1 flex-col">
	{#if lines.length === 0}
		<p class="flex-1 px-1 py-6 text-center text-muted-foreground">
			Tape un calcul, puis Entrée. <span class="whitespace-nowrap"
				>« aide » pour en savoir plus.</span
			>
		</p>
	{:else}
		<ol
			bind:this={historyElement}
			class="min-h-0 flex-1 space-y-1 overflow-y-auto py-2"
			aria-label="Historique des calculs"
		>
			{#each lines as line, index (index)}
				<li>
					<button
						type="button"
						class="w-full rounded-lg px-2 py-1.5 text-left hover:bg-muted focus-visible:outline-2 focus-visible:outline-ring"
						title="Reprendre le calcul"
						onclick={() => resume(line)}
					>
						<span class="sr-only">Reprendre le calcul : </span>
						<span class="block text-lg">{@render math(line.input)}</span>
						{#if line.outcome.kind === 'answer'}
							{@const { exact, relation, approx, text, note } = line.outcome}
							<span class="block text-right text-lg font-semibold">
								{#if text !== undefined}
									<span class="font-mono text-base font-normal whitespace-pre-wrap">{text}</span>
								{:else}
									{#if exact !== undefined}{@render math(exact)}{/if}
									{#if approx !== undefined}
										<span class="font-normal text-muted-foreground">
											{exact === undefined && relation === '=' ? '' : relation}
											{@render math(approx)}</span
										>
									{/if}
								{/if}
							</span>
							{#if note !== undefined}
								<span class="block text-right text-sm text-muted-foreground">{note}</span>
							{/if}
						{:else if line.outcome.kind === 'refusal'}
							<span class="block text-right text-sm text-destructive">{line.outcome.message}</span>
						{:else}
							<span class="block space-y-0.5 text-sm text-muted-foreground">
								{#each line.outcome.lines as helpLine, helpIndex (helpIndex)}
									<span class="block">{helpLine}</span>
								{/each}
							</span>
						{/if}
					</button>
				</li>
			{/each}
		</ol>
	{/if}

	<div class="calculatrice-saisie space-y-1 border-t border-border pt-2">
		<div class="flex items-center justify-between gap-2">
			{#if preset === 'lycee'}
				<Button
					variant="outline"
					size="sm"
					class="h-7 px-2 font-mono text-xs"
					aria-label={angleUnit === 'rad'
						? 'Angles en radians : passer en degrés'
						: 'Angles en degrés : passer en radians'}
					onclick={() => onangleunit(angleUnit === 'rad' ? 'deg' : 'rad')}
				>
					{angleUnit === 'rad' ? 'RAD' : 'DEG'}
				</Button>
			{:else}
				<span></span>
			{/if}
			{#if lines.length > 0}
				<Button variant="ghost" size="sm" class="h-7 text-xs" onclick={onclear}>Tout effacer</Button
				>
			{/if}
		</div>
		<NaturalField
			{words}
			history={() => lines.map((line) => line.input)}
			bind:latex
			onsubmit={handleSubmit}
			label="Saisie de la calculatrice"
			focusOnMount
		/>
	</div>
</div>
