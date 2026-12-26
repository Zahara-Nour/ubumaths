<!--
	SaveSeriesDialog — enregistrer le panier comme série (C18, prof et admin).

	Titre (1 à 200 caractères), niveau, description facultative, et pour un
	chapitre le type de série, la notion, le nom du groupe et la partie
	(facultatifs ; le titre est alors proposé). Les modèles viennent du panier ; le serveur les valide (POST /api/series).
-->
<script lang="ts">
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import SeriesPlacementFields from '#lib/components/series/SeriesPlacementFields.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatGradeShort, getGradeSelectItems, isValidGradeCode } from '#lib/utils/grades.ts';
	import type { SeriesItem } from '#lib/validation/series.ts';
	import { suggestSeriesTitle, type SeriesType } from '#lib/validation/series-type.ts';
	import type { TreeNode } from '#lib/questions/classification-tree.ts';

	interface Props {
		open: boolean;
		items: SeriesItem[];
		/** Arbre des notions ; vide, les deux choix pour un chapitre ne s'affichent pas */
		nodes?: TreeNode[];
		/** Noms de groupe et de partie déjà utilisés par le prof */
		placementNames?: { groupNames: string[]; partNames: string[] };
		onSaved?: (seriesId: string) => void;
	}

	let {
		open = $bindable(),
		items,
		nodes = [],
		placementNames = { groupNames: [], partNames: [] },
		onSaved
	}: Props = $props();

	const gradeItems = getGradeSelectItems();

	let title = $state('');
	let grade = $state('6');
	let description = $state('');
	let notionNodeId = $state<string | null>(null);
	let seriesType = $state<SeriesType | null>(null);
	let groupName = $state('');
	let partName = $state('');
	/** Dernier titre proposé : tant que le titre n'a pas été retouché, il suit les choix */
	let lastSuggestion = $state<string | null>(null);
	let isSaving = $state(false);
	let errorMessage = $state<string | null>(null);

	let trimmedTitle = $derived(title.trim());
	let canSave = $derived(
		trimmedTitle.length > 0 && trimmedTitle.length <= 200 && !!grade && !isSaving
	);

	/** Notion (niveau notion) qui contient le nœud choisi : lui-même, ou sa parente. */
	function notionPartOf(node: TreeNode | undefined): TreeNode | undefined {
		if (node?.kind === 'notion') return node;
		if (node?.kind === 'subnotion') return nodes.find((n) => n.id === node.parent_id);
		return undefined;
	}

	/**
	 * Propose le titre (niveau · groupe · type ; bilan : niveau · partie · Bilan)
	 * sans écraser un titre écrit à la main.
	 */
	function refreshSuggestedTitle() {
		const notion = notionNodeId ? nodes.find((node) => node.id === notionNodeId) : undefined;
		const gradeLabel = isValidGradeCode(grade) ? formatGradeShort(grade) : grade;
		const suggestion = suggestSeriesTitle(gradeLabel, {
			groupName,
			partName,
			notionName: notion?.name ?? null,
			notionPartName: notionPartOf(notion)?.name ?? null,
			type: seriesType
		});
		if (title.trim() === '' || title === lastSuggestion) {
			title = suggestion ?? '';
		}
		lastSuggestion = suggestion;
	}

	async function handleSave() {
		if (!canSave) return;
		isSaving = true;
		errorMessage = null;
		try {
			const response = await fetch('/api/series', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					title: trimmedTitle,
					grade,
					description: description.trim() || null,
					items,
					notion_node_id: notionNodeId,
					series_type: seriesType,
					group_name: groupName.trim() || null,
					part_name: partName.trim() || null
				})
			});
			const body: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				errorMessage =
					body && typeof body === 'object' && 'error' in body && typeof body.error === 'string'
						? body.error
						: "La série n'a pas pu être enregistrée";
				return;
			}
			const seriesId =
				body &&
				typeof body === 'object' &&
				'series' in body &&
				body.series &&
				typeof body.series === 'object' &&
				'id' in body.series &&
				typeof body.series.id === 'string'
					? body.series.id
					: null;
			toaster.success('Série enregistrée');
			open = false;
			title = '';
			description = '';
			notionNodeId = null;
			seriesType = null;
			groupName = '';
			partName = '';
			lastSuggestion = null;
			if (seriesId) onSaved?.(seriesId);
		} catch {
			errorMessage = "La série n'a pas pu être enregistrée";
		} finally {
			isSaving = false;
		}
	}
</script>

<Dialog.Root bind:open>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Enregistrer comme série</Dialog.Title>
			<Dialog.Description>
				La série garde les {items.length} modèle{items.length > 1 ? 's' : ''} de « Ma série ». Tu pourras
				ensuite en faire un contrôle.
			</Dialog.Description>
		</Dialog.Header>

		<form
			class="space-y-4"
			onsubmit={(e) => {
				e.preventDefault();
				handleSave();
			}}
		>
			<div class="space-y-2">
				<Label for="series-title">Titre</Label>
				<Input id="series-title" bind:value={title} maxlength={200} required />
			</div>
			<div class="space-y-2">
				<Label for="series-grade">Niveau</Label>
				<MySelect
					type="single"
					bind:value={() => grade, (v) => ((grade = v), refreshSuggestedTitle())}
					items={gradeItems}
					placeholder="Choisir un niveau"
					triggerClass="h-10 w-full rounded-md border border-input bg-background px-3 text-sm inline-flex items-center justify-between"
				/>
			</div>
			<div class="space-y-2">
				<Label for="series-description">Description (facultative)</Label>
				<Textarea id="series-description" bind:value={description} rows={3} maxlength={2000} />
			</div>
			{#if nodes.length > 0}
				<SeriesPlacementFields
					{nodes}
					bind:notionNodeId={
						() => notionNodeId, (v) => ((notionNodeId = v), refreshSuggestedTitle())
					}
					bind:seriesType={() => seriesType, (v) => ((seriesType = v), refreshSuggestedTitle())}
					bind:groupName={() => groupName, (v) => ((groupName = v), refreshSuggestedTitle())}
					bind:partName={() => partName, (v) => ((partName = v), refreshSuggestedTitle())}
					groupNames={placementNames.groupNames}
					partNames={placementNames.partNames}
				/>
			{/if}

			{#if errorMessage}
				<p class="text-sm text-destructive" role="alert">{errorMessage}</p>
			{/if}

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (open = false)}>Annuler</Button>
				<Button type="submit" disabled={!canSave}>
					{isSaving ? 'Enregistrement…' : 'Enregistrer'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>
