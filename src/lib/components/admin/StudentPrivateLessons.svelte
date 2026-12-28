<!--
	Passer un élève en cours particulier, sur sa fiche (chantier `parcours-inscription`, S3)
	========================================================================================

	Admin seulement. Le parent reçoit un lien ; rien ne change pour l'élève avant son accord (D7).
	D'ici là : « En attente du parent », Renvoyer, Annuler. Élève déjà dans une classe de cours
	particuliers : la rubrique ne propose qu'un identifiant, s'il n'en a pas. Elle se cache si aucune
	école n'est réglée pour eux.
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { z } from 'zod';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import StudentLoginId from '#lib/components/admin/StudentLoginId.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatGradeForDisplay, getGradeSelectItems } from '#lib/utils/grades.ts';
	import { GRADE_CODES } from '#lib/types/grades.ts';
	import { CLASS_NAME_MAX, defaultClassName } from '#lib/utils/private-lesson-class-name.ts';
	import { Loader2 } from '@lucide/svelte';

	let {
		studentId,
		firstname,
		grade: currentGrade,
		hasLoginId,
		onloginid
	}: {
		studentId: string;
		firstname: string | null;
		/** Niveau actuel, proposé d'office. */
		grade: string | null;
		hasLoginId: boolean;
		/** Un identifiant vient d'être créé : la fiche l'affiche. */
		onloginid: (loginId: string) => void;
	} = $props();

	// Types

	const stateSchema = z.object({
		school: z.object({ name: z.string(), hasSchoolYear: z.boolean() }).nullable(),
		alreadyIn: z.boolean(),
		classes: z.array(z.object({ id: z.string(), name: z.string() })),
		pending: z
			.object({
				parentEmail: z.string(),
				studentEmail: z.string().nullable(),
				grade: z.string(),
				targetClassId: z.string().nullable(),
				className: z.string().nullable(),
				expiresAt: z.string(),
				emailSentAt: z.string().nullable(),
				canResend: z.boolean()
			})
			.nullable(),
		emailSent: z.boolean().optional()
	});
	type TransferState = z.infer<typeof stateSchema>;

	// Constantes

	const FAILED = 'La demande n’a pas abouti.';
	const GRADE_ITEMS = getGradeSelectItems();
	/** Même valeur que `NEW_CLASS_CHOICE` (`validation/private-lessons.ts`). */
	const NEW_CLASS = 'new';

	// Variables

	let current = $state<TransferState | null>(null);
	let loadFailed = $state(false);
	let isBusy = $state(false);
	let isEditing = $state(false);
	let parentEmail = $state('');
	let grade = $state('');
	let targetClassId = $state(NEW_CLASS);
	/** null = pas touché : le nom suit le niveau. */
	let typedClassName = $state<string | null>(null);
	let studentEmail = $state('');

	const classItems = $derived([
		{ value: NEW_CLASS, label: 'Nouvelle classe' },
		...(current?.classes ?? []).map((c) => ({ value: c.id, label: c.name }))
	]);
	const newClassName = $derived(
		typedClassName ??
			defaultClassName(firstname ?? '', GRADE_CODES.find((g) => g === grade) ?? null)
	);
	const isExpired = $derived(
		!!current?.pending && new Date(current.pending.expiresAt).getTime() < Date.now()
	);

	// Functions

	function gradeLabel(code: string): string {
		const known = GRADE_CODES.find((g) => g === code);
		return known ? formatGradeForDisplay(known) : code;
	}

	function className(id: string | null, newName: string | null): string {
		if (!id) return newName ? `nouvelle classe «\u00a0${newName}\u00a0»` : 'nouvelle classe';
		return (
			current?.classes.find((c) => c.id === id)?.name ??
			'classe indisponible : une nouvelle sera créée'
		);
	}

	function formatDate(iso: string): string {
		return new Date(iso).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' });
	}

	/** Rend le nouvel état, ou `null` après avoir dit l'échec. */
	async function call(
		method: 'GET' | 'POST' | 'PATCH' | 'DELETE',
		body?: Record<string, string>
	): Promise<TransferState | null> {
		try {
			const response = await fetch(`/api/admin/users/${studentId}/private-lessons`, {
				method,
				...(body && {
					headers: { 'Content-Type': 'application/json' },
					body: JSON.stringify(body)
				})
			});
			const answer: unknown = await response.json().catch(() => null);
			if (!response.ok) {
				const message = z.object({ message: z.string() }).safeParse(answer);
				if (method !== 'GET') toaster.error(message.success ? message.data.message : FAILED);
				return null;
			}
			return stateSchema.parse(answer);
		} catch {
			if (method !== 'GET') toaster.error(FAILED);
			return null;
		}
	}

	async function load() {
		loadFailed = false;
		current = await call('GET');
		loadFailed = current === null;
	}

	function open() {
		parentEmail = '';
		studentEmail = '';
		targetClassId = NEW_CLASS;
		typedClassName = null;
		grade = GRADE_CODES.find((g) => g === currentGrade) ?? '';
		isEditing = true;
	}

	async function run(
		method: 'POST' | 'PATCH' | 'DELETE',
		body?: Record<string, string>
	): Promise<void> {
		if (isBusy) return;
		isBusy = true;
		const next = await call(method, body);
		isBusy = false;
		if (!next) {
			// Le parent a pu répondre entre-temps, ou la réponse se perdre : relire l'état.
			await load();
			return;
		}
		current = next;
		isEditing = false;
		if (method === 'DELETE') toaster.success('Demande annulée');
		else if (next.emailSent) toaster.success('Demande envoyée au parent');
		else toaster.error('Demande enregistrée, mais le courriel n’est pas parti : le renvoyer.');
	}

	function submit(event: SubmitEvent) {
		event.preventDefault();
		if (!grade) {
			toaster.error('Choisir un niveau.');
			return;
		}
		void run('POST', {
			parentEmail: parentEmail.trim(),
			grade,
			targetClassId,
			...(targetClassId === NEW_CLASS && { className: newClassName.trim() }),
			studentEmail: studentEmail.trim()
		});
	}

	onMount(load);
