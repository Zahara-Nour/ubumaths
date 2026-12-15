<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { refreshAll } from '$app/navigation';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import ConfirmDialog from '#lib/components/ui/confirm-dialog/ConfirmDialog.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatUserError } from '#lib/utils/errors.ts';
	import { formatDeadlineFull } from '#lib/utils/dates.ts';
	import { Users, User, Globe, X, Calendar } from '@lucide/svelte';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	// State for student assignment
	let selectedStudents = $state<string[]>([]);
	let studentDeadline = $state<string>('');
	let studentNotes = $state<string>('');

	// Loading state
	let loading = $state(false);
	let assignmentsLoading = $state(false);

	// Confirm dialog state
	let deleteDialogOpen = $state(false);
	let assignmentToDelete = $state<string | null>(null);

	/**
	 * Toggle student selection
	 */
	function toggleStudent(studentId: string) {
		if (selectedStudents.includes(studentId)) {
			selectedStudents = selectedStudents.filter((id) => id !== studentId);
		} else {
			selectedStudents = [...selectedStudents, studentId];
		}
	}

	/**
	 * Assign to selected students
	 */
	async function assignToStudents() {
		if (selectedStudents.length === 0) {
			toaster.error(`Sélectionnez au moins un ${lore.entities.student}`);
			return;
		}

		loading = true;

		try {
			const response = await fetch(`/api/exercises/${data.exercise.id}/assign`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({
					students: selectedStudents,
					optional_deadline: studentDeadline || null,
					notes: studentNotes || null
				})
			});

			const result = await response.json();

			if (!response.ok) {
				throw new Error(result.error || "Échec de l'assignation");
			}

			toaster.success(`${result.count} assignation(s) créée(s)`);

			// Reset form
			selectedStudents = [];
			studentDeadline = '';
			studentNotes = '';

			// Reload data
			await refreshAll();
		} catch (err) {
			toaster.error(formatUserError(err));
		} finally {
			loading = false;
		}
	}

	/**
	 * Confirm delete assignment
	 */
	function confirmDeleteAssignment(assignmentId: string) {
		assignmentToDelete = assignmentId;
		deleteDialogOpen = true;
	}

	/**
	 * Perform assignment deletion
	 */
	async function performDelete() {
		if (!assignmentToDelete) return;

		assignmentsLoading = true;

		try {
			const response = await fetch(`/api/exercises/assignments/${assignmentToDelete}`, {
				method: 'DELETE'
			});

			if (!response.ok) {
				const result = await response.json();
				throw new Error(result.error || 'Échec de la suppression');
			}

			toaster.success('Assignation supprimée');
			await refreshAll();
		} catch (err) {
			toaster.error(formatUserError(err));
		} finally {
			assignmentsLoading = false;
			assignmentToDelete = null;
		}
	}

	/**
	 * Get assignment type icon
	 */
	function getTypeIcon(type: string) {
		switch (type) {
			case 'student':
				return User;
			case 'class':
				return Users;
			case 'public':
				return Globe;
			default:
				return Users;
		}
	}
</script>

