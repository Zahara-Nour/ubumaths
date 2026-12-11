<!--
  Carte « Groupes » d'une classe (ADR 0054, points 1 à 3)
  ========================================================

  Le professeur crée, renomme et supprime les groupes de référence de la classe (« Autonomes »,
  « Besoin d'aide »), et y coche des élèves. Un élève est dans un groupe au plus : coché dans un
  autre, il en change. Les élèves sans groupe forment « le reste de la classe ». Les distributions
  déjà créées ne bougent pas (elles recopient les groupes à la demande, PR 3).

  ⚠️ Écran de prof seulement : le nom d'un groupe n'est jamais montré à un élève.
-->
<script lang="ts">
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';
	import { Pencil, Trash2, Users, Plus } from '@lucide/svelte';

	// ==========================================================================
	// TYPES
	// ==========================================================================

	interface GroupStudent {
		id: string;
		name: string;
	}

	interface Group {
		id: string;
		name: string;
		studentIds: string[];
	}

	interface Props {
		classId: string;
		className: string;
		students: GroupStudent[];
		groups: Group[];
	}

	// ==========================================================================
	// CONSTANTS
	// ==========================================================================

	const NAME_MAX = 40;
	const GROUPS_MAX = 12;

	// ==========================================================================
	// VARIABLES
	// ==========================================================================

	let { classId, className, students, groups }: Props = $props();

	let newName = $state('');
	let busy = $state(false);

	/** Groupe dont on coche les élèves, et la sélection en cours */
	let editingMembersOf = $state<string | null>(null);
	let selected = $state<Set<string>>(new Set());

	/** Groupe en cours de renommage */
	let renamingId = $state<string | null>(null);
	let renameValue = $state('');

	/** Groupe à supprimer (fenêtre de confirmation) */
	let groupToDelete = $state<Group | null>(null);
	let deleteDialogOpen = $state(false);

	const nameById = $derived(new Map(students.map((s) => [s.id, s.name])));

	/** Groupe actuel de chaque élève affiché */
	const groupOf = $derived(
		new Map(groups.flatMap((group) => group.studentIds.map((id) => [id, group] as const)))
	);

	/** Élèves affichés de chaque groupe (le mode test masque certains comptes) */
	function visibleMembers(group: Group): GroupStudent[] {
		return group.studentIds
			.filter((id) => nameById.has(id))
			.map((id) => ({ id, name: nameById.get(id) ?? '' }))
			.sort((a, b) => a.name.localeCompare(b.name, 'fr'));
	}

	const restCount = $derived(students.filter((s) => !groupOf.has(s.id)).length);

	// ==========================================================================
	// FUNCTIONS
	// ==========================================================================

	async function run(action: string, fields: Record<string, string>) {
		const body = new FormData();
		for (const [key, value] of Object.entries(fields)) body.append(key, value);
		busy = true;
		try {
			const outcome = await submitAction<Record<string, unknown>>(action, body);
			if (!outcome.ok) {
				toaster.error(outcome.message);
				return null;
			}
			await refreshPageData();
			return outcome.data ?? {};
		} finally {
			busy = false;
		}
	}

	async function createGroup(event: SubmitEvent) {
		event.preventDefault();
		const name = newName.trim();
		if (!name) return;
		const done = await run('?/createGroup', { classId, name });
		if (done) {
			newName = '';
			toaster.success(`Groupe « ${name} » créé`);
		}
	}

	function startRename(group: Group) {
		renamingId = group.id;
		renameValue = group.name;
	}

	async function saveRename(event: SubmitEvent, group: Group) {
		event.preventDefault();
		const name = renameValue.trim();
		if (!name || name === group.name) {
			renamingId = null;
			return;
		}
		const done = await run('?/renameGroup', { groupId: group.id, name });
		if (done) {
			renamingId = null;
			toaster.success(`Groupe renommé en « ${name} »`);
		}
	}

	function askDelete(group: Group) {
		groupToDelete = group;
		deleteDialogOpen = true;
	}

	async function confirmDelete() {
		const group = groupToDelete;
		if (!group) return;
		const done = await run('?/deleteGroup', { groupId: group.id });
		if (done) toaster.success(`Groupe « ${group.name} » supprimé`);
		groupToDelete = null;
	}

	function startMembers(group: Group) {
		editingMembersOf = group.id;
		selected = new Set(group.studentIds.filter((id) => nameById.has(id)));
	}

	function toggle(studentId: string, checked: boolean) {
		selected = checked
			? new Set([...selected, studentId])
			: new Set([...selected].filter((id) => id !== studentId));
	}

	async function saveMembers(group: Group) {
		// Les comptes masqués (mode test) restent dans le groupe : on ne retire que ce qu'on voit.
		const hidden = group.studentIds.filter((id) => !nameById.has(id));
		const done = await run('?/setGroupMembers', {
			groupId: group.id,
			studentIds: [...selected, ...hidden].join(',')
		});
		if (!done) return;
		editingMembersOf = null;
		const moved = Array.isArray(done.moved)
			? (done.moved as { studentId: string; previousGroupName: string }[])
			: [];
		if (moved.length === 0) {
			toaster.success(`Groupe « ${group.name} » enregistré`);
			return;
		}
		const lines = moved.map(
			(m) =>
				`${nameById.get(m.studentId) ?? 'Un élève'} passe de ${m.previousGroupName} à ${group.name}`
		);
		toaster.success(lines.join(' · '));
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="flex items-center gap-2">
			Groupes
			<Badge variant="secondary">{groups.length}</Badge>
		</Card.Title>
		<Card.Description>
			Des groupes de référence pour {className}, à recopier dans une fiche distribuée pour la
			différencier. Un élève est dans un groupe au plus ; les élèves ne voient jamais le nom d’un
			groupe.
		</Card.Description>
	</Card.Header>
	<Card.Content class="space-y-4">
		{#if groups.length === 0}
			<p class="text-sm text-muted-foreground">Aucun groupe dans cette classe.</p>
		{:else}
			<ul class="divide-y divide-border">
				{#each groups as group (group.id)}
					{@const members = visibleMembers(group)}
					<li class="space-y-2 py-3">
						<div class="flex flex-wrap items-center justify-between gap-2">
							{#if renamingId === group.id}
								<form class="flex items-center gap-2" onsubmit={(e) => saveRename(e, group)}>
									<Input
										class="h-8 w-56"
										aria-label="Nouveau nom du groupe"
										maxlength={NAME_MAX}
										bind:value={renameValue}
									/>
									<Button size="sm" type="submit" disabled={busy}>Enregistrer</Button>
									<Button size="sm" variant="ghost" onclick={() => (renamingId = null)}>
										Annuler
									</Button>
								</form>
							{:else}
								<p class="font-medium text-foreground">
									{group.name}
									<span class="ml-1 text-sm font-normal text-muted-foreground">
										({members.length} élève{members.length > 1 ? 's' : ''})
									</span>
								</p>
							{/if}
							<div class="flex items-center gap-1">
								<Button
									size="sm"
									variant="outline"
									onclick={() => startMembers(group)}
									disabled={busy}
								>
									<Users class="mr-1 h-3.5 w-3.5" /> Élèves
								</Button>
								<Button
									size="sm"
									variant="ghost"
									title="Renommer le groupe"
									aria-label="Renommer le groupe {group.name}"
									onclick={() => startRename(group)}
									disabled={busy}
								>
									<Pencil class="h-3.5 w-3.5" />
								</Button>
								<Button
									size="sm"
									variant="ghost"
									title="Supprimer le groupe"
									aria-label="Supprimer le groupe {group.name}"
									onclick={() => askDelete(group)}
									disabled={busy}
								>
									<Trash2 class="h-3.5 w-3.5" />
								</Button>
							</div>
						</div>

						{#if editingMembersOf === group.id}
							<div class="space-y-3 rounded-md border border-border p-3">
								{#if students.length === 0}
									<p class="text-sm text-muted-foreground">Aucun élève dans la classe.</p>
								{:else}
									<div class="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
										{#each students as student (student.id)}
											{@const other = groupOf.get(student.id)}
											<MyCheckbox
												checked={selected.has(student.id)}
												onchange={(checked) => toggle(student.id, checked)}
												label={other && other.id !== group.id
													? `${student.name} (${other.name})`
													: student.name}
											/>
										{/each}
									</div>
								{/if}
								<div class="flex gap-2">
									<Button size="sm" onclick={() => saveMembers(group)} disabled={busy}>
										Enregistrer
									</Button>
									<Button size="sm" variant="ghost" onclick={() => (editingMembersOf = null)}>
										Annuler
									</Button>
								</div>
							</div>
						{:else if members.length > 0}
							<p class="text-sm text-muted-foreground">
								{members.map((m) => m.name).join(', ')}
							</p>
						{/if}
					</li>
				{/each}
			</ul>
			<p class="text-sm text-muted-foreground">
				Reste de la classe : {restCount} élève{restCount > 1 ? 's' : ''}.
			</p>
		{/if}

		{#if groups.length < GROUPS_MAX}
			<form class="flex flex-wrap items-center gap-2" onsubmit={createGroup}>
				<Input
					class="h-9 w-64"
					placeholder="Nom du groupe (ex. Autonomes)"
					aria-label="Nom du nouveau groupe"
					maxlength={NAME_MAX}
					bind:value={newName}
				/>
				<Button size="sm" type="submit" disabled={busy || newName.trim() === ''}>
					<Plus class="mr-1 h-3.5 w-3.5" /> Créer un groupe
				</Button>
			</form>
		{:else}
			<p class="text-sm text-muted-foreground">{GROUPS_MAX} groupes au plus par classe.</p>
		{/if}
	</Card.Content>
</Card.Root>

<ConfirmDialog
	bind:open={deleteDialogOpen}
	title={`Supprimer le groupe « ${groupToDelete?.name ?? ''} » ?`}
	description="Ses élèves rejoignent le reste de la classe. Les fiches déjà distribuées ne changent pas."
	confirmLabel="Supprimer le groupe"
	variant="destructive"
	onConfirm={confirmDelete}
/>
