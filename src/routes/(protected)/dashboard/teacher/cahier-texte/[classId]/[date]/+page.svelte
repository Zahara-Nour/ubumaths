<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	/**
	 * Teacher Class Journal Entry Editor Page
	 * ========================================
	 *
	 * Create or edit a journal entry for a specific date.
	 * - Rich text editor for lesson content
	 * - Rich text editor for homework content
	 * - Date picker for homework due date
	 * - Publish toggle for student visibility
	 */

	import { enhance } from '$app/forms';
	import { goto } from '$app/navigation';
	import { resolve } from '$app/paths';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Separator } from '#lib/components/ui/separator/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import RichTextEditor from '#lib/components/rich-text/RichTextEditor.svelte';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import {
		BookOpen,
		Save,
		Trash2,
		FileText,
		ClipboardList,
		Globe,
		EyeOff,
		Calendar,
		ListTodo,
		ChevronRight,
		ChevronDown,
		Plus
	} from '@lucide/svelte';
	import type { PageData, ActionData } from './$types';
	import ProgrammePointLabel from '#lib/components/programme/ProgrammePointLabel.svelte';
	import { formatGradeShort, isValidGradeCode } from '#lib/utils/grades.ts';

	interface Props {
		data: PageData;
		form: ActionData;
	}

	let { data, form }: Props = $props();

	// Snapshot for $state inits below.
	// svelte-ignore state_referenced_locally
	const initialData = data;

	// Form state
	// Niveau de la classe dont on écrit la séance : le sélecteur `[[` s'y restreint.
	// `$derived` et non figé à l'initialisation — on navigue d'une classe à l'autre
	// sans remonter le composant, et un niveau périmé filtrerait sur la mauvaise classe.
	let classGrades = $derived(data.classData.grade ? [data.classData.grade] : null);

	/**
	 * Contenu tel qu'en base au chargement : il n'alimente que l'éditeur.
	 *
	 * Le cahier est écrit en ubumark. Le texte envoyé est lu dans chaque éditeur
	 * au moment de l'envoi (`getMarkdown`), pas par une liaison : la liaison
	 * markdown de l'éditeur attend 150 ms après la dernière frappe, un clic sur
	 * « Enregistrer » dans ce délai perdrait les derniers caractères.
	 *
	 * ⚠️ TRANSITOIRE : un contenu encore en HTML (écrit avant le chantier
	 * cahier-ubumark) est chargé comme HTML, puis enregistré en markdown.
	 */
	const lessonContent = initialData.entry?.lessonContent || '';
	let lessonEditor: ReturnType<typeof RichTextEditor> | null = $state(null);
	// Contexte du sélecteur `[[` d'un travail à faire : le contenu de la séance,
	// où le chapitre est cité (lu à chaque requête, donc toujours à jour).
	const lessonText = () => editorText(lessonEditor, lessonContent);
	let homeworkEditors: Record<string, ReturnType<typeof RichTextEditor> | null> = $state({});

	/**
	 * Le texte d'un éditeur à l'envoi, ou `fallback` (le contenu chargé) tant que
	 * l'éditeur n'est pas créé : `getMarkdown()` rendrait alors `''`, et un clic
	 * sur « Enregistrer » pendant le chargement effacerait la séance.
	 */
	function editorText(
		ref: ReturnType<typeof RichTextEditor> | null | undefined,
		fallback: string
	): string {
		return ref?.isReady() ? ref.getMarkdown() : fallback;
	}

	let isPublished = $state(initialData.entry?.isPublished || false);
	let isSaving = $state(false);
	let isDeleting = $state(false);

	// Delete confirmation dialog
	let showDeleteDialog = $state(false);

	// --- Travail à faire ------------------------------------------------------
	/**
	 * Un homework en cours de saisie.
	 *
	 * `key` n'existe que pour le `{#each}` : un homework neuf n'a pas encore
	 * d'identifiant de base, et indexer la liste ferait recycler le mauvais
	 * éditeur quand on supprime une ligne du milieu — le texte du homework suivant
	 * apparaîtrait dans le cadre qu'on vient de vider.
	 */
	interface HomeworkDraft {
		key: string;
		content: string;
		dueDate: string;
	}

	let compteurCle = 0;
	function nouvelleCle(): string {
		compteurCle += 1;
		return `t${compteurCle}`;
	}

	let homeworkItems = $state<HomeworkDraft[]>(
		initialData.homework.map((h) => ({
			key: nouvelleCle(),
			content: h.content,
			dueDate: h.dueDate ?? ''
		}))
	);

	/**
	 * Aujourd'hui, en date ISO, pour distinguer une échéance passée.
	 *
	 * Figé au rendu : cette page ne vit pas assez longtemps pour changer de jour,
	 * et un `$derived` sur `new Date()` ne se recalculerait de toute façon pas.
	 */
	const aujourdhui = new Date().toISOString().slice(0, 10);

	/**
	 * « jeudi 17 septembre » — le libellé d'une date de séance.
	 *
	 * ⚠️ `timeZone: 'UTC'` est indispensable : `new Date('2026-09-17')` est
	 * interprété à minuit UTC, et un formatage en heure locale afficherait
	 * « mercredi 16 » pour tout fuseau à l'ouest de Greenwich. Tout le calcul des
	 * dates de séance est en UTC, l'affichage doit suivre.
	 */
	function dateLabel(iso: string): string {
		return new Date(iso).toLocaleDateString('fr-FR', {
			weekday: 'long',
			day: 'numeric',
			month: 'long',
			timeZone: 'UTC'
		});
	}

	/**
	 * Les échéances proposées, avec ce qui les distingue.
	 *
	 * La première est le prochain cours — c'est la valeur par défaut d'un homework
	 * neuf, conformément à la règle « pas de date = le cours prochain ».
	 *
	 * Une date antérieure à aujourd'hui est marquée « (passé) » : elle apparaît
	 * quand on remplit en retard le cahier d'une séance ancienne, et la proposer
	 * sans le dire laisserait croire à une erreur.
	 */
	let dueDateOptions = $derived.by(() => {
		const options = data.sessionDates.map((iso, index) => ({
			value: iso,
			label:
				dateLabel(iso) + (index === 0 ? ' (prochain cours)' : iso < aujourdhui ? ' (passé)' : '')
		}));

		// Une échéance déjà enregistrée peut ne plus être un jour de cours : il
		// suffit d'avoir déplacé le cours ou ajouté des vacances depuis. La
		// laisser absente du menu la ferait retomber sur le placeholder, et
		// l'enregistrement suivant écraserait silencieusement la date. On
		// l'affiche donc, signalée — le serveur la refusera en la nommant, et le
		// professeur saura laquelle corriger.
		const connues = new Set(options.map((o) => o.value));
		// Le menu est tronqué à trente dates, la règle ne l'est pas : une échéance
		// au-delà de la dernière proposée peut être un vrai jour de cours, que le
		// serveur acceptera. La dire « hors emploi du temps » serait un faux reproche.
		const dernierePropose = data.sessionDates.at(-1);
		for (const homework of homeworkItems) {
			if (homework.dueDate && !connues.has(homework.dueDate)) {
				connues.add(homework.dueDate);
				const auDela = dernierePropose !== undefined && homework.dueDate > dernierePropose;
				options.push({
					value: homework.dueDate,
					label: `${dateLabel(homework.dueDate)} ${
						auDela ? '(au-delà des dates proposées)' : '(hors emploi du temps)'
					}`
				});
			}
		}

		return options.sort((a, b) => a.value.localeCompare(b.value));
	});

	/** L'échéance d'un homework neuf : le prochain cours, ou rien à défaut. */
	let defaultDueDate = $derived(data.sessionDates[0] ?? '');

	function addHomework() {
		homeworkItems = [
			...homeworkItems,
			{ key: nouvelleCle(), content: '', dueDate: defaultDueDate }
		];
	}

	function removeHomework(key: string) {
		homeworkItems = homeworkItems.filter((t) => t.key !== key);
	}

	/**
	 * Ce que le formulaire envoie au serveur.
	 *
	 * `key` ne part pas : elle n'a de sens que dans cette page. Le serveur retire
	 * les homeworkItems vides et résout les échéances absentes — on ne filtre donc pas
	 * ici, pour que les deux ne puissent pas diverger.
	 */
	function serializeHomework(): string {
		return JSON.stringify(
			homeworkItems.map((t) => ({
				content: editorText(homeworkEditors[t.key], t.content),
				dueDate: t.dueDate
			}))
		);
	}

	/**
	 * Reprend la liste telle que la base la connaît, après enregistrement.
	 *
	 * Le serveur ne recopie pas ce qu'on lui envoie : il retire les homeworkItems
	 * vides et résout les échéances absentes en date de cours. Sans cette
	 * resynchronisation, la page continuerait d'afficher un cadre vide qui n'a
	 * pas été enregistré, ou une échéance vide là où une date a été posée — et
	 * le prochain enregistrement repartirait de cet état faux.
	 */
	function resyncHomework() {
		homeworkItems = data.homework.map((h) => ({
			key: nouvelleCle(),
			content: h.content,
			dueDate: h.dueDate ?? ''
		}));
	}

	// --- Programme travaillé (coverage) --------------------------------------
	const initialCovered: Record<string, string> = {};
	for (const c of initialData.coveredPoints) initialCovered[c.point_id] = c.source;
	let coveredSource = $state<Record<string, string>>(initialCovered);
	let openProgBranches = $state<Record<string, boolean>>({});
	let openProgNotions = $state<Record<string, boolean>>({});
	// Liste d'automatismes (outil 108) : fermée au départ, pour ne pas cacher
	// les points du niveau sous une liste de cent cinquante points.
	let automatismesOpen = $state(false);
	let openAutoBranches = $state<Record<string, boolean>>({});
	let openAutoNotions = $state<Record<string, boolean>>({});
	// Seuls les points de l'arbre comptent : un ancien point coché (thème →
	// objectif) n'est plus affiché, il ne doit pas gonfler le total.
	// Un point de la liste d'automatismes compte aussi, une seule fois s'il est
	// aux deux endroits.
	let treePointIds = $derived(
		new Set(
			[...data.curriculumTree, ...data.automatismesTree].flatMap((b) =>
				b.notions.flatMap((n) => n.points.map((p) => p.id))
			)
		)
	);
	let automatismesCount = $derived(
		new Set(
			data.automatismesTree.flatMap((b) => b.notions.flatMap((n) => n.points.map((p) => p.id)))
		).size
	);
	// Points cochés de la liste : le compte reste visible liste fermée.
	let automatismesCovered = $derived(
		data.automatismesTree.reduce((n, b) => n + coveredInBranch(b), 0)
	);
	let classGradeLabel = $derived(
		data.classData.grade && isValidGradeCode(data.classData.grade)
			? formatGradeShort(data.classData.grade)
			: (data.classData.grade ?? '')
	);

	/** Niveau d'origine d'un point de la liste d'automatismes (« 2de », « 3e »…). */
	function pointGradeLabel(grade: string | null): string {
		if (!grade) return '';
		return isValidGradeCode(grade) ? formatGradeShort(grade) : grade;
	}
	let coveredCount = $derived(
		Object.keys(coveredSource).filter((id) => treePointIds.has(id)).length
	);

	function isCovered(pointId: string): boolean {
		return coveredSource[pointId] !== undefined;
	}

	/**
	 * Nombre de points cochés dans une branche.
	 *
	 * L'arbre est replié par défaut : sans ce compte sur l'en-tête, une séance
	 * dont la couverture est enregistrée paraît vide, et il faut ouvrir les
	 * branches une par une pour retrouver ce qu'on a coché.
	 */
	function coveredInBranch(branch: PageData['curriculumTree'][number]): number {
		return branch.notions.reduce(
			(n, notion) => n + notion.points.filter((p) => isCovered(p.id)).length,
			0
		);
	}

	async function covApi(url: string, method: string, body?: unknown): Promise<boolean> {
		try {
			const res = await fetch(url, {
				method,
				headers: body ? { 'Content-Type': 'application/json' } : undefined,
				body: body ? JSON.stringify(body) : undefined
			});
			// Décocher un point qui ne l'est déjà plus (autre onglet) : l'état voulu est atteint.
			if (method === 'DELETE' && res.status === 404) return true;
			if (!res.ok) {
				const j = await res.json().catch(() => ({}));
				toaster.error(j?.error ?? 'Une erreur est survenue');
				return false;
			}
			return true;
		} catch {
			toaster.error('Erreur réseau');
			return false;
		}
	}

	/**
	 * Coche ou décoche un point de programme pour cette séance.
	 *
	 * Sur une séance NEUVE, il n'y a pas encore d'entrée à référencer : on garde
	 * la sélection en mémoire et l'action `create` l'écrit après avoir créé
	 * l'entrée, via le champ caché `coveredPointIds`. Sans ça, il fallait
	 * enregistrer d'abord puis revenir cocher — une seconde visite que personne
	 * ne fait, au moment où la séance n'est déjà plus en tête.
	 */
	async function togglePoint(point: { id: string }) {
		const entryId = data.entry?.id;

		if (!entryId) {
			const next = { ...coveredSource };
			if (next[point.id] !== undefined) delete next[point.id];
			else next[point.id] = 'manual';
			coveredSource = next;
			return;
		}

		if (isCovered(point.id)) {
			const prev = coveredSource[point.id];
			const next = { ...coveredSource };
			delete next[point.id];
			coveredSource = next;
			const ok = await covApi(
				`/api/teacher/curriculum/coverage?entry_id=${entryId}&point_id=${point.id}`,
				'DELETE'
			);
			if (!ok) coveredSource = { ...coveredSource, [point.id]: prev };
		} else {
			coveredSource = { ...coveredSource, [point.id]: 'manual' };
			const ok = await covApi('/api/teacher/curriculum/coverage', 'POST', {
				entry_id: entryId,
				point_id: point.id
			});
			if (!ok) {
				const next = { ...coveredSource };
				delete next[point.id];
				coveredSource = next;
			}
		}
	}

	// --- Activités (5b) -------------------------------------------------------
	let activities = $state(initialData.activities);
	let selectedExercise = $state('');
	let selectedSeries = $state('');
	let selectedAssessment = $state('');

	/**
	 * Activités choisies sur une séance NEUVE, avant qu'il y ait une entrée à
	 * référencer. Même traitement que la couverture : la page les garde et
	 * l'action `create` les écrit après création, via le champ caché
	 * `pendingActivities`. Sans ça, le bloc « Activités » n'apparaissait qu'une
	 * fois la séance enregistrée — donc jamais, personne ne revenant sur une
	 * séance déjà notée.
	 */
	type PendingKind = 'exercise' | 'series' | 'assessment';
	type PendingActivity = { kind: PendingKind; id: string };
	let pendingActivities = $state<PendingActivity[]>([]);

	/** Retrouve le libellé d'une référence dans la liste qui l'a proposée. */
	function optionLabel(
		options: { value: string; label: string }[],
		id: string | null,
		fallback: string
	): string {
		if (!id) return fallback;
		return options.find((o) => o.value === id)?.label ?? fallback;
	}

	function activityLabel(a: PageData['activities'][number]): string {
		if (a.kind === 'exercise')
			return optionLabel(data.exerciseOptions, a.exercise_id, lore.learning.exercise);
		if (a.kind === 'question')
			return optionLabel(data.questionLabels, a.question_template_id, 'Question');
		if (a.kind === 'series') return optionLabel(data.seriesLabels, a.series_id, 'Série');
		if (a.kind === 'assessment')
			return optionLabel(data.evaluationOptions, a.evaluation_id, lore.learning.exam);
		if (a.kind === 'textbook')
			return (a.textbook_ref as { label?: string } | null)?.label ?? 'Référence manuel';
		return a.label ?? 'Point de cours';
	}

	function pendingLabel(a: PendingActivity): string {
		if (a.kind === 'exercise')
			return optionLabel(data.exerciseOptions, a.id, lore.learning.exercise);
		if (a.kind === 'series') return optionLabel(data.seriesOptions, a.id, 'Série');
		return optionLabel(data.evaluationOptions, a.id, lore.learning.exam);
	}

	function kindShort(kind: string): string {
		if (kind === 'exercise') return 'Exo';
		if (kind === 'question') return 'Question';
		if (kind === 'series') return 'Série';
		if (kind === 'assessment') return lore.learning.exam;
		if (kind === 'textbook') return 'Manuel';
		return 'Cours';
	}

	/** Les types qui portent des tags de programme : eux seuls bougent la couverture. */
	const TAGGED_KINDS = new Set(['exercise', 'question', 'assessment', 'series']);

	async function refreshActivities() {
		const entryId = data.entry?.id;
		if (!entryId) return;
		const res = await fetch(`/api/teacher/curriculum/activities?entry_id=${entryId}`);
		if (res.ok) activities = (await res.json()).activities ?? [];
	}

	async function refreshCoverage() {
		const entryId = data.entry?.id;
		if (!entryId) return;
		const res = await fetch(`/api/teacher/curriculum/coverage?entry_id=${entryId}`);
		if (!res.ok) return;
		const next: Record<string, string> = {};
		for (const c of (await res.json()).coverage ?? []) next[c.point_id] = c.source;
		coveredSource = next;
	}

	/**
	 * Ajoute une activité et rafraîchit ce qu'elle a pu changer.
	 *
	 * Les trois types portent des tags de programme, donc la couverture est
	 * relue à chaque fois : les points du contenu référencé viennent s'ajouter
	 * en `auto`, sans toucher les cases cochées à la main.
	 */
	async function addActivity(
		kind: PendingKind,
		reference: string,
		successMessage: string
	): Promise<boolean> {
		if (!reference) return false;

		const entryId = data.entry?.id;
		if (!entryId) {
			// Séance neuve : rien à référencer encore, on garde et on écrira à la
			// création. Les doublons n'apportent rien, la couverture étant un
			// ensemble.
			if (!pendingActivities.some((a) => a.kind === kind && a.id === reference)) {
				pendingActivities = [...pendingActivities, { kind, id: reference }];
			}
			toaster.success(successMessage);
			return true;
		}

		const column =
			kind === 'exercise' ? 'exercise_id' : kind === 'series' ? 'series_id' : 'evaluation_id';
		const ok = await covApi('/api/teacher/curriculum/activities', 'POST', {
			entry_id: entryId,
			kind,
			[column]: reference
		});
		if (ok) {
			toaster.success(successMessage);
			await refreshActivities();
			await refreshCoverage();
		}
		return ok;
	}

	async function addExercise() {
		if (await addActivity('exercise', selectedExercise, `${lore.learning.exercise} ajoutée`)) {
			selectedExercise = '';
		}
	}

	async function addSeries() {
		if (await addActivity('series', selectedSeries, 'Série ajoutée')) {
			selectedSeries = '';
		}
	}

	async function addAssessment() {
		if (await addActivity('assessment', selectedAssessment, `${lore.learning.exam} ajouté`)) {
			selectedAssessment = '';
		}
	}

	async function deleteActivity(a: PageData['activities'][number]) {
		const ok = await covApi(`/api/teacher/curriculum/activities/${a.id}`, 'DELETE');
		if (ok) {
			toaster.success('Activité retirée');
			await refreshActivities();
			if (TAGGED_KINDS.has(a.kind)) await refreshCoverage();
		}
	}

	// Derived values
	let isEditing = $derived(!!data.entry);
	let formAction = $derived(isEditing ? '?/update' : '?/create');

	/**
	 * Format date for display (e.g., "Lundi 15 janvier 2024")
	 */
	function formatDateLong(dateStr: string): string {
		const date = new Date(dateStr);
		return date.toLocaleDateString('fr-FR', {
			weekday: 'long',
			day: 'numeric',
			month: 'long',
			year: 'numeric'
		});
	}

	/**
	 * Handle form submission result
	 */
	function handleFormResult(result: ActionData) {
		isSaving = false;
		if (result?.success) {
			if (result.action === 'create') {
				toaster.success('Entrée créée avec succès');
			} else if (result.action === 'update') {
				toaster.success('Entrée mise à jour');
			} else if (result.action === 'publish') {
				toaster.success(result.isPublished ? 'Entree publiee' : 'Publication retiree');
			}

			// Un numéro d'exercice cité mais inexistant ne casse rien — les autres
			// sont pris en compte — mais il faut le dire, sinon un point manquerait
			// à la couverture sans qu'on comprenne pourquoi.
			if (result.warning) {
				toaster.warning(result.warning);
			}
		} else if (result?.error) {
			toaster.error(result.error);
		}
	}

	/**
	 * Watch for form result changes
	 */
	$effect(() => {
		if (form) {
			handleFormResult(form);
		}
	});

	/**
	 * Navigate back to main view
	 */
	function goBack() {
		goto(`/dashboard/teacher/cahier-texte?class=${data.classData.id}`);
	}

	/**
	 * Handle delete confirmation
	 */
	function handleDeleteConfirm() {
		showDeleteDialog = false;
		isDeleting = true;
		// Form will be submitted programmatically
		const form = document.getElementById('delete-form') as HTMLFormElement;
		form?.submit();
	}
