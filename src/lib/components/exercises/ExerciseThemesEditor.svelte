<script lang="ts">
	/**
	 * Thèmes d'un exercice (ADR 0058, PR 2)
	 * =====================================
	 *
	 * Un thème dit de quoi parle l'exercice. Ses notions PROPOSENT des thèmes
	 * (correspondance thème ↔ nœud), du plus fréquent au moins fréquent ; la liste
	 * entière reste choisissable. Sans thème enregistré, tous les proposés arrivent
	 * cochés (David, 2026-12-21) : le prof décoche ce qui n'est qu'un outil, puis
	 * enregistre. Un thème choisi qu'aucune notion ne propose est signalé, pas
	 * refusé.
	 *
	 * La page relit ses données après un enregistrement (`refreshAll`) ; le parent
	 * recrée ce composant quand les thèmes enregistrés ou proposés changent.
	 */
	import { TriangleAlert } from '@lucide/svelte';
	import { refreshAll } from '$app/navigation';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { lore } from '#lib/config/lore.ts';
	import {
		initialThemeSelection,
		unmatchedThemeIds,
		type ExerciseTheme,
		type ExerciseThemeGroup,
		type ThemeProposal
	} from '#lib/exercises/themes.ts';

	// ============================================================================
	// Props
	// ============================================================================

	interface Props {
		exerciseId: string;
		groups: ExerciseThemeGroup[];
		/** Thèmes de la liste, archivés compris */
		themes: ExerciseTheme[];
		/** Thèmes enregistrés de l'exercice */
		savedIds: string[];
		/** Thèmes proposés par ses notions, le plus fréquent d'abord */
		proposals: ThemeProposal[];
		/** Thèmes cochés, à chaque geste (avant enregistrement) */
		onselectionchange?: (ids: string[]) => void;
	}

	let { exerciseId, groups, themes, savedIds, proposals, onselectionchange }: Props = $props();

	// ============================================================================
	// État
	// ============================================================================

	// Recréé par le parent quand les données changent : la lecture initiale suffit.
	// svelte-ignore state_referenced_locally
	const initial = initialThemeSelection(savedIds, proposals);
	let selected = $state<string[]>(initial.selected);
	let busy = $state(false);

	const themesById = $derived(new Map(themes.map((t) => [t.id, t])));
	const proposedIds = $derived(new Set(proposals.map((p) => p.theme_id)));
	const unmatched = $derived(new Set(unmatchedThemeIds(selected, proposals)));
	const dirty = $derived(
		selected.length !== savedIds.length || selected.some((id) => !savedIds.includes(id))
	);
	/** Thèmes choisis hors des propositions (pour les voir sans déplier la liste). */
	const otherSelected = $derived(selected.filter((id) => !proposedIds.has(id)));

	// ============================================================================
	// Fonctions
	// ============================================================================

	function themeName(id: string): string {
		return themesById.get(id)?.name ?? 'Thème inconnu';
	}

	/** Un thème archivé n'apparaît que s'il est déjà choisi (pour pouvoir le retirer). */
	function themesOf(groupId: string): ExerciseTheme[] {
		return themes.filter((t) => t.group_id === groupId && (!t.archived || selected.includes(t.id)));
	}

	function toggle(id: string, checked: boolean) {
		selected = checked
			? selected.includes(id)
				? selected
				: [...selected, id]
			: selected.filter((s) => s !== id);
		onselectionchange?.($state.snapshot(selected));
	}

	function nodesLabel(count: number): string {
		return count === 1 ? '1 notion' : `${count} notions`;
	}

	/** Message `{ error }` d'une réponse d'erreur de l'API, s'il y en a un. */
	function errorOf(body: unknown): string | null {
		if (typeof body !== 'object' || body === null || !('error' in body)) return null;
		return typeof body.error === 'string' ? body.error : null;
	}

	async function save() {
		busy = true;
		try {
			const res = await fetch(`/api/exercises/${exerciseId}/themes`, {
				method: 'PUT',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ theme_ids: selected })
			});
			if (!res.ok) {
				const body: unknown = await res.json().catch(() => null);
				toaster.error(errorOf(body) ?? 'Les thèmes n’ont pas pu être enregistrés');
				// Une partie a pu être écrite (retraits faits, ajout en échec) : la page
				// relue montre ce qui est réellement enregistré.
				if (res.status >= 500) await refreshAll();
				return;
			}
			toaster.success('Thèmes enregistrés');
			await refreshAll();
		} catch {
			toaster.error('Erreur réseau');
		} finally {
			busy = false;
		}
	}
</script>

{#snippet themeBox(id: string, extra?: string)}
	<div class="flex flex-wrap items-center gap-x-2 gap-y-1">
		<MyCheckbox
			checked={selected.includes(id)}
			onchange={(checked) => toggle(id, checked)}
			disabled={busy}
			label={themeName(id)}
		/>
		{#if extra}
			<span class="text-xs text-muted-foreground">{extra}</span>
		{/if}
		{#if unmatched.has(id)}
			<span class="flex items-center gap-1 text-xs text-amber-700 dark:text-amber-400">
				<TriangleAlert class="h-3 w-3" aria-hidden="true" />
				aucune de ses notions ne renvoie à ce thème
			</span>
		{/if}
	</div>
{/snippet}

<div class="space-y-4">
	{#if initial.fromProposals}
		<p class="text-sm text-muted-foreground" data-testid="themes-proposes-non-enregistres">
			Thèmes proposés d’après ses notions, pas encore enregistrés : décoche ce qui n’est qu’un
			outil, puis enregistre.
		</p>
	{/if}

	{#if proposals.length > 0}
		<section class="space-y-2" aria-labelledby="themes-proposes">
			<h3 id="themes-proposes" class="text-sm font-medium">Proposés d’après ses notions</h3>
			<div class="space-y-1.5">
				{#each proposals as proposal (proposal.theme_id)}
					{@render themeBox(proposal.theme_id, nodesLabel(proposal.count))}
				{/each}
			</div>
		</section>
	{:else}
		<p class="text-sm text-muted-foreground">
			Aucune proposition : range cette {lore.learning.exercise} sur ses notions pour en recevoir, ou choisis
			dans la liste.
		</p>
	{/if}

	{#if otherSelected.length > 0}
		<section class="space-y-2" aria-labelledby="themes-autres">
			<h3 id="themes-autres" class="text-sm font-medium">Autres thèmes choisis</h3>
			<div class="space-y-1.5">
				{#each otherSelected as id (id)}
					{@render themeBox(id)}
				{/each}
			</div>
		</section>
	{/if}

	<details class="rounded-md border p-3">
		<summary class="cursor-pointer text-sm font-medium">Tous les thèmes</summary>
		<div class="mt-3 grid gap-4 sm:grid-cols-2">
			{#each groups as group (group.id)}
				<div class="space-y-1.5">
					<h4 class="text-xs font-semibold tracking-wide text-muted-foreground uppercase">
						{group.name}
					</h4>
					{#each themesOf(group.id) as theme (theme.id)}
						<MyCheckbox
							checked={selected.includes(theme.id)}
							onchange={(checked) => toggle(theme.id, checked)}
							disabled={busy}
							label={theme.archived ? `${theme.name} (archivé)` : theme.name}
						/>
					{/each}
				</div>
			{/each}
		</div>
	</details>

	<div class="flex items-center gap-3">
		<Button onclick={save} disabled={busy || !dirty}>Enregistrer les thèmes</Button>
		<span class="text-xs text-muted-foreground" aria-live="polite">
			{dirty && !initial.fromProposals ? 'Modifications non enregistrées' : ''}
		</span>
	</div>
</div>
