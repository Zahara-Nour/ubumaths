<!--
	ChapterAddDialogs
	=================

	Les boîtes de dialogue qui AJOUTENT au plan — objectif (et sa correction),
	exercice, fiche, série, document — pour un chapitre OU un modèle de chapitre
	(ADR 0029 : un seul éditeur, partagé).

	L'éditeur de sections ne fait que désigner la cible (`onAdd`) ; la page
	appelle alors `ouvrirAjout(kind, sectionId)` ou `modifierObjectif(item)`. Les
	formulaires postent aux actions de la page (`?/linkExercise`…), qui portent
	les mêmes noms sur la page du chapitre et sur celle du modèle. Le message de
	succès et le rechargement restent à la page, qui lit `form`.

	@module components/cours/teacher/ChapterAddDialogs
-->
<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { enhance } from '#lib/utils/enhance.ts';
	import { resolve } from '$app/paths';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import DocumentUpload from './DocumentUpload.svelte';
	import ObjectiveTemplateList from './ObjectiveTemplateList.svelte';
	import { fetchTemplateOptions, type TemplateOption } from '#lib/questions/template-options.ts';
	import type { EditableObjective } from '#lib/types/chapters.ts';
	import type { SectionContentKind } from '#lib/server/validation/chapter-sections.ts';
	import type { SubmitFunction } from '$app/forms';
	import type { SupabaseClient } from '@supabase/supabase-js';
	import type { Database } from '#lib/types/database.ts';

	// Types
	/** Le propriétaire du plan : un chapitre OU un modèle, jamais les deux. */
	type Owner =
		{ chapterId: string; templateId?: undefined } | { templateId: string; chapterId?: undefined };

	type Props = Owner & {
		/** Client Supabase du navigateur : le fichier d'un document part directement au stockage. */
		supabase: SupabaseClient<Database>;
		availableExercises: { id: string; title: string | null }[];
		availableWorksheets: { id: string; title: string | null }[];
		availableSeries: { id: string; title: string; questionCount: number }[];
		/** Exercices Blocs du prof, non archivés (mon-travail PR 5). */
		availableBlockly?: { id: string; title: string }[];
		/** Ce qui est déjà dans le plan, et ne se propose donc plus. */
		takenExerciseIds: string[];
		takenWorksheetIds: string[];
		takenSeriesIds: string[];
		takenBlocklyIds?: string[];
		/** Groupes déjà donnés aux objectifs du plan, proposés à la saisie. */
		objectiveGroupNames?: string[];
		/** Un document vient d'être ajouté (la page recharge). */
		onDocumentAdded: () => void;
	};

	let {
		chapterId,
		templateId,
		supabase,
		availableExercises,
		availableWorksheets,
		availableSeries,
		takenExerciseIds,
		takenWorksheetIds,
		takenSeriesIds,
		availableBlockly = [],
		takenBlocklyIds = [],
		objectiveGroupNames = [],
		onDocumentAdded
	}: Props = $props();

	// Constantes
	const seriesFormItems = [
		{ value: 'flash', label: 'Flash-cards' },
		{ value: 'typing', label: 'Saisie' },
		{ value: 'interactive', label: 'Contrôle blanc' }
	];

	// Variables
	const isTemplate = $derived(templateId !== undefined);
	const groupNames = $derived([...new Set(objectiveGroupNames)]);

	let showLinkExerciseDialog = $state(false);
	let showLinkWorksheetDialog = $state(false);
	let showLinkSeriesDialog = $state(false);
	let showLinkBlocklyDialog = $state(false);
	let showChecklistDialog = $state(false);
	let showDocumentDialog = $state(false);

	/**
	 * La section où ira la prochaine ressource créée.
	 *
	 * ⚠️ Posée au moment du clic sur « Ajouter », et relue à l'envoi du
	 * formulaire : c'est elle qui fait la différence entre « créé là où j'ai
	 * cliqué » et « créé en Non classé, débrouille-toi ». `null` est une valeur
	 * légitime — c'est « Non classé ».
	 */
	let targetSectionId = $state<string | null>(null);

	/** Objectif en cours d'écriture — vide pour une création, rempli pour une reprise. */
	let checklistItemId = $state('');
	let checklistContent = $state('');
	let checklistDescription = $state('');
	let checklistGroup = $state('');
	let practiceTemplateIds = $state<string[]>([]);
	let testTemplateIds = $state<string[]>([]);

	/** Modèles de questions proposés, relus à chaque ouverture (publiés entre-temps) ; `null` = pas lus. */
	let templateOptions = $state.raw<TemplateOption[] | null>(null);
	let templateOptionsFailed = $state(false);
	let isLoadingTemplateOptions = false;

	let selectedExerciseId = $state('');
	let selectedWorksheetId = $state('');
	let selectedSeriesId = $state('');
	let selectedBlocklyId = $state('');
	/** Q124 (a) : flash-cards par défaut. */
	let selectedSeriesForm = $state('flash');
	let isSubmitting = $state(false);

	let exerciseItems = $derived([
		{ value: '', label: `Choisir une ${lore.learning.exercise}…` },
		...availableExercises
			.filter((e) => !takenExerciseIds.includes(e.id))
			.map((e) => ({
				value: e.id,
				// `exercises.title` est nullable : un libellé de repli vaut mieux
				// qu'une entrée vide dans la liste déroulante.
				label: e.title ?? 'Exercice sans titre'
			}))
	]);

	let worksheetItems = $derived([
		{ value: '', label: 'Choisir une fiche…' },
		...availableWorksheets
			.filter((w) => !takenWorksheetIds.includes(w.id))
			.map((w) => ({ value: w.id, label: w.title ?? 'Fiche sans titre' }))
	]);

	let seriesItems = $derived([
		{ value: '', label: 'Choisir une série…' },
		...availableSeries
			.filter((s) => !takenSeriesIds.includes(s.id))
			.map((s) => ({
				value: s.id,
				label: `${s.title} — ${s.questionCount} question${s.questionCount > 1 ? 's' : ''}`
			}))
	]);

	let blocklyItems = $derived([
		{ value: '', label: 'Choisir un exercice Blocs…' },
		...availableBlockly
			.filter((b) => !takenBlocklyIds.includes(b.id))
			.map((b) => ({ value: b.id, label: b.title }))
	]);

	// Functions
	/**
	 * Le nom accessible d'une liste déroulante : ce qu'elle règle ET ce qui est
	 * choisi — l'invite seule n'annonce jamais le choix (warning-svelte.md).
	 */
	function nomDuChoix(
		nom: string,
		items: { value: string; label: string }[],
		valeur: string
	): string {
		const choix = valeur ? items.find((i) => i.value === valeur)?.label : undefined;
		return choix ? `${nom} : ${choix}` : `${nom} : aucune sélection`;
	}

	/**
	 * Le professeur a choisi un type dans le menu « Ajouter » d'une section.
	 * On retient la cible, puis on ouvre la bonne boîte. Rien n'est créé ici.
	 */
	export function ouvrirAjout(kind: SectionContentKind, sectionId: string | null) {
		targetSectionId = sectionId;

		if (kind === 'checklistItem') {
			ouvrirObjectif({
				id: '',
				content: '',
				description: null,
				groupName: null,
				practiceTemplateIds: [],
				testTemplateIds: []
			});
		} else if (kind === 'exercise') {
			selectedExerciseId = '';
			showLinkExerciseDialog = true;
		} else if (kind === 'worksheet') {
			selectedWorksheetId = '';
			showLinkWorksheetDialog = true;
		} else if (kind === 'series') {
			selectedSeriesId = '';
			selectedSeriesForm = 'flash';
			showLinkSeriesDialog = true;
		} else if (kind === 'blockly') {
			selectedBlocklyId = '';
			showLinkBlocklyDialog = true;
		} else if (kind === 'document') {
			showDocumentDialog = true;
		}
	}

	/** Reprendre un objectif déjà posé. */
	export function modifierObjectif(item: EditableObjective) {
		// La section ne bouge pas : on ne fait que corriger l'objectif.
		targetSectionId = null;
		ouvrirObjectif(item);
	}

	function ouvrirObjectif(item: EditableObjective) {
		checklistItemId = item.id;
		checklistContent = item.content;
		checklistDescription = item.description ?? '';
		checklistGroup = item.groupName ?? '';
		practiceTemplateIds = [...item.practiceTemplateIds];
		testTemplateIds = [...item.testTemplateIds];
		showChecklistDialog = true;
		void chargerModeles();
	}

	/** L'ancienne liste sert pendant la relecture, et si celle-ci échoue. */
	async function chargerModeles() {
		if (isLoadingTemplateOptions) return;
		isLoadingTemplateOptions = true;
		templateOptionsFailed = false;
		try {
			templateOptions = await fetchTemplateOptions();
		} catch {
			templateOptionsFailed = templateOptions === null;
		} finally {
			isLoadingTemplateOptions = false;
		}
	}

	/**
	 * Envoi d'une boîte : elle se ferme sur un succès ; le message et le
	 * rechargement viennent de la page, qui lit `form` après `update()`.
	 */
	function envoi(fermer: () => void): SubmitFunction {
		return () => {
			isSubmitting = true;
			return async ({ result, update }) => {
				isSubmitting = false;
				if (result.type === 'success') fermer();
				await update();
			};
		};
	}