</script>

<svelte:head>
	<title>
		{isEditing ? 'Modifier' : 'Nouvelle'} entree - {data.classData.name} | Chiphre
	</title>
</svelte:head>

<main class="container mx-auto max-w-4xl px-4 py-8">
	<!-- Header -->
	<BackLink
		href={`/dashboard/teacher/cahier-texte?class=${data.classData.id}`}
		label="Retour au cahier de texte"
	/>
	<div class="mb-8 flex items-start justify-between gap-4">
		<div class="flex items-center gap-3">
			<div class="flex h-12 w-12 items-center justify-center rounded-xl bg-primary/10">
				<BookOpen class="h-6 w-6 text-primary" />
			</div>
			<div>
				<h1 class="text-2xl font-bold tracking-tight">
					{isEditing ? 'Modifier' : 'Nouvelle'} entree
				</h1>
				<p class="text-muted-foreground">
					{data.classData.name} - {formatDateLong(data.entryDate)}
				</p>
			</div>
		</div>

		{#if isEditing}
			<!-- Publication toggle for existing entries -->
			<form
				method="POST"
				action="?/publish"
				use:enhance={() => {
					return async ({ result: actionResult, update: formUpdate }) => {
						if (actionResult.type === 'success') {
							isPublished = !isPublished;
						}
						await formUpdate();
					};
				}}
			>
				<input type="hidden" name="entryId" value={data.entry?.id} />
				<input type="hidden" name="isPublished" value={(!isPublished).toString()} />
				<Button
					type="submit"
					variant={isPublished ? 'default' : 'outline'}
					size="sm"
					title={isPublished ? 'Retirer la publication' : 'Publier aux eleves'}
				>
					{#if isPublished}
						<Globe class="mr-2 h-4 w-4" />
						Publie
					{:else}
						<EyeOff class="mr-2 h-4 w-4" />
						Non publie
					{/if}
				</Button>
			</form>
		{/if}
	</div>

	<!-- Main form -->
	<form
		method="POST"
		action={formAction}
		use:enhance={({ formData }) => {
			isSaving = true;
			// Lu dans les éditeurs au moment de l'envoi : voir `lessonContent`.
			formData.set('lessonContent', editorText(lessonEditor, lessonContent));
			formData.set('homeworkItems', serializeHomework());
			return async ({ result, update: formUpdate }) => {
				isSaving = false;
				await formUpdate();
				// Les ressources citées dans le texte alimentent la couverture, que le
				// serveur recalcule à chaque enregistrement. `coveredSource` est un
				// `$state` figé à l'initialisation : sans cette relance, la carte
				// « Programme travaillé » afficherait l'état d'avant la sauvegarde.
				await refreshCoverage();
				// UNIQUEMENT sur un succès. SvelteKit ne relit `data` que dans ce cas ;
				// resynchroniser après un refus remplacerait la saisie en cours par
				// l'état d'AVANT la soumission — le professeur perdrait le homework qu'il
				// vient de taper, et la ligne que le message d'erreur lui demande de
				// corriger aurait disparu de l'écran.
				if (result.type === 'success') resyncHomework();
			};
		}}
	>
		{#if isEditing}
			<input type="hidden" name="entryId" value={data.entry?.id} />
		{:else}
			<!-- Séance neuve : la couverture cochée avant enregistrement voyage
			     avec la création. La carte « Programme travaillé » vit hors de ce
			     formulaire, seul ce champ a besoin d'y être. -->
			<input type="hidden" name="coveredPointIds" value={Object.keys(coveredSource).join(',')} />
			<input type="hidden" name="pendingActivities" value={JSON.stringify(pendingActivities)} />
		{/if}

		<div class="space-y-6">
			<!-- Lesson Content -->
			<Card.Root>
				<Card.Header>
					<Card.Title class="flex items-center gap-2">
						<FileText class="h-5 w-5 text-primary" />
						Contenu de la seance
					</Card.Title>
					<Card.Description>
						Decrivez ce qui a ete fait pendant le cours (visible par les eleves si publie)
					</Card.Description>
				</Card.Header>
				<Card.Content>
					<!-- Repli sans JavaScript : le contenu chargé, inchangé. Remplacé à
					     l'envoi par le texte de l'éditeur (`use:enhance`). -->
					<input type="hidden" name="lessonContent" value={lessonContent} />
					<RichTextEditor
						bind:this={lessonEditor}
						markdownValue={lessonContent}
						resourceGrades={classGrades}
						resourceSuggestions={data.resourceSuggestions}
						activityCallouts
						preset="standard"
						minHeight="200px"
						maxHeight="400px"
					/>
				</Card.Content>
			</Card.Root>

			<!-- Homework Section -->
			<Card.Root>
				<Card.Header>
					<Card.Title class="flex items-center gap-2">
						<ClipboardList class="h-5 w-5 text-orange-500" />
						Travail a faire
					</Card.Title>
					<Card.Description>
						Chaque homework a sa propre échéance. Les dates proposées sont les jours où la classe a
						cours, vacances exclues.
					</Card.Description>
				</Card.Header>
				<Card.Content class="space-y-4">
					<input
						type="hidden"
						name="homeworkItems"
						value={JSON.stringify(
							homeworkItems.map((t) => ({ content: t.content, dueDate: t.dueDate }))
						)}
					/>
					{#if !data.hasSchedule}
						<!-- Trois des quatre classes actives sont dans ce cas. Un menu vide
						     bloquerait la saisie : on retombe sur une date libre, en disant
						     pourquoi et où la corriger. -->
						<p
							class="rounded-md border border-orange-200 bg-orange-50 p-3 text-sm text-orange-900 dark:border-orange-900 dark:bg-orange-950 dark:text-orange-200"
						>
							L'emploi du temps de cette classe n'est pas renseigné : les échéances sont saisies
							librement.
							<a class="font-medium underline" href={resolve('dashboard/teacher/classes')}>
								Renseigner l'emploi du temps
							</a>
						</p>
					{/if}

					{#each homeworkItems as homework, index (homework.key)}
						<div class="space-y-3 rounded-lg border border-border p-4">
							<div class="flex items-center justify-between">
								<span class="text-sm font-medium text-muted-foreground">
									Travail {index + 1}
								</span>
								<Button
									type="button"
									variant="ghost"
									size="sm"
									onclick={() => removeHomework(homework.key)}
									aria-label="Retirer ce homework"
								>
									<Trash2 class="h-4 w-4" />
								</Button>
							</div>

							<RichTextEditor
								bind:this={homeworkEditors[homework.key]}
								markdownValue={homework.content}
								resourceGrades={classGrades}
								resourceSuggestions={data.resourceSuggestions}
								resourceContext={lessonText}
								preset="standard"
								minHeight="120px"
								maxHeight="300px"
							/>

							<div class="space-y-2">
								<Label class="flex items-center gap-2">
									<Calendar class="h-4 w-4" />
									À rendre pour
								</Label>
								{#if data.hasSchedule}
									<MySelect
										type="single"
										bind:value={homeworkItems[index].dueDate}
										items={dueDateOptions}
										placeholder="Choisir une date"
									/>
								{:else}
									<Input
										type="date"
										bind:value={homeworkItems[index].dueDate}
										min={data.entryDate}
									/>
								{/if}
							</div>
						</div>
					{/each}

					{#if homeworkItems.length === 0}
						<p class="text-sm text-muted-foreground">Aucun homework pour cette séance.</p>
					{/if}

					<Button type="button" variant="outline" onclick={addHomework}>
						<Plus class="mr-2 h-4 w-4" />
						Ajouter un homework
					</Button>
				</Card.Content>
			</Card.Root>

			<!-- Publication toggle for new entries -->
			{#if !isEditing}
				<Card.Root>
					<Card.Content class="pt-6">
						<input type="hidden" name="isPublished" value={isPublished.toString()} />
						<MyCheckbox
							bind:checked={isPublished}
							label="Publier immediatement (visible par les eleves)"
						/>
						<p class="mt-2 text-sm text-muted-foreground">
							Si non coche, l'entree sera enregistree comme brouillon.
						</p>
					</Card.Content>
				</Card.Root>
			{/if}

			<Separator />

			<!-- Actions -->
			<div class="flex items-center justify-between">
				<div>
					{#if isEditing}
						<Button
							type="button"
							variant="destructive"
							onclick={() => (showDeleteDialog = true)}
							disabled={isDeleting}
						>
							<Trash2 class="mr-2 h-4 w-4" />
							{isDeleting ? 'Suppression...' : 'Supprimer'}
						</Button>
					{/if}
				</div>

				<div class="flex items-center gap-3">
					<Button type="button" variant="outline" onclick={goBack}>{lore.actions.cancel}</Button>
					<Button type="submit" disabled={isSaving}>
						<Save class="mr-2 h-4 w-4" />
						{isSaving ? 'Enregistrement...' : 'Enregistrer'}
					</Button>
				</div>
			</div>
		</div>
	</form>

	<!-- Programme travaillé (coverage) -->
	<div class="mt-6">
		<Card.Root>
			<Card.Header>
				<Card.Title class="flex items-center gap-2">
					<ListTodo class="h-5 w-5 text-primary" />
					Programme travaillé
				</Card.Title>
				<Card.Description>
					Cochez les points du programme abordés pendant cette séance.
					{#if coveredCount > 0}
						<span class="font-medium text-foreground">
							{coveredCount} point{coveredCount > 1 ? 's' : ''} coché{coveredCount > 1 ? 's' : ''}.
						</span>
					{/if}
				</Card.Description>
			</Card.Header>
			<Card.Content>
				<!-- Activités de la séance. Sur une séance neuve elles n'ont pas
					     d'entrée à référencer : elles attendent en mémoire et partent
					     avec la création. -->
				<div class="mb-4 space-y-3">
					<p class="text-sm font-medium">Activités</p>
					{#if activities.length > 0 || pendingActivities.length > 0}
						<ul class="space-y-1">
							{#each activities as a (a.id)}
								<li class="flex items-center gap-2 text-sm">
									<Badge variant="secondary" class="shrink-0">{kindShort(a.kind)}</Badge>
									<span class="flex-1 truncate">{activityLabel(a)}</span>
									<Button variant="ghost" size="sm" onclick={() => deleteActivity(a)}>
										<Trash2 class="h-4 w-4 text-destructive" />
									</Button>
								</li>
							{/each}
							{#each pendingActivities as a (a.kind + a.id)}
								<li class="flex items-center gap-2 text-sm">
									<Badge variant="secondary" class="shrink-0">{kindShort(a.kind)}</Badge>
									<span class="flex-1 truncate">{pendingLabel(a)}</span>
									<Button
										variant="ghost"
										size="sm"
										onclick={() =>
											(pendingActivities = pendingActivities.filter(
												(p) => !(p.kind === a.kind && p.id === a.id)
											))}
									>
										<Trash2 class="h-4 w-4 text-destructive" />
									</Button>
								</li>
							{/each}
						</ul>
					{/if}
					<div class="space-y-2">
						{#if data.exerciseOptions.length > 0}
							<div class="flex gap-2">
								<MySelect
									type="single"
									bind:value={selectedExercise}
									items={data.exerciseOptions}
									placeholder="{lore.learning.exercise} du système…"
									triggerClass="flex-1"
								/>
								<Button
									variant="outline"
									size="sm"
									disabled={!selectedExercise}
									onclick={addExercise}
								>
									<Plus class="h-4 w-4" />
								</Button>
							</div>
						{/if}
						{#if data.seriesOptions.length > 0}
							<div class="flex gap-2">
								<MySelect
									type="single"
									bind:value={selectedSeries}
									items={data.seriesOptions}
									placeholder="Série travaillée…"
									triggerClass="flex-1"
								/>
								<Button variant="outline" size="sm" disabled={!selectedSeries} onclick={addSeries}>
									<Plus class="h-4 w-4" />
								</Button>
							</div>
						{/if}
						{#if data.evaluationOptions.length > 0}
							<div class="flex gap-2">
								<MySelect
									type="single"
									bind:value={selectedAssessment}
									items={data.evaluationOptions}
									placeholder="{lore.learning.exam}…"
									triggerClass="flex-1"
								/>
								<Button
									variant="outline"
									size="sm"
									disabled={!selectedAssessment}
									onclick={addAssessment}
								>
									<Plus class="h-4 w-4" />
								</Button>
							</div>
						{/if}
					</div>
				</div>
				<Separator class="mb-4" />

				{#if data.curriculumTree.length === 0}
					<p class="text-sm text-muted-foreground">
						Aucun programme défini pour le niveau de cette classe.
						<a class="underline" href={resolve('dashboard/teacher/programme')}>Voir le programme</a>
					</p>
				{:else}
					<div class="space-y-1">
						{#each data.curriculumTree as branch (branch.id)}
							<div class="rounded-md border">
								<button
									class="flex w-full items-center gap-2 p-2 text-left font-medium"
									onclick={() => (openProgBranches[branch.id] = !openProgBranches[branch.id])}
								>
									{#if openProgBranches[branch.id]}
										<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
									{:else}
										<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
									{/if}
									{branch.name}
									{#if coveredInBranch(branch) > 0}
										<Badge class="ml-auto shrink-0">{coveredInBranch(branch)}</Badge>
									{/if}
								</button>
								{#if openProgBranches[branch.id]}
									<div class="space-y-1 border-t p-2 pl-4">
										{#each branch.notions as notion (notion.id)}
											{@const couverts = notion.points.filter((p) => isCovered(p.id)).length}
											<div>
												<button
													class="flex w-full items-center gap-2 py-1 text-left text-sm"
													onclick={() => (openProgNotions[notion.id] = !openProgNotions[notion.id])}
												>
													{#if openProgNotions[notion.id]}
														<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
													{:else}
														<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
													{/if}
													<span class="font-medium">{notion.name}</span>
													<span
														class="text-xs {couverts > 0
															? 'font-medium text-primary'
															: 'text-muted-foreground'}"
													>
														({couverts}/{notion.points.length})
													</span>
												</button>
												{#if openProgNotions[notion.id]}
													<div class="space-y-1 py-1 pl-6">
														{#each notion.points as point (point.id)}
															<MyCheckbox
																checked={isCovered(point.id)}
																onchange={() => togglePoint(point)}
															>
																<!-- Passe à la ligne : une étiquette longue débordait sur téléphone -->
																<span class="inline-flex flex-wrap items-center gap-1">
																	<ProgrammePointLabel {point} />
																	{#if coveredSource[point.id] === 'auto'}
																		<span class="text-muted-foreground">(auto)</span>
																	{/if}
																</span>
															</MyCheckbox>
														{/each}
													</div>
												{/if}
											</div>
										{/each}
									</div>
								{/if}
							</div>
						{/each}
					</div>
				{/if}
				{#if data.automatismesTree.length > 0}
					<!-- Automatismes du niveau (outil 108) : points d'autres niveaux compris,
					     chacun marqué de son niveau d'origine. Même case que dans l'arbre :
					     un point présent aux deux endroits se coche des deux côtés. -->
					<div class="mt-4 rounded-md border">
						<button
							class="flex w-full items-center gap-2 p-2 text-left font-medium"
							onclick={() => (automatismesOpen = !automatismesOpen)}
						>
							{#if automatismesOpen}
								<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
							{:else}
								<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
							{/if}
							Automatismes de {classGradeLabel} ({automatismesCount})
							{#if automatismesCovered > 0}
								<Badge class="ml-auto shrink-0">{automatismesCovered}</Badge>
							{/if}
						</button>
						{#if automatismesOpen}
							<div class="space-y-1 border-t p-2 pl-4">
								{#each data.automatismesTree as branch (branch.id)}
									<div>
										<button
											class="flex w-full items-center gap-2 py-1 text-left text-sm font-medium"
											onclick={() => (openAutoBranches[branch.id] = !openAutoBranches[branch.id])}
										>
											{#if openAutoBranches[branch.id]}
												<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
											{:else}
												<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
											{/if}
											{branch.name}
											{#if coveredInBranch(branch) > 0}
												<Badge class="ml-auto shrink-0">{coveredInBranch(branch)}</Badge>
											{/if}
										</button>
										{#if openAutoBranches[branch.id]}
											<div class="space-y-1 pl-4">
												{#each branch.notions as notion (notion.id)}
													{@const couverts = notion.points.filter((p) => isCovered(p.id)).length}
													<div>
														<button
															class="flex w-full items-center gap-2 py-1 text-left text-sm"
															onclick={() =>
																(openAutoNotions[notion.id] = !openAutoNotions[notion.id])}
														>
															{#if openAutoNotions[notion.id]}
																<ChevronDown class="h-4 w-4 shrink-0 text-muted-foreground" />
															{:else}
																<ChevronRight class="h-4 w-4 shrink-0 text-muted-foreground" />
															{/if}
															<span>{notion.name}</span>
															<span
																class="text-xs {couverts > 0
																	? 'font-medium text-primary'
																	: 'text-muted-foreground'}"
															>
																({couverts}/{notion.points.length})
															</span>
														</button>
														{#if openAutoNotions[notion.id]}
															<div class="space-y-1 py-1 pl-6">
																{#each notion.points as point (point.id)}
																	<MyCheckbox
																		checked={isCovered(point.id)}
																		onchange={() => togglePoint(point)}
																	>
																		<span class="inline-flex flex-wrap items-center gap-1">
																			<ProgrammePointLabel {point} />
																			<Badge
																				variant="outline"
																				class="ml-1 align-middle text-[10px]"
																			>
																				{pointGradeLabel(point.grade)}
																			</Badge>
																			{#if coveredSource[point.id] === 'auto'}
																				<span class="text-muted-foreground">(auto)</span>
																			{/if}
																		</span>
																	</MyCheckbox>
																{/each}
															</div>
														{/if}
													</div>
												{/each}
											</div>
										{/if}
									</div>
								{/each}
							</div>
						{/if}
					</div>
				{/if}
			</Card.Content>
		</Card.Root>
	</div>

	<!-- Hidden delete form -->
	{#if isEditing}
		<form id="delete-form" method="POST" action="?/delete">
			<input type="hidden" name="entryId" value={data.entry?.id} />
		</form>
	{/if}
</main>

<!-- Delete confirmation dialog -->
<ConfirmDialog
	bind:open={showDeleteDialog}
	title="Supprimer cette entree ?"
	description="Cette action est irreversible. L'entree du {formatDateLong(
		data.entryDate
	)} sera definitivement supprimee."
	confirmLabel={lore.actions.delete}
	variant="destructive"
	onConfirm={handleDeleteConfirm}
/>
