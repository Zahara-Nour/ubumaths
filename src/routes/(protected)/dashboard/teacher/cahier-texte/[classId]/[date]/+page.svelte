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

	import { onDestroy } from 'svelte';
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
		Plus
	} from '@lucide/svelte';
	import type { PageData, ActionData } from './$types';
	import ProgrammePointLabel from '#lib/components/programme/ProgrammePointLabel.svelte';
	import {
		extractPointIds,
		extractResourceReferences,
		referenceKey
	} from '#lib/resources/references.ts';
	import type { PointsByReference } from '#lib/extensions/reference-points-extension.ts';
	import type { CatalogPoint, PointCatalog } from '#lib/curriculum/point-catalog.ts';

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
		// Ses pastilles quittent le bilan avec lui.
		readEditorsText();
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

	// --- Programme travaillé : bilan en lecture seule --------------------------
	/**
	 * Le TEXTE fait foi (décision 3) : un point est travaillé quand une pastille
	 * `[[point:…]]` le cite, ou qu'une ressource citée l'apporte. Plus de case.
	 *
	 * Les pastilles entrent dans le bilan dès la frappe (relues dans les
	 * éditeurs) ; les points des ressources sont ceux du dernier calcul du
	 * serveur, refait après une pause de frappe quand les références changent
	 * (PR 4), à l'enregistrement et à chaque activité ajoutée ou retirée.
	 */
	type CoverageOrigin = PageData['coverage'][number]['origins'][number];
	let serverCoverage = $state(initialData.coverage);
	// Calcul du serveur en échec : le bilan garde son dernier état, et le dit.
	let coverageStale = $state(initialData.coverageFailed);
	// Texte courant de la séance et des travaux, relu à chaque modification.
	let editorsText = $state(
		[lessonContent, ...initialData.homework.map((h) => h.content)].join('\n')
	);

	/** Le texte de la séance puis de chaque travail, tels que dans les éditeurs. */
	function editorContents(): string[] {
		return [
			editorText(lessonEditor, lessonContent),
			...homeworkItems.map((h) => editorText(homeworkEditors[h.key], h.content))
		];
	}

	function readEditorsText() {
		editorsText = editorContents().join('\n');
		scheduleCoverage();
	}

	// --- Pastilles automatiques et bilan après une pause de frappe (PR 4) -------
	/**
	 * Points apportés par chaque référence citée (dernier calcul du serveur),
	 * montrés en pastilles pointillées derrière la référence. `null` : pas de
	 * calcul, ou calcul en échec (E1) → aucune pastille automatique.
	 */
	let pointsByReference = $state<PointsByReference | null>(initialData.pointsByReference);

	/** Pause de frappe avant le calcul (A2). */
	const COVERAGE_PAUSE_MS = 1500;
	let coverageTimer: ReturnType<typeof setTimeout> | null = null;
	/** Références du dernier calcul demandé : on ne recalcule que si elles changent. */
	let computedSignature = referenceSignature(
		[lessonContent, ...initialData.homework.map((h) => h.content)].join('\n')
	);
	/** Seule la réponse au DERNIER calcul compte (une plus lente arriverait après). */
	let coverageRequest = 0;

	// Page quittée pendant la pause : pas de calcul pour une page disparue.
	onDestroy(() => {
		if (coverageTimer) clearTimeout(coverageTimer);
	});

	function referenceSignature(text: string): string {
		return extractResourceReferences(text).map(referenceKey).sort().join('|');
	}

	/**
	 * Après chaque modification : (re)lance l'attente. Le calcul ne part qu'à la
	 * fin d'une pause de frappe, et seulement si les références ont changé
	 * (taper une phrase ne lance rien ; les pastilles manuelles entrent dans le
	 * bilan sans le serveur).
	 */
	function scheduleCoverage() {
		if (coverageTimer) clearTimeout(coverageTimer);
		if (referenceSignature(editorsText) === computedSignature) return;
		coverageTimer = setTimeout(() => {
			coverageTimer = null;
			if (referenceSignature(editorsText) !== computedSignature) void refreshCoverage();
		}, COVERAGE_PAUSE_MS);
	}

	/** Points de l'arbre du niveau puis de la liste d'automatismes, une fois chacun. */
	let treePoints = $derived.by(() => {
		const out = new Map<string, { name: string; archived: boolean; notion: string }>();
		for (const branch of [...data.curriculumTree, ...data.automatismesTree]) {
			for (const notion of branch.notions) {
				for (const p of notion.points) {
					if (!out.has(p.id)) {
						out.set(p.id, { name: p.name, archived: p.archived_at !== null, notion: notion.name });
					}
				}
			}
		}
		return out;
	});

	/** Catalogue des pastilles pour les éditeurs (`[[point:`, intitulés actuels). */
	let pointCatalog = $derived<PointCatalog>({
		points: [
			...catalogPoints(data.curriculumTree, 'niveau'),
			...catalogPoints(data.automatismesTree, 'automatismes')
		],
		chapterPoints: data.chapterPoints,
		autoPointIds: serverCoverage
			.filter((c) => c.origins.some((o) => o.kind !== 'pastille'))
			.map((c) => c.pointId)
	});

	function catalogPoints(
		tree: PageData['curriculumTree'],
		group: CatalogPoint['group']
	): CatalogPoint[] {
		return tree.flatMap((b) =>
			b.notions.flatMap((n) =>
				n.points.map((p) => ({
					id: p.id,
					name: p.name,
					archived: p.archived_at !== null,
					group,
					notion: n.name
				}))
			)
		);
	}

	/** Point → origines : ressources du serveur, pastilles du texte courant. */
	let bilan = $derived.by(() => {
		const out = new Map<string, CoverageOrigin[]>();
		for (const c of serverCoverage) {
			const fromResources = c.origins.filter((o) => o.kind !== 'pastille');
			if (fromResources.length > 0) out.set(c.pointId, fromResources);
		}
		for (const id of extractPointIds(editorsText)) {
			const point = treePoints.get(id);
			// Archivé ou introuvable : la pastille reste, le point ne compte pas.
			if (!point || point.archived) continue;
			out.set(id, [{ kind: 'pastille' }, ...(out.get(id) ?? [])]);
		}
		return out;
	});

	/** Le bilan rangé branche › notion, dans l'ordre du programme. */
	let bilanTree = $derived.by(() => {
		const shown = new Set<string>();
		return [...data.curriculumTree, ...data.automatismesTree]
			.map((branch) => ({
				id: branch.id,
				name: branch.name,
				notions: branch.notions
					.map((notion) => ({
						id: notion.id,
						name: notion.name,
						points: notion.points.filter((p) => {
							if (!bilan.has(p.id) || shown.has(p.id)) return false;
							shown.add(p.id);
							return true;
						})
					}))
					.filter((notion) => notion.points.length > 0)
			}))
			.filter((branch) => branch.notions.length > 0);
	});

	// Seuls les points de l'arbre comptent (un ancien point hors arbre ne gonfle
	// pas le total).
	let coveredCount = $derived(
		bilanTree.reduce((n, b) => n + b.notions.reduce((m, nn) => m + nn.points.length, 0), 0)
	);

	function originText(origin: CoverageOrigin): string {
		return origin.kind === 'pastille' ? 'pastille' : origin.label;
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

	/**
	 * Bilan et pastilles automatiques, calculés à blanc sur le texte des
	 * éditeurs (A3 : rien n'est écrit ; l'enregistrement réconcilie). Après une
	 * pause de frappe, un enregistrement, une activité ajoutée ou retirée.
	 */
	async function refreshCoverage() {
		const contents = editorContents();
		computedSignature = referenceSignature(contents.join('\n'));
		const request = ++coverageRequest;
		try {
			const res = await fetch('/api/teacher/curriculum/coverage/preview', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					class_id: data.classData.id,
					entry_id: data.entry?.id ?? null,
					contents
				})
			});
			if (request !== coverageRequest) return;
			if (!res.ok) {
				coverageFailedNow();
				return;
			}
			const body = await res.json();
			if (request !== coverageRequest) return;
			serverCoverage = body.coverage ?? [];
			pointsByReference = body.pointsByReference ?? null;
			coverageStale = false;
		} catch {
			if (request !== coverageRequest) return;
			coverageFailedNow();
		}
	}

	/**
	 * Calcul en échec (E1) : bilan « non à jour », pas de pastille automatique,
	 * et la prochaine pause de frappe relance le calcul (revue de la PR 4).
	 */
	function coverageFailedNow() {
		coverageStale = true;
		pointsByReference = null;
		computedSignature = '';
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
				// serveur recalcule à chaque enregistrement. `serverCoverage` est un
				// `$state` figé à l'initialisation : sans cette relance, le bilan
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
			<!-- Séance neuve : les activités choisies avant enregistrement voyagent
			     avec la création. -->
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
						{pointCatalog}
						referencePoints={pointsByReference}
						onchange={readEditorsText}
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
								{pointCatalog}
								referencePoints={pointsByReference}
								onchange={readEditorsText}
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
					Les points écrits en pastille (<code>[[point:</code>) et ceux qu'apportent les ressources
					citées, avec leur origine.
					{#if coveredCount > 0}
						<span class="font-medium text-foreground">
							{coveredCount} point{coveredCount > 1 ? 's' : ''}.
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

				{#if coverageStale}
					<p class="mb-3 text-sm text-muted-foreground">
						Bilan non à jour : il sera recalculé au prochain enregistrement.
					</p>
				{/if}
				{#if bilanTree.length === 0}
					<p class="text-sm text-muted-foreground">Aucun point du programme dans cette séance.</p>
				{:else}
					<div class="space-y-4">
						{#each bilanTree as branch (branch.id)}
							<section>
								<h3 class="text-sm font-semibold">{branch.name}</h3>
								{#each branch.notions as notion (notion.id)}
									<div class="mt-1 pl-3">
										<p class="text-sm text-muted-foreground">{notion.name}</p>
										<ul class="mt-1 space-y-1 pl-3">
											{#each notion.points as point (point.id)}
												<li class="flex flex-wrap items-center gap-x-2 text-sm">
													<ProgrammePointLabel {point} />
													<span class="text-xs text-muted-foreground">
														— {(bilan.get(point.id) ?? []).map(originText).join(' · ')}
													</span>
												</li>
											{/each}
										</ul>
									</div>
								{/each}
							</section>
						{/each}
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
