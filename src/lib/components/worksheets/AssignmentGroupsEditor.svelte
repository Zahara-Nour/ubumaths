<!--
	Groupes d'une distribution de fiche (ADR 0054, points 6 à 8)
	=============================================================

	Par défaut, une distribution n'a pas de groupe : tous les élèves reçoivent le réglage de la
	distribution. « Différencier par groupes » recopie les groupes de la classe ; le prof les ajuste
	ensuite pour cette distribution seulement : nom, déclinaison, guidage, élèves (un élève coché
	dans un autre groupe en change). Les élèves sans groupe forment le reste de la classe.

	⚠️ Écran de prof seulement : le nom d'un groupe n'est jamais montré à un élève.

	Props :
	- classId : la classe visée (une seule)
	- tracks : déclinaisons de la fiche ; menu dès une déclinaison nommée
	- rest : réglage du reste de la classe (celui que prend un groupe recopié ou ajouté)
	- groups : les groupes en cours d'édition (bindable)
	- disabled
-->
<script lang="ts">
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { Loader2, Plus, Trash2, UsersRound } from '@lucide/svelte';
	import { GUIDANCE_LEVEL_ITEMS, readGuidanceLevel } from '#lib/worksheets/worksheet-copy.ts';
	import {
		assignableTrackItems,
		type AssignmentTrack,
		type ClassStudent
	} from '#lib/worksheets/assignment-track.ts';
	import {
		GROUP_DRAFT_NAME_MAX,
		GROUP_DRAFTS_MAX,
		addGroup,
		copyClassGroups,
		groupKeyOf,
		moveStudent,
		restStudentIds,
		type ClassGroupSource,
		type GroupDraft,
		type RestSetting
	} from '#lib/worksheets/assignment-groups-draft.ts';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface Props {
		classId: string;
		tracks?: AssignmentTrack[];
		rest: RestSetting;
		groups: GroupDraft[];
		disabled?: boolean;
	}

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { classId, tracks = [], rest, groups = $bindable(), disabled = false }: Props = $props();

	/** Élèves actifs de la classe, lus à la demande */
	let students = $state<ClassStudent[]>([]);
	let studentsOf = $state<string | null>(null);
	let loading = $state(false);

	let trackItems = $derived(assignableTrackItems(tracks));
	let studentIds = $derived(students.map((s) => s.id));
	let restCount = $derived(restStudentIds(groups, studentIds).length);
	let nameOfGroup = $derived(new Map(groups.map((g) => [g.key, g.name.trim() || 'sans nom'])));

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	// Les élèves de la classe, dès qu'il y a des groupes à remplir (et à chaque changement de classe)
	$effect(() => {
		if (groups.length > 0 && studentsOf !== classId) void loadStudents(classId);
	});

	function studentName(student: ClassStudent): string {
		return [student.firstname, student.lastname].filter(Boolean).join(' ');
	}

	async function fetchJson<T>(url: string): Promise<T> {
		const response = await fetch(url);
		const body = (await response.json().catch(() => ({}))) as T & { message?: string };
		if (!response.ok) throw new Error(body.message ?? 'Lecture impossible');
		return body;
	}

	async function loadStudents(id: string): Promise<ClassStudent[]> {
		studentsOf = id;
		try {
			const body = await fetchJson<{ students?: ClassStudent[] }>(`/api/classes/${id}/students`);
			if (studentsOf === id) students = body.students ?? [];
			return body.students ?? [];
		} catch (err) {
			studentsOf = null;
			toaster.error(err instanceof Error ? err.message : 'Élèves de la classe illisibles');
			return [];
		}
	}

	/** Recopie les groupes de la classe ; sans groupe dans la classe, un premier groupe vide */
	async function differentiate(): Promise<void> {
		loading = true;
		try {
			const [classStudents, body] = await Promise.all([
				loadStudents(classId),
				fetchJson<{ groups?: ClassGroupSource[] }>(`/api/classes/${classId}/groups`)
			]);
			const copied = copyClassGroups(
				body.groups ?? [],
				rest,
				classStudents.map((s) => s.id)
			);
			if (copied.length === 0) {
				toaster.info('Cette classe n’a pas encore de groupe : un premier groupe est créé ici.');
				groups = addGroup([], rest);
			} else {
				groups = copied;
			}
		} catch (err) {
			toaster.error(err instanceof Error ? err.message : 'Groupes de la classe illisibles');
		} finally {
			loading = false;
		}
	}

	function toggle(groupKey: string, studentId: string, checked: boolean): void {
		const current = groupKeyOf(groups, studentId);
		if (checked) groups = moveStudent(groups, studentId, groupKey);
		else if (current === groupKey) groups = moveStudent(groups, studentId, null);
	}

	function removeGroup(key: string): void {
		groups = groups.filter((g) => g.key !== key);
	}

	function setTrack(key: string, trackId: string): void {
		groups = groups.map((g) => (g.key === key ? { ...g, worksheet_track_id: trackId } : g));
	}

	function setGuidance(key: string, level: string): void {
		groups = groups.map((g) =>
			g.key === key ? { ...g, guidance_level: readGuidanceLevel(level) } : g
		);
	}

	function setName(key: string, name: string): void {
		groups = groups.map((g) => (g.key === key ? { ...g, name } : g));
	}