</script>

<Dialog.Root bind:open={showLinkWorksheetDialog}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Rattacher une fiche</Dialog.Title>
			<Dialog.Description>
				{#if isTemplate}
					La fiche est ajoutée au modèle. Chaque chapitre lié la reçoit préparée : rien n'est
					distribué aux élèves.
				{:else}
					La fiche sera rangée dans ce chapitre. Elle n'est pas distribuée pour autant : les élèves
					ne la verront qu'une fois affectée.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/linkWorksheet"
			use:enhance={envoi(() => {
				showLinkWorksheetDialog = false;
				selectedWorksheetId = '';
			})}
			class="space-y-4"
		>
			<input type="hidden" name="sectionId" value={targetSectionId ?? ''} />
			<div class="space-y-2">
				<Label for="add-worksheet">Fiche</Label>
				<MySelect
					id="add-worksheet"
					type="single"
					bind:value={selectedWorksheetId}
					items={worksheetItems}
					triggerAriaLabel={nomDuChoix('Fiche', worksheetItems, selectedWorksheetId)}
				/>
				<input type="hidden" name="worksheetId" value={selectedWorksheetId} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showLinkWorksheetDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !selectedWorksheetId}>
					{isSubmitting ? 'Rattachement…' : 'Rattacher'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<!--
	Exercice Blocs : un exercice du prof, non archivé (mon-travail PR 5). Publier
	l'ouvrira à la classe, sans le mettre dans « Mon travail » (ADR 0053).
-->
<Dialog.Root bind:open={showLinkBlocklyDialog}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Ajouter un exercice Blocs</Dialog.Title>
			<Dialog.Description>
				{#if isTemplate}
					L'exercice est ajouté au modèle. Chaque chapitre lié le reçoit préparé : rien n'est ouvert
					aux élèves.
				{:else}
					L'exercice arrive préparé. Le publier l'ouvrira à toute la classe, sans le mettre dans «
					Mon travail ».
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/linkBlockly"
			use:enhance={envoi(() => {
				showLinkBlocklyDialog = false;
				selectedBlocklyId = '';
			})}
			class="space-y-4"
		>
			<input type="hidden" name="sectionId" value={targetSectionId ?? ''} />
			<div class="space-y-2">
				<Label for="add-blockly">Exercice Blocs</Label>
				{#if blocklyItems.length === 1}
					<p class="text-sm text-muted-foreground">
						Aucun exercice à ajouter. Les exercices se créent dans « Mes exercices Blocs ».
					</p>
				{:else}
					<MySelect
						id="add-blockly"
						type="single"
						bind:value={selectedBlocklyId}
						items={blocklyItems}
						triggerAriaLabel={nomDuChoix('Exercice Blocs', blocklyItems, selectedBlocklyId)}
					/>
				{/if}
				<input type="hidden" name="exerciseId" value={selectedBlocklyId} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showLinkBlocklyDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !selectedBlocklyId}>
					{isSubmitting ? 'Ajout…' : 'Ajouter'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<!--
	Série : une série ENREGISTRÉE du professeur (S1), lancée par l'élève dans la
	forme choisie ici (Q124 a), sans note. Le lien suit la série (Q125).
-->
<Dialog.Root bind:open={showLinkSeriesDialog}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Ajouter une série</Dialog.Title>
			<Dialog.Description>
				{#if isTemplate}
					Ajoutée au modèle, elle arrive préparée dans chaque chapitre lié. Une modification de la
					série se verra partout.
				{:else}
					Les élèves la lanceront depuis le chapitre, sans note. Elle reste préparée tant que tu ne
					l’as pas publiée, et une modification de la série se verra dans le chapitre.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/linkSeries"
			use:enhance={envoi(() => {
				showLinkSeriesDialog = false;
				selectedSeriesId = '';
			})}
			class="space-y-4"
		>
			<input type="hidden" name="sectionId" value={targetSectionId ?? ''} />
			<div class="space-y-2">
				<Label for="add-series">Série</Label>
				<MySelect
					id="add-series"
					type="single"
					bind:value={selectedSeriesId}
					items={seriesItems}
					triggerAriaLabel={nomDuChoix('Série', seriesItems, selectedSeriesId)}
				/>
				<input type="hidden" name="seriesId" value={selectedSeriesId} />
				{#if availableSeries.length === 0}
					<p class="text-sm text-muted-foreground">Aucune série enregistrée pour l’instant.</p>
				{/if}
				<a
					href={resolve('automaths/panier')}
					target="_blank"
					rel="noopener noreferrer"
					class="text-sm text-primary underline-offset-4 hover:underline"
				>
					Composer une nouvelle série dans Automaths
				</a>
			</div>

			<div class="space-y-2">
				<Label for="add-series-form">Forme</Label>
				<MySelect
					id="add-series-form"
					type="single"
					bind:value={selectedSeriesForm}
					items={seriesFormItems}
					triggerAriaLabel={nomDuChoix('Forme', seriesFormItems, selectedSeriesForm)}
				/>
				<input type="hidden" name="form" value={selectedSeriesForm} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showLinkSeriesDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !selectedSeriesId}>
					{isSubmitting ? 'Ajout…' : 'Ajouter'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<Dialog.Root bind:open={showLinkExerciseDialog}>
	<Dialog.Content class="max-w-lg">
		<Dialog.Header>
			<Dialog.Title>Lier une {lore.learning.exercise}</Dialog.Title>
			<Dialog.Description>
				Sélectionnez une {lore.learning.exercise} existante pour la lier à
				{isTemplate ? 'ce modèle' : 'ce chapitre'}.
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action="?/linkExercise"
			use:enhance={envoi(() => {
				showLinkExerciseDialog = false;
				selectedExerciseId = '';
			})}
			class="space-y-4"
		>
			<input type="hidden" name="sectionId" value={targetSectionId ?? ''} />
			<div class="space-y-2">
				<Label for="add-exercise">{lore.learning.exercise}</Label>
				<MySelect
					id="add-exercise"
					type="single"
					bind:value={selectedExerciseId}
					items={exerciseItems}
					triggerAriaLabel={nomDuChoix(lore.learning.exercise, exerciseItems, selectedExerciseId)}
				/>
				<input type="hidden" name="exerciseId" value={selectedExerciseId} />
			</div>

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showLinkExerciseDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !selectedExerciseId}>
					{isSubmitting ? 'Liaison…' : 'Lier'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<!--
	Objectif : la MÊME boîte crée et corrige.
	=========================================

	`checklistItemId` fait la bascule — vide, on crée dans la section visée ;
	rempli, on corrige un objectif existant sans toucher à sa section. Deux
	boîtes auraient divergé, et le professeur aurait fini par ne plus savoir
	laquelle ouvre quoi.
-->
<Dialog.Root bind:open={showChecklistDialog}>
	<Dialog.Content class="max-h-[90dvh] overflow-y-auto sm:max-w-2xl">
		<Dialog.Header>
			<Dialog.Title>
				{checklistItemId ? 'Modifier l’objectif' : 'Ajouter un objectif'}
			</Dialog.Title>
			<Dialog.Description>
				Ce que le {lore.entities.student} doit savoir faire à la fin du chapitre.
				{#if isTemplate}
					Corrigé ici, il l’est aussitôt dans chaque chapitre lié.
				{:else}
					Il reste préparé tant que tu ne l’as pas publié.
				{/if}
			</Dialog.Description>
		</Dialog.Header>

		<form
			method="POST"
			action={checklistItemId ? '?/updateChecklistItem' : '?/addChecklistItem'}
			use:enhance={envoi(() => {
				showChecklistDialog = false;
			})}
			class="space-y-4"
		>
			<input type="hidden" name="sectionId" value={targetSectionId ?? ''} />
			{#if checklistItemId}
				<input type="hidden" name="itemId" value={checklistItemId} />
			{/if}

			<div class="space-y-2">
				<Label for="checklist-content">Objectif</Label>
				<Input
					id="checklist-content"
					name="content"
					bind:value={checklistContent}
					maxlength={500}
					required
				/>
			</div>

			<div class="space-y-2">
				<Label for="checklist-description">Précision (facultative)</Label>
				<Textarea
					id="checklist-description"
					name="description"
					bind:value={checklistDescription}
					maxlength={1000}
					rows={2}
				/>
			</div>

			<div class="space-y-2">
				<Label for="checklist-group">Groupe (facultatif)</Label>
				<Input
					id="checklist-group"
					name="groupName"
					bind:value={checklistGroup}
					maxlength={100}
					list="checklist-group-names"
					autocomplete="off"
				/>
				<datalist id="checklist-group-names">
					{#each groupNames as name (name)}
						<option value={name}></option>
					{/each}
				</datalist>
			</div>

			<ObjectiveTemplateList
				title="M’entraîner"
				hint="Les questions pour travailler l’objectif, coup de pouce permis."
				bind:ids={practiceTemplateIds}
				options={templateOptions}
				failed={templateOptionsFailed}
				onRetry={chargerModeles}
			/>
			<input type="hidden" name="practiceTemplateIds" value={JSON.stringify(practiceTemplateIds)} />

			<ObjectiveTemplateList
				title="Me tester"
				hint="Les questions à réussir pour valider l’objectif. Sans aucune question publiée, l’élève le coche lui-même."
				bind:ids={testTemplateIds}
				excludeCourseCards
				options={templateOptions}
				failed={templateOptionsFailed}
				onRetry={chargerModeles}
			/>
			<input type="hidden" name="testTemplateIds" value={JSON.stringify(testTemplateIds)} />

			<Dialog.Footer>
				<Button type="button" variant="outline" onclick={() => (showChecklistDialog = false)}>
					Annuler
				</Button>
				<Button type="submit" disabled={isSubmitting || !checklistContent.trim()}>
					{checklistItemId ? 'Enregistrer' : 'Ajouter'}
				</Button>
			</Dialog.Footer>
		</form>
	</Dialog.Content>
</Dialog.Root>

<!--
	Document : l'envoi direct et le lien Drive, tels quels.
	Le fichier ne traverse pas la fonction — il part du navigateur vers le
	stockage, muni d'une autorisation à usage unique, chez son propriétaire.
-->
<Dialog.Root bind:open={showDocumentDialog}>
	<Dialog.Content class="max-w-2xl">
		<Dialog.Header>
			<Dialog.Title>Ajouter un document</Dialog.Title>
			<Dialog.Description>
				Dépose un fichier, ou colle le lien d’un document Google Drive.
			</Dialog.Description>
		</Dialog.Header>

		{#if templateId !== undefined}
			<DocumentUpload
				{templateId}
				{supabase}
				sectionId={targetSectionId}
				onSuccess={() => {
					showDocumentDialog = false;
					onDocumentAdded();
				}}
			/>
		{:else if chapterId !== undefined}
			<DocumentUpload
				{chapterId}
				{supabase}
				sectionId={targetSectionId}
				onSuccess={() => {
					showDocumentDialog = false;
					onDocumentAdded();
				}}
			/>
		{/if}
	</Dialog.Content>
</Dialog.Root>
