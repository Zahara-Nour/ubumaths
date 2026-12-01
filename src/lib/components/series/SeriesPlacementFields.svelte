<!--
	SeriesPlacementFields — notion et type d'une série (chantier `bilan-chapitre`).

	Deux choix facultatifs : la notion (ou sous-notion) de l'arbre, et le type de
	série (Cours, Méthodes…). Ils rangent la série dans le bloc « Je vérifie que
	j'ai compris » d'un chapitre ; laissés vides, la série marche comme avant.
-->
<script lang="ts">
	import MySelect from '#lib/components/MySelect.svelte';
	import ClassificationNodePicker from '#lib/components/questions/ClassificationNodePicker.svelte';
	import type { TreeNode } from '#lib/questions/classification-tree.ts';
	import {
		SERIES_TYPES,
		SERIES_TYPE_LABELS,
		toSeriesType,
		type SeriesType
	} from '#lib/validation/series-type.ts';

	// Types
	interface Props {
		/** Nœuds non archivés de l'arbre des notions */
		nodes: TreeNode[];
		notionNodeId?: string | null;
		seriesType?: SeriesType | null;
		disabled?: boolean;
	}

	// Constantes
	/** Valeur de l'option « aucun » (MySelect n'accepte pas `null`) */
	const NONE = '';

	const typeItems = [
		{ value: NONE, label: 'Aucun type' },
		...SERIES_TYPES.map((type) => ({ value: type, label: SERIES_TYPE_LABELS[type] }))
	];

	// Variables
	let {
		nodes,
		notionNodeId = $bindable(null),
		seriesType = $bindable(null),
		disabled = false
	}: Props = $props();

	// Functions
	function chooseType(value: string) {
		seriesType = toSeriesType(value);
	}
</script>

<fieldset class="space-y-3 rounded-md border border-border p-3">
	<legend class="px-1 text-sm font-medium">Pour un chapitre (facultatif)</legend>
	<p class="text-xs text-muted-foreground">
		Rangent la série dans le bloc « Je vérifie que j'ai compris » d'un chapitre. Une série sans type
		reste à sa place dans le chapitre.
	</p>
	<div class="space-y-1">
		<span class="text-sm">Type de série</span>
		<MySelect
			items={typeItems}
			value={seriesType ?? NONE}
			onValueChange={chooseType}
			{disabled}
			placeholder="Type de série"
			triggerAriaLabel={`Type de série : ${seriesType ? SERIES_TYPE_LABELS[seriesType] : 'aucun'}`}
		/>
	</div>
	<div class="space-y-1">
		<span class="text-sm">Notion (vide pour un bilan ou une série de plusieurs notions)</span>
		<ClassificationNodePicker {nodes} bind:value={notionNodeId} {disabled} />
	</div>
</fieldset>