</script>

<div class="space-y-3 rounded-md border p-3">
	<div class="flex flex-wrap items-center justify-between gap-2">
		<Label class="flex items-center gap-2">
			<UsersRound class="h-4 w-4" />
			Groupes
		</Label>
		{#if groups.length === 0}
			<Button
				type="button"
				size="sm"
				variant="outline"
				onclick={() => void differentiate()}
				disabled={disabled || loading || !rest.worksheet_track_id}
			>
				{#if loading}
					<Loader2 class="mr-2 h-4 w-4 animate-spin" />
				{/if}
				Différencier par groupes
			</Button>
		{:else}
			<Button type="button" size="sm" variant="ghost" onclick={() => (groups = [])} {disabled}>
				Ne plus différencier
			</Button>
		{/if}
	</div>

	{#if groups.length === 0 && !rest.worksheet_track_id}
		<p class="text-xs text-destructive">
			Déclinaisons de la fiche illisibles : rechargez la page pour différencier par groupes.
		</p>
	{:else if groups.length === 0}
		<p class="text-xs text-muted-foreground">
			Tous les élèves reçoivent le réglage ci-dessus. « Différencier par groupes » recopie les
			groupes de la classe ; vous les ajustez ensuite pour cette distribution seulement.
		</p>
	{:else}
		{#each groups as group (group.key)}
			<div class="space-y-2 rounded-md bg-muted/40 p-3">
				<div class="flex items-center gap-2">
					<Input
						value={group.name}
						oninput={(event) => setName(group.key, event.currentTarget.value)}
						maxlength={GROUP_DRAFT_NAME_MAX}
						aria-label="Nom du groupe"
						{disabled}
					/>
					<Button
						type="button"
						size="icon"
						variant="ghost"
						onclick={() => removeGroup(group.key)}
						aria-label={`Supprimer le groupe ${group.name}`}
						{disabled}
					>
						<Trash2 class="h-4 w-4" />
					</Button>
				</div>
				<div class="grid gap-2 sm:grid-cols-2">
					{#if trackItems.length > 0}
						<MySelect
							type="single"
							value={group.worksheet_track_id}
							onValueChange={(value) => setTrack(group.key, value)}
							items={trackItems}
							triggerAriaLabel={`Déclinaison du groupe ${group.name}`}
							{disabled}
						/>
					{/if}
					<MySelect
						type="single"
						value={group.guidance_level}
						onValueChange={(value) => setGuidance(group.key, value)}
						items={GUIDANCE_LEVEL_ITEMS}
						triggerAriaLabel={`Niveau de guidage du groupe ${group.name}`}
						{disabled}
					/>
				</div>
				{#if students.length > 0}
					<div class="grid gap-1 sm:grid-cols-2 lg:grid-cols-3">
						{#each students as student (student.id)}
							{@const other = groupKeyOf(groups, student.id)}
							<MyCheckbox
								checked={other === group.key}
								onchange={(checked) => toggle(group.key, student.id, checked)}
								label={other && other !== group.key
									? `${studentName(student)} (${nameOfGroup.get(other)})`
									: studentName(student)}
								{disabled}
							/>
						{/each}
					</div>
				{:else if studentsOf === classId}
					<p class="text-xs text-muted-foreground">Aucun élève dans la classe.</p>
				{/if}
			</div>
		{/each}

		<div class="flex flex-wrap items-center justify-between gap-2">
			<Button
				type="button"
				size="sm"
				variant="outline"
				onclick={() => (groups = addGroup(groups, rest))}
				disabled={disabled || groups.length >= GROUP_DRAFTS_MAX}
			>
				<Plus class="mr-1 h-4 w-4" />
				Ajouter un groupe
			</Button>
			<p class="text-xs text-muted-foreground">
				Reste de la classe : {restCount}
				{restCount > 1 ? 'élèves' : 'élève'} (réglage ci-dessus).
			</p>
		</div>
		<p class="text-xs text-muted-foreground">
			Les élèves ne voient jamais le nom de leur groupe. Ces groupes ne valent que pour cette
			distribution : les groupes de la classe ne changent pas.
		</p>
	{/if}
</div>
