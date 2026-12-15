<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import * as Card from '#lib/components/ui/card/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Users, Check, X } from '@lucide/svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { submitAction, refreshPageData } from '#lib/utils/form-action.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	let selectedClassIds = $state<string[]>([]);
	let selectedStudentIds = $state<string[]>([]);
	let isSubmitting = $state(false);

	let selectedCount = $derived(selectedClassIds.length + selectedStudentIds.length);

	function setClassSelected(classId: string, isChecked: boolean) {
		const others = selectedClassIds.filter((id) => id !== classId);
		selectedClassIds = isChecked ? [...others, classId] : others;
	}

	function setStudentSelected(studentId: string, isChecked: boolean) {
		const others = selectedStudentIds.filter((id) => id !== studentId);
		selectedStudentIds = isChecked ? [...others, studentId] : others;
	}

	function plural(count: number, word: string): string {
		return `${count} ${word}${count > 1 ? 's' : ''}`;
	}

	async function handleAssign() {
		if (selectedCount === 0) {
			toaster.error(
				`Sélectionnez au moins un ${lore.entities.class} ou un ${lore.entities.student}`
			);
			return;
		}

		isSubmitting = true;

		try {
			const form = new FormData();
			form.append('class_ids', JSON.stringify(selectedClassIds));
			form.append('student_ids', JSON.stringify(selectedStudentIds));

			const outcome = await submitAction('?/assign', form);

			if (!outcome.ok) {
				toaster.error(outcome.message);
				// Déjà donné depuis un autre onglet : la liste affichée est périmée
				await refreshPageData();
				return;
			}

			const classCount = Number(outcome.data?.classCount ?? 0);
			const studentCount = Number(outcome.data?.studentCount ?? 0);
			const alreadyCovered = Number(outcome.data?.alreadyCoveredCount ?? 0);
			const targets = [
				classCount > 0 ? plural(classCount, lore.entities.class) : '',
				studentCount > 0 ? plural(studentCount, lore.entities.student) : ''
			].filter(Boolean);
			toaster.success(`Contrôle assigné à ${targets.join(' et ')}`);
			if (alreadyCovered > 0) {
				toaster.info(
					alreadyCovered > 1
						? `${alreadyCovered} ${lore.entities.student}s l'avaient déjà par leur ${lore.entities.class} : pas ajoutés`
						: `1 ${lore.entities.student} l'avait déjà par son ${lore.entities.class} : pas ajouté`
				);
			}
			selectedClassIds = [];
			selectedStudentIds = [];
			await refreshPageData();
		} finally {
			isSubmitting = false;
		}
	}

	async function handleUnassign(assignmentId: string) {
		if (!confirm('Supprimer cette assignation ?')) return;

		const form = new FormData();
		form.append('assignment_id', assignmentId);

		const outcome = await submitAction('?/unassign', form);

		if (!outcome.ok) {
			toaster.error(outcome.message);
			return;
		}

		toaster.success('Assignation supprimée');
		await refreshPageData();
	}
</script>