<svelte:head>
	<title>Donner la {lore.learning.exercise} - Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-7xl px-4 py-8">
	<!-- Header -->
	<div class="mb-8">
		<BackLink
			href={`/dashboard/teacher/contenu/exercices/${data.exercise.id}`}
			label={`Retour à la ${lore.learning.exercise}`}
		/>
		<div class="flex-1">
			<h1 class="text-3xl font-bold tracking-tight">Donner la {lore.learning.exercise}</h1>
			<p class="mt-2 text-muted-foreground">{data.exercise.title || '(Sans titre)'}</p>
		</div>
	</div>

	<div class="grid gap-6 lg:grid-cols-2">
		<!-- Assignment Creation Panel -->
		<div>
			<!-- Toute la classe : par le cahier de texte (ADR 0053 ; mon-travail PR 8, point 4) -->
			<p class="mb-4 text-sm text-muted-foreground" data-testid="donner-classe-par-le-cahier">
				Pour la donner à tout un {lore.entities.class.toLowerCase()} : « Ajouter au cahier de texte »
				sur sa page.
			</p>
			<Card.Root>
				<Card.Header>
					<Card.Title>Donner à des {lore.entities.student}s</Card.Title>
					<Card.Description>
						Sélectionnez les {lore.entities.student}s qui auront accès à cette {lore.learning
							.exercise}
					</Card.Description>
				</Card.Header>
				<Card.Content>
					<div class="space-y-4">
						<!-- Student selection -->
						<div>
							<Label class="mb-2 block text-sm font-medium">
								{lore.entities.student}s ({data.students.length} disponibles)
							</Label>
							{#if data.students.length === 0}
								<div class="rounded-md border border-dashed p-8 text-center text-muted-foreground">
									<Users class="mx-auto mb-2 h-8 w-8 opacity-50" />
									<p>Aucun {lore.entities.student} trouvé</p>
									<p class="mt-1 text-sm">
										Ajoutez des {lore.entities.student}s à vos {lore.entities.class}s
									</p>
								</div>
							{:else}
								<div class="max-h-60 overflow-y-auto rounded-md border">
									{#each data.students as student (student.id)}
										<label
											class="flex w-full cursor-pointer items-center gap-3 border-b p-3 text-left transition-colors last:border-b-0 hover:bg-accent"
										>
											<MyCheckbox
												checked={selectedStudents.includes(student.id)}
												onchange={() => toggleStudent(student.id)}
												aria-label="Sélectionner le {lore.entities.student} {student.full_name}"
											/>
											<div class="flex-1">
												<div class="font-medium">{student.full_name}</div>
												<div class="text-xs text-muted-foreground">{student.email}</div>
											</div>
										</label>
									{/each}
								</div>
							{/if}
						</div>

						<!-- Deadline -->
						<div>
							<Label for="student-deadline" class="mb-2 block text-sm font-medium">
								Échéance (optionnelle)
							</Label>
							<Input id="student-deadline" type="datetime-local" bind:value={studentDeadline} />
						</div>

						<!-- Notes -->
						<div>
							<Label for="student-notes" class="mb-2 block text-sm font-medium">
								Notes pour les {lore.entities.student}s
							</Label>
							<Textarea
								id="student-notes"
								bind:value={studentNotes}
								rows={3}
								placeholder="Instructions ou remarques..."
							/>
						</div>
					</div>
				</Card.Content>
				<Card.Footer>
					<Button
						onclick={assignToStudents}
						disabled={loading || selectedStudents.length === 0}
						class="w-full"
					>
						{loading
							? 'Assignation...'
							: `Donner à ${selectedStudents.length} ${lore.entities.student}(s)`}
					</Button>
				</Card.Footer>
			</Card.Root>
		</div>

		<!-- Current Assignments Panel -->
		<div>
			<Card.Root>
				<Card.Header>
					<Card.Title>Assignations actuelles</Card.Title>
					<Card.Description>
						{data.assignments.length} assignation{data.assignments.length > 1 ? 's' : ''}
					</Card.Description>
				</Card.Header>
				<Card.Content>
					{#if data.assignments.length === 0}
						<div class="py-12 text-center text-muted-foreground">
							<Users class="mx-auto mb-3 h-12 w-12 opacity-50" />
							<p class="font-medium">Aucune assignation</p>
							<p class="mt-2 text-sm">
								Sélectionnez des {lore.entities.student}s ou {lore.entities.class}s pour commencer
							</p>
						</div>
					{:else}
						<div class="space-y-3">
							{#each data.assignments as assignment (assignment.id)}
								{@const TypeIcon = getTypeIcon(assignment.assigned_to_type)}
								{@const stats = data.completionByAssignment[assignment.id]}
								<div class="rounded-lg border bg-accent/20 p-4">
									<div class="flex items-start justify-between gap-4">
										<div class="flex-1">
											<div class="flex items-center gap-2">
												<TypeIcon class="h-4 w-4 text-muted-foreground" />
												<div class="font-medium">{assignment.assigned_to_name}</div>
											</div>
											<div class="mt-1 flex items-center gap-2">
												<Badge variant="outline" class="text-xs">
													{assignment.assigned_to_type === 'student'
														? lore.entities.student
														: assignment.assigned_to_type === 'class'
															? lore.entities.class
															: 'Public'}
												</Badge>
												{#if assignment.optional_deadline}
													<div
														class="flex items-center gap-1 text-xs text-muted-foreground"
														title={formatDeadlineFull(assignment.optional_deadline)}
													>
														<Calendar class="h-3 w-3" />
														{formatDeadlineFull(assignment.optional_deadline)}
													</div>
												{/if}
											</div>
											{#if assignment.notes}
												<div class="mt-2 text-sm text-muted-foreground italic">
													"{assignment.notes}"
												</div>
											{/if}
											{#if stats && stats.total_target_students > 0}
												<!-- Complétion réelle de cette assignation : sans ça, le prof
													 assignait sans jamais savoir qui avait ouvert ni terminé. -->
												<div
													class="mt-2 flex flex-wrap items-center gap-3 text-xs text-muted-foreground"
												>
													<span class="tabular-nums">
														{stats.students_completed}/{stats.total_target_students} terminé{stats.students_completed >
														1
															? 's'
															: ''}
													</span>
													<span class="tabular-nums">
														{stats.students_viewed} ouvert{stats.students_viewed > 1 ? 's' : ''}
													</span>
													<div class="h-1.5 w-20 overflow-hidden rounded-full bg-muted">
														<div
															class="h-full rounded-full bg-primary"
															style="width: {Math.round(stats.completion_rate)}%"
														></div>
													</div>
												</div>
											{/if}
										</div>

										<Button
											variant="ghost"
											size="icon"
											onclick={() => confirmDeleteAssignment(assignment.id)}
											disabled={assignmentsLoading}
										>
											<X class="h-4 w-4" />
										</Button>
									</div>
								</div>
							{/each}
						</div>
					{/if}
				</Card.Content>
			</Card.Root>
		</div>
	</div>
</div>

<!-- Confirm Delete Dialog -->
<ConfirmDialog
	bind:open={deleteDialogOpen}
	title="Supprimer l'assignation"
	description="Êtes-vous sûr de vouloir supprimer cette assignation ? Cette action ne peut pas être annulée."
	confirmLabel={lore.actions.delete}
	variant="destructive"
	onConfirm={performDelete}
/>
