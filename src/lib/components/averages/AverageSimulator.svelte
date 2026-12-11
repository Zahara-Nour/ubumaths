<!--
	Simulateur de moyennes (`/moyennes`, phase 0 validée le 2026-12-11, journal
	`docs/archive/wip/simulateur-moyennes-progress.md`) : les notes, trois façons de calculer côte à
	côte, l'effet d'une nouvelle note, la note qu'il faut pour viser une moyenne ou gagner des
	points, et des scénarios. Les notes restent sur l'appareil (localStorage) : rien ne part au
	serveur.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { Eraser } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import AverageChart from '#lib/components/averages/AverageChart.svelte';
	import GradesEditor from '#lib/components/averages/GradesEditor.svelte';
	import {
		averageLine,
		computeAverage,
		formatGrade,
		hasCoefficients,
		parseGradeRow,
		parseNumber,
		requiredScore,
		type AverageMethod,
		type EditableRow,
		type GradeRow
	} from '#lib/averages/averages.ts';
	import {
		calculationText,
		formatDelta,
		METHODS,
		requiredText
	} from '#lib/averages/calculation-text.ts';
	import {
		cloneState,
		DEFAULT_STATE,
		MAX_FIELD_LENGTH,
		readState,
		SCENARIOS,
		STORAGE_KEY,
		type Scenario,
		type SimulatorState
	} from '#lib/averages/scenarios.ts';

	// Types

	type GoalMode = 'gain' | 'target';

	// Constantes

	const GAIN_PRESETS = ['0,5', '1', '2'];

	// Variables

	let nextId = 0;
	let rows = $state<EditableRow[]>(withIds(DEFAULT_STATE.rows));
	let nextOutOf = $state(DEFAULT_STATE.next.outOf);
	let nextCoefficient = $state(DEFAULT_STATE.next.coefficient);
	let nextScore = $state(10);
	let scenario = $state<Scenario | null>(null);
	let goalMode = $state<GoalMode>('gain');
	let gainText = $state('1');
	let targetText = $state('12');
	/** L'état gardé est relu avant d'être réécrit */
	let loaded = $state(false);

	const parsed = $derived(rows.map(parseGradeRow));
	const grades = $derived(parsed.flatMap((p) => (p.ok ? [p.grade] : [])));
	const coefficients = $derived(hasCoefficients(grades));

	const parsedNext = $derived(
		parseGradeRow({ score: '0', outOf: nextOutOf, coefficient: nextCoefficient })
	);
	const next = $derived(
		parsedNext.ok
			? { outOf: parsedNext.grade.outOf, coefficient: parsedNext.grade.coefficient }
			: null
	);
	const nextError = $derived(!parsedNext.ok && 'reason' in parsedNext ? parsedNext.reason : null);
	/** Le curseur ne dépasse jamais le barème, même quand on le réduit */
	const score = $derived(next ? Math.min(nextScore, next.outOf) : 0);
	const step = $derived(next ? sliderStep(next.outOf) : 1);

	const goal = $derived(goalValue(goalMode, goalMode === 'gain' ? gainText : targetText));

	const results = $derived(
		METHODS.map((info) => {
			const current = computeAverage(info.method, grades);
			const line = next ? averageLine(info.method, grades, next) : null;
			return {
				...info,
				current,
				calculation: calculationText(info.method, grades),
				line,
				after: line ? line.at(score) : null,
				best: line && next ? line.at(next.outOf) : null,
				required: requiredFor(info.method, current)
			};
		})
	);

	// Functions

	function withIds(list: GradeRow[]): EditableRow[] {
		return list.map((row) => ({ ...row, id: nextId++ }));
	}

	/** Un cran fin pour un petit barème, plus large pour un gros */
	function sliderStep(outOf: number): number {
		if (outOf <= 20) return 0.25;
		if (outOf <= 40) return 0.5;
		return 1;
	}

	/** Le nombre de la case « gagner » (0 < g ≤ 20) ou « atteindre » (0 ≤ t ≤ 20) ; null sinon */
	function goalValue(mode: GoalMode, text: string): number | null {
		const value = parseNumber(text);
		if (value === null || value > 20) return null;
		if (mode === 'gain' ? value <= 0 : value < 0) return null;
		return value;
	}

	function requiredFor(method: AverageMethod, current: number | null): string {
		if (!next) return '—';
		if (goal === null) {
			return goalMode === 'gain'
				? 'Écris un gain entre 0 et 20.'
				: 'Écris une moyenne entre 0 et 20.';
		}
		if (goalMode === 'gain' && current === null) {
			return grades.length === 0
				? '— (ajoute une note d’abord)'
				: '— (pas de moyenne : tous les coefficients valent 0)';
		}
		const target = goalMode === 'gain' ? (current ?? 0) + goal : goal;
		return requiredText(requiredScore(method, grades, next, target), next.outOf);
	}

	function apply(state: SimulatorState) {
		rows = withIds(state.rows);
		nextOutOf = state.next.outOf;
		nextCoefficient = state.next.coefficient;
	}

	function load(chosen: Scenario) {
		apply(cloneState(chosen.state));
		scenario = chosen;
		nextScore = Number(chosen.state.next.outOf) / 2;
	}

	/** Les notes ne sont plus celles du scénario : sa bulle « À regarder » disparaît */
	function edited() {
		scenario = null;
	}

	function addRow() {
		rows.push({ id: nextId++, score: '', outOf: '20', coefficient: '1' });
		edited();
	}

	function removeRow(id: number) {
		rows = rows.filter((row) => row.id !== id);
		edited();
	}

	/**
	 * Le curseur natif n'écrit dans `nextScore` que sous le geste de l'élève : retaper le barème
	 * (« 20 » → « 2 » en tapant « 25 ») ne fait pas oublier la note choisie (revue de la PR,
	 * le curseur de bits-ui la réécrivait en se recalant)
	 */
	function slide(event: Event & { currentTarget: HTMLInputElement }) {
		nextScore = Number(event.currentTarget.value);
	}

	/** « Effacer mes notes » : pour un ordinateur partagé (phase 0, choix 2) */
	function clearAll() {
		rows = withIds([{ score: '', outOf: '20', coefficient: '1' }]);
		nextOutOf = DEFAULT_STATE.next.outOf;
		nextCoefficient = DEFAULT_STATE.next.coefficient;
		nextScore = 10;
		scenario = null;
		try {
			localStorage.removeItem(STORAGE_KEY);
		} catch {
			// Stockage refusé (navigation privée) : rien n'était gardé
		}
	}

	function deltaClass(delta: number): string {
		if (Math.abs(delta) < 0.005) return 'text-muted-foreground';
		return delta > 0 ? 'text-success' : 'text-destructive';
	}

	onMount(() => {
		try {
			const saved = readState(localStorage.getItem(STORAGE_KEY));
			if (saved) apply(saved);
		} catch {
			// Stockage refusé : la page marche sans lui
		}
		loaded = true;
	});

	// Garde les notes sur l'appareil à chaque changement ; sans aucune note tapée, rien n'est
	// gardé (« Effacer mes notes » ne doit rien laisser derrière lui)
	$effect(() => {
		if (!loaded) return;
		const state: SimulatorState = {
			rows: rows.map(({ score, outOf, coefficient }) => ({ score, outOf, coefficient })),
			next: { outOf: nextOutOf, coefficient: nextCoefficient }
		};
		try {
			if (state.rows.every((row) => row.score.trim() === '')) {
				localStorage.removeItem(STORAGE_KEY);
			} else {
				localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
			}
		} catch {
			// Stockage plein ou refusé : tant pis, la page marche sans lui
		}
	});