<svelte:head>
	<title>Assigner le contrôle | Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-5xl px-4 py-8">
	<!-- Header -->
	<div class="mb-8">
		<BackLink href="/dashboard/teacher/assessments" label="Retour aux contrôles" />
		<div>
			<h1 class="text-3xl font-bold tracking-tight">Assigner le contrôle</h1>
			<p class="mt-2 text-muted-foreground">{data.evaluation.series.title}</p>
		</div>
	</div>

	<div class="grid items-start gap-6 lg:grid-cols-2">
		<!-- Choix des destinataires : classes entières et/ou élèves -->
		<div class="space-y-6">
			<!-- Available Classes -->
			<Card.Root>
				<Card.Header>
					<Card.Title>Vos {lore.entities.class}s</Card.Title>
					<Card.Description>Tout le {lore.entities.class} reçoit le contrôle</Card.Description>
				</Card.Header>
				<Card.Content>
					{#if data.classes.length === 0}
						<div class="py-12 text-center text-muted-foreground">
							<Users class="mx-auto mb-3 h-12 w-12 opacity-50" />
							<p>Aucun {lore.entities.class} trouvé</p>
						</div>
					{:else}
						<div class="space-y-3">
							{#each data.classes as classData (classData.id)}
								<!-- Ligne entière : la case et son libellé (nom, effectif) ; plus de case à
							     cocher imbriquée dans un bouton (HTML invalide, double activation) -->
								<div
									class="flex w-full items-center justify-between rounded-lg border p-4 transition-colors hover:bg-accent/50"
								>
									<MyCheckbox
										checked={selectedClassIds.includes(classData.id)}
										onchange={(isChecked) => setClassSelected(classData.id, isChecked)}
										aria-label="Sélectionner le {lore.entities.class} {classData.name}"
									>
										<span class="block">
											<span class="block font-medium">{classData.name}</span>
											<span class="block text-sm text-muted-foreground">
												{classData.student_count}
												{lore.entities.student}{classData.student_count > 1 ? 's' : ''}
											</span>
										</span>
									</MyCheckbox>
									{#if classData.is_assigned}
										<Badge variant="secondary">
											<Check class="mr-1 h-3 w-3" />
											Déjà assignée
										</Badge>
									{/if}
								</div>
							{/each}
						</div>
					{/if}
				</Card.Content>
			</Card.Root>

			<!-- Élèves, rangés par classe (D23) -->
			<Card.Root>
				<Card.Header>
					<Card.Title>Des {lore.entities.student}s précis</Card.Title>
					<Card.Description>
						Pour un rattrapage ou un petit groupe : seuls les {lore.entities.student}s cochés le
						reçoivent
					</Card.Description>
				</Card.Header>
				<Card.Content>
					{#if data.studentGroups.length === 0}
						<p class="py-6 text-center text-sm text-muted-foreground">
							Aucun {lore.entities.student} dans vos {lore.entities.class}s
						</p>
					{:else}
						<div class="space-y-5">
							{#each data.studentGroups as group (group.id)}
								<section>
									<h3 class="mb-2 text-sm font-semibold text-muted-foreground">{group.name}</h3>
									<div class="grid gap-2 sm:grid-cols-2">
										{#each group.students as student (student.id)}
											<div
												class="flex items-center justify-between gap-2 rounded-lg border px-3 py-2"
											>
												{#if student.has_evaluation}
													<span class="text-sm text-muted-foreground">
														{student.firstname}
														{student.lastname ?? ''}
													</span>
													<Badge variant="secondary">
														<Check class="mr-1 h-3 w-3" />
														L'a déjà
													</Badge>
												{:else}
													<MyCheckbox
														checked={selectedStudentIds.includes(student.id)}
														onchange={(isChecked) => setStudentSelected(student.id, isChecked)}
														aria-label="Sélectionner {student.firstname} {student.lastname ?? ''}"
													>
														<span class="text-sm">
															{student.firstname}
															{student.lastname ?? ''}
														</span>
													</MyCheckbox>
												{/if}
											</div>
										{/each}
									</div>
								</section>
							{/each}
						</div>
					{/if}
				</Card.Content>
			</Card.Root>

			<Button onclick={handleAssign} disabled={selectedCount === 0 || isSubmitting} class="w-full">
				Assigner {selectedCount > 0 ? `(${selectedCount})` : ''}
			</Button>
		</div>

		<!-- Current Assignments -->
		<Card.Root>
			<Card.Header>
				<Card.Title>Assignations Actuelles</Card.Title>
				<Card.Description>
					{data.existingAssignments.length} assignation{data.existingAssignments.length > 1
						? 's'
						: ''}
				</Card.Description>
			</Card.Header>
			<Card.Content>
				{#if data.existingAssignments.length === 0}
					<div class="py-12 text-center text-muted-foreground">
						<p>Aucune assignation</p>
						<p class="mt-2 text-sm">
							Cochez un {lore.entities.class} ou des {lore.entities.student}s pour commencer
						</p>
					</div>
				{:else}
					<div class="space-y-3">
						{#each data.existingAssignments as assignment (assignment.id)}
							<div class="flex items-center justify-between rounded-lg border bg-accent/20 p-4">
								<div>
									{#if assignment.class_id}
										<div class="font-medium">{assignment.class?.name || lore.entities.class}</div>
										<div class="text-sm text-muted-foreground">{lore.entities.class} entier</div>
									{:else if assignment.student_id}
										<div class="font-medium">
											{assignment.student?.firstname}
											{assignment.student?.lastname}
										</div>
										<div class="text-sm text-muted-foreground">
											{lore.entities.student} individuel
										</div>
									{/if}
								</div>
								<Button variant="ghost" size="icon" onclick={() => handleUnassign(assignment.id)}>
									<X class="h-4 w-4" />
								</Button>
							</div>
						{/each}
					</div>
				{/if}
			</Card.Content>
		</Card.Root>
	</div>
</div>