</script>

{#if loadFailed}
	<p class="text-sm text-muted-foreground">
		Cours particuliers : état illisible.
		<Button variant="link" size="sm" class="h-auto p-0" onclick={load}>Réessayer</Button>
	</p>
{:else if current?.school && current.alreadyIn && !current.pending}
	{#if !hasLoginId}
		<StudentLoginId {studentId} oncreated={onloginid} />
	{/if}
{:else if current?.school}
	<div class="space-y-2">
		<p class="text-sm font-medium text-muted-foreground">Cours particuliers</p>

		{#if current.pending}
			{@const pending = current.pending}
			<p class="text-base">
				{#if !pending.emailSentAt}
					Le courriel au parent n’est pas parti.
				{:else if isExpired}
					Sans réponse du parent : le lien a expiré.
				{:else}
					En attente du parent, jusqu’au {formatDate(pending.expiresAt)}.
				{/if}
			</p>
			<p class="text-sm break-words text-muted-foreground">
				{pending.parentEmail} · {gradeLabel(pending.grade)} · {className(
					pending.targetClassId,
					pending.className
				)}
			</p>
			{#if pending.studentEmail}
				<p class="text-sm break-words text-muted-foreground">
					Nouvelle adresse de l’élève, à confirmer après l’accord : {pending.studentEmail}
				</p>
			{/if}
			<p class="text-sm text-muted-foreground">D’ici là, rien ne change pour l’élève.</p>
			<div class="flex flex-wrap gap-2">
				<Button
					variant="outline"
					size="sm"
					onclick={() => run('PATCH')}
					disabled={isBusy || !pending.canResend}>Renvoyer</Button
				>
				<Button variant="ghost" size="sm" onclick={() => run('DELETE')} disabled={isBusy}
					>Annuler la demande</Button
				>
			</div>
			{#if !pending.canResend}
				<p class="text-sm text-muted-foreground">
					Trop de courriels envoyés : annuler la demande et en refaire une.
				</p>
			{/if}
		{:else if !current.school.hasSchoolYear}
			<p class="text-sm text-muted-foreground">
				{current.school.name} n’a pas d’année scolaire en cours : la créer d’abord.
			</p>
		{:else if isEditing}
			<form class="space-y-3" onsubmit={submit}>
				<div class="space-y-1.5">
					<Label for="transfer-parent-email">Adresse du parent</Label>
					<Input
						id="transfer-parent-email"
						type="email"
						autocomplete="off"
						maxlength={254}
						required
						bind:value={parentEmail}
					/>
				</div>
				<div class="space-y-1.5">
					<span class="block text-sm leading-none font-medium" aria-hidden="true">Niveau</span>
					<MySelect
						type="single"
						items={GRADE_ITEMS}
						placeholder="Choisir un niveau"
						triggerAriaLabel={grade ? `Niveau : ${gradeLabel(grade)}` : 'Choisir un niveau'}
						bind:value={grade}
					/>
				</div>
				<div class="space-y-1.5">
					<span class="block text-sm leading-none font-medium" aria-hidden="true">Classe</span>
					<MySelect
						type="single"
						items={classItems}
						triggerAriaLabel={`Classe : ${classItems.find((c) => c.value === targetClassId)?.label ?? ''}`}
						bind:value={targetClassId}
					/>
					{#if targetClassId !== NEW_CLASS}
						<p class="text-sm text-muted-foreground">
							Si le carnet de ce groupe n’était pas activé, les autres parents qui ont donné leur
							accord recevront aussi leur lien.
						</p>
					{/if}
				</div>
				{#if targetClassId === NEW_CLASS}
					<div class="space-y-1.5">
						<Label for="transfer-class-name">Nom de la classe</Label>
						<Input
							id="transfer-class-name"
							autocomplete="off"
							maxlength={CLASS_NAME_MAX}
							aria-describedby="transfer-class-name-help"
							bind:value={() => newClassName, (value) => (typedClassName = value)}
							onblur={() => (typedClassName = typedClassName?.trim() ? typedClassName : null)}
						/>
						<p id="transfer-class-name-help" class="text-sm text-muted-foreground">
							Visible de l’élève et de ses camarades. Si le nom est déjà pris, ajouter un repère : «
							Jade 4e mardi », « Jade 4e visio ». Ni nom de famille, ni difficulté scolaire.
						</p>
					</div>
				{/if}
				<div class="space-y-1.5">
					<Label for="transfer-student-email">Nouvelle adresse de l’élève (facultatif)</Label>
					<Input
						id="transfer-student-email"
						type="email"
						autocomplete="off"
						maxlength={254}
						bind:value={studentEmail}
					/>
				</div>
				<p class="text-sm text-muted-foreground">
					Le parent reçoit un lien valable 7 jours. Après son accord, l’élève passe dans l’école
					{current.school.name} et quitte ses classes actuelles ; il garde son compte et son travail.
				</p>
				<div class="flex gap-2">
					<Button type="submit" size="sm" disabled={isBusy}>
						{#if isBusy}
							<Loader2 class="mr-2 h-4 w-4 animate-spin" aria-hidden="true" />
						{/if}
						Envoyer au parent
					</Button>
					<Button
						type="button"
						variant="outline"
						size="sm"
						onclick={() => (isEditing = false)}
						disabled={isBusy}>Fermer</Button
					>
				</div>
			</form>
		{:else}
			<Button variant="outline" size="sm" onclick={open}>Passer en cours particulier</Button>
		{/if}
	</div>
{/if}