</script>

<div class="flex flex-col gap-8">
	<!-- 1. Les notes -->
	<section class="flex flex-col gap-4" aria-labelledby="mes-notes">
		<div class="flex flex-wrap items-baseline justify-between gap-2">
			<h2 id="mes-notes" class="text-xl font-semibold">Mes notes</h2>
			<Button type="button" variant="ghost" size="sm" onclick={clearAll}>
				<Eraser /> Effacer mes notes
			</Button>
		</div>
		<p class="text-sm text-muted-foreground">
			Tes notes restent sur cet appareil : elles ne sont envoyées nulle part.
		</p>
		<GradesEditor bind:rows {parsed} onadd={addRow} onremove={removeRow} onedit={edited} />

		<div class="flex flex-col gap-2">
			<span id="scenarios" class="text-sm font-medium">Ou essaie un scénario :</span>
			<div class="flex flex-wrap gap-2" role="group" aria-labelledby="scenarios">
				{#each SCENARIOS as item (item.id)}
					<Button
						type="button"
						size="sm"
						variant={scenario?.id === item.id ? 'default' : 'outline'}
						aria-pressed={scenario?.id === item.id}
						onclick={() => load(item)}
					>
						{item.title}
					</Button>
				{/each}
			</div>
			{#if scenario}
				<p class="rounded-lg border border-border bg-muted/40 p-3 text-sm" aria-live="polite">
					<strong>À regarder :</strong>
					{scenario.lesson}
				</p>
			{/if}
		</div>
	</section>

	<!-- 2. Trois façons de calculer -->
	<section class="flex flex-col gap-4" aria-labelledby="trois-facons">
		<h2 id="trois-facons" class="text-xl font-semibold">Trois façons de calculer</h2>
		<div class="grid gap-4 md:grid-cols-3">
			{#each results as result (result.method)}
				<article class="flex flex-col gap-2 rounded-xl border border-border bg-card p-4">
					<h3 class="flex items-center gap-2 font-semibold">
						<span
							class="inline-block size-3 shrink-0 rounded-full"
							style:background={result.color}
							aria-hidden="true"
						></span>
						{result.letter}. {result.title}
					</h3>
					<p class="text-sm text-muted-foreground">{result.rule}</p>
					{#if result.method === 'scaled' && coefficients}
						<p class="text-sm text-muted-foreground">Ici, les coefficients ne comptent pas.</p>
					{:else if result.method === 'points' && coefficients}
						<p class="text-sm text-muted-foreground">
							Chaque note compte autant de fois que son coefficient.
						</p>
					{/if}
					<div class="text-3xl font-bold tabular-nums">
						{result.current === null ? '—' : formatGrade(result.current)}
						<span class="text-base font-normal text-muted-foreground">/ 20</span>
					</div>
					{#if result.calculation}
						<p class="text-sm break-words tabular-nums">
							{result.calculation.expression}
							<span class="whitespace-nowrap">{result.calculation.result}</span>
						</p>
					{:else}
						<p class="text-sm text-muted-foreground">
							{grades.length === 0
								? 'Ajoute une note pour commencer.'
								: 'Pas de moyenne : tous les coefficients valent 0.'}
						</p>
					{/if}
				</article>
			{/each}
		</div>
	</section>

	<!-- 3. La prochaine note -->
	<section class="flex flex-col gap-4" aria-labelledby="prochaine-note">
		<h2 id="prochaine-note" class="text-xl font-semibold">Et avec une nouvelle note ?</h2>
		<div class="flex flex-wrap items-center gap-2">
			<span class="text-sm">Prochaine note sur</span>
			<Input
				bind:value={nextOutOf}
				oninput={edited}
				inputmode="decimal"
				maxlength={MAX_FIELD_LENGTH}
				class="w-20 text-center"
				aria-label="Barème de la prochaine note"
				aria-describedby={nextError ? 'prochaine-erreur' : undefined}
				aria-invalid={!parsedNext.ok && 'field' in parsedNext && parsedNext.field === 'outOf'}
			/>
			<span class="text-sm">coef.</span>
			<Input
				bind:value={nextCoefficient}
				oninput={edited}
				inputmode="decimal"
				maxlength={MAX_FIELD_LENGTH}
				class="w-16 text-center"
				aria-label="Coefficient de la prochaine note"
				aria-describedby={nextError ? 'prochaine-erreur' : undefined}
				aria-invalid={!parsedNext.ok && 'field' in parsedNext && parsedNext.field === 'coefficient'}
			/>
		</div>

		{#if next}
			<div class="flex max-w-xl items-center gap-4">
				<input
					type="range"
					min="0"
					max={next.outOf}
					{step}
					value={score}
					oninput={slide}
					class="h-2 flex-1 cursor-pointer accent-[var(--color-primary)]"
					aria-label="Prochaine note"
					aria-valuetext="{formatGrade(score)} sur {formatGrade(next.outOf)}"
				/>
				<span class="w-24 text-right text-lg font-semibold tabular-nums">
					{formatGrade(score)} / {formatGrade(next.outOf)}
				</span>
			</div>

			<ul class="grid gap-2 md:grid-cols-3">
				{#each results as result (result.method)}
					<li class="flex items-center gap-2 text-sm tabular-nums">
						<span
							class="inline-block size-2.5 shrink-0 rounded-full"
							style:background={result.color}
							aria-hidden="true"
						></span>
						<span class="font-medium">{result.letter} :</span>
						{#if result.after === null}
							—
						{:else}
							{result.current === null ? '—' : formatGrade(result.current)} → {formatGrade(
								result.after
							)}
							{#if result.current !== null}
								<span class={deltaClass(result.after - result.current)}>
									({formatDelta(result.after - result.current)})
								</span>
							{/if}
						{/if}
					</li>
				{/each}
			</ul>

			<AverageChart
				lines={results.map((r) => ({
					letter: r.letter,
					color: r.color,
					dashed: r.dashed,
					line: r.line
				}))}
				outOf={next.outOf}
				{score}
			/>
		{:else}
			<p id="prochaine-erreur" class="text-sm text-destructive">{nextError}</p>
		{/if}
	</section>

	<!-- 4. La note qu'il faut -->
	<section class="flex flex-col gap-4" aria-labelledby="quelle-note">
		<h2 id="quelle-note" class="text-xl font-semibold">Quelle note me faut-il ?</h2>
		<div class="flex flex-wrap gap-2" role="group" aria-label="Ce que je veux">
			<Button
				type="button"
				size="sm"
				variant={goalMode === 'gain' ? 'default' : 'outline'}
				aria-pressed={goalMode === 'gain'}
				onclick={() => (goalMode = 'gain')}
			>
				Gagner des points
			</Button>
			<Button
				type="button"
				size="sm"
				variant={goalMode === 'target' ? 'default' : 'outline'}
				aria-pressed={goalMode === 'target'}
				onclick={() => (goalMode = 'target')}
			>
				Atteindre une moyenne
			</Button>
		</div>

		{#if goalMode === 'gain'}
			<div class="flex flex-wrap items-center gap-2">
				<span class="text-sm">Je veux gagner</span>
				{#each GAIN_PRESETS as preset (preset)}
					<Button
						type="button"
						size="sm"
						variant={gainText === preset ? 'default' : 'outline'}
						aria-pressed={gainText === preset}
						onclick={() => (gainText = preset)}
					>
						+{preset}
					</Button>
				{/each}
				<span class="text-sm">ou +</span>
				<Input
					bind:value={gainText}
					inputmode="decimal"
					maxlength={MAX_FIELD_LENGTH}
					class="w-20 text-center"
					aria-label="Points de moyenne à gagner"
					aria-invalid={goal === null}
				/>
				<span class="text-sm">point(s) de moyenne</span>
			</div>
		{:else}
			<div class="flex flex-wrap items-center gap-2">
				<span class="text-sm">Je veux</span>
				<Input
					bind:value={targetText}
					inputmode="decimal"
					maxlength={MAX_FIELD_LENGTH}
					class="w-20 text-center"
					aria-label="Moyenne visée"
					aria-invalid={goal === null}
				/>
				<span class="text-sm">de moyenne</span>
			</div>
		{/if}

		{#if next}
			<p class="text-sm text-muted-foreground">
				Avec une prochaine note sur {formatGrade(next.outOf)}, de coefficient {formatGrade(
					next.coefficient
				)} :
			</p>
			<ul class="grid gap-3 md:grid-cols-3" aria-live="polite">
				{#each results as result (result.method)}
					<li class="flex flex-col gap-1 rounded-xl border border-border bg-card p-4 text-sm">
						<span class="flex items-center gap-2 font-medium">
							<span
								class="inline-block size-2.5 shrink-0 rounded-full"
								style:background={result.color}
								aria-hidden="true"
							></span>
							{result.letter}. {result.title}
						</span>
						<span class="text-base font-semibold tabular-nums">{result.required}</span>
						{#if result.best !== null}
							<span class="text-muted-foreground tabular-nums">
								Au mieux : {formatGrade(result.best)}
								{#if result.current !== null}({formatDelta(result.best - result.current)}){/if}
								<span class="whitespace-nowrap"
									>avec {formatGrade(next.outOf)} / {formatGrade(next.outOf)}</span
								>
							</span>
						{/if}
					</li>
				{/each}
			</ul>
		{/if}
	</section>
</div>
