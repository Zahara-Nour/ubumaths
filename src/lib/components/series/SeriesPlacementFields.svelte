<!--
	SeriesPlacementFields — rangement d'une série dans un chapitre (chantier `bilan-chapitre`).

	Quatre choix facultatifs : le type de série (Cours, Méthodes…), la notion (ou
	sous-notion) de l'arbre, le nom du groupe et la partie (libres, 80 caractères
	au plus, avec les noms déjà utilisés proposés). Ils rangent la série dans le
	bloc « Je vérifie que j'ai compris » d'un chapitre ; laissés vides, la série
	marche comme avant.
-->
<script lang="ts">
	import MySelect from '#lib/components/MySelect.svelte';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import ClassificationNodePicker from '#lib/components/questions/ClassificationNodePicker.svelte';
	import type { TreeNode } from '#lib/questions/classification-tree.ts';
	import {
		SERIES_TYPES,
		PLACEMENT_NAME_MAX,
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
		/** Nom du groupe, texte libre ('' = sous le nom de la notion) */
		groupName?: string;
		/** Partie, texte libre ('' = la notion de la série) */
		partName?: string;
		/** Noms de groupe déjà utilisés par le prof, proposés à la saisie */
		groupNames?: string[];
		/** Parties déjà utilisées par le prof, proposées à la saisie */
		partNames?: string[];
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
		groupName = $bindable(''),
		partName = $bindable(''),
		groupNames = [],
		partNames = [],
		disabled = false
	}: Props = $props();

	const uid = $props.id();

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
	<div class="space-y-1">
		<Label for="{uid}-group" class="font-normal">Nom du groupe (vide : le nom de la notion)</Label>
		<Input
			id="{uid}-group"
			name="group_name"
			bind:value={groupName}
			maxlength={PLACEMENT_NAME_MAX}
			list="{uid}-group-names"
			autocomplete="off"
			{disabled}
		/>
		<datalist id="{uid}-group-names">
			{#each groupNames as name (name)}
				<option value={name}></option>
			{/each}
		</datalist>
	</div>
	<div class="space-y-1">
		<Label for="{uid}-part" class="font-normal">Partie (vide : la notion de la série)</Label>
		<Input
			id="{uid}-part"
			name="part_name"
			bind:value={partName}
			maxlength={PLACEMENT_NAME_MAX}
			list="{uid}-part-names"
			autocomplete="off"
			{disabled}
		/>
		<datalist id="{uid}-part-names">
			{#each partNames as name (name)}
				<option value={name}></option>
			{/each}
		</datalist>
	</div>
</fieldset>
