<!--
	Admin → Cours particuliers
	==========================

	Chantier `invitation-cours-particulier` (PR 2) : « Inviter un élève » (prénom, adresse
	du parent, niveau, classe neuve ou existante) et la liste des invitations ouvertes, avec « Renvoyer » (nouveau lien
	de 7 jours, l'ancien ne marche plus) et « Annuler ». Une invitation utilisée ou annulée
	quitte la liste ; une expirée y reste jusqu'à sa purge (30 jours) et peut être renvoyée.
	Garde, école et écritures : `+page.server.ts`.
-->
<script lang="ts">
	import type { SubmitFunction } from '$app/forms';
	import type { PageData } from './$types';
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { formatGradeForDisplay, getGradeSelectItems } from '#lib/utils/grades.ts';
	import { GRADE_CODES, type GradeCode } from '#lib/types/grades.ts';
	import { CLASS_NAME_MAX, defaultClassName } from '#lib/utils/private-lesson-class-name.ts';

	// Types

	type Invitation = PageData['invitations'][number];
	type ActionResultData = { message?: string; emailSent?: boolean } | undefined;

	// Constantes

	const GRADE_ITEMS = getGradeSelectItems();
	/** Même valeur que `NEW_CLASS_CHOICE` (`validation/private-lessons.ts`). */
	const NEW_CLASS = 'new';

	// Variables

	let { data }: { data: PageData } = $props();

	let firstname = $state('');
	let parentEmail = $state('');
	let grade = $state('');
	let targetClassId = $state(NEW_CLASS);
	/**
	 * null = pas touché : le nom suit le prénom et le niveau. Remis à null quand le prénom change
	 * (jamais « Jade 4e mardi » pour Léo) ou quand le champ est laissé vide.
	 */
	let typedClassName = $state<string | null>(null);
	let sending = $state(false);
	let busyId = $state<string | null>(null);

	let canSend = $derived(data.school !== null && data.school.hasSchoolYear);
	let classItems = $derived([
		{ value: NEW_CLASS, label: 'Nouvelle classe' },
		...data.classes.map((c) => ({ value: c.id, label: c.name }))
	]);
	let newClassName = $derived(
		typedClassName ?? defaultClassName(firstname, GRADE_CODES.find((g) => g === grade) ?? null)
	);
	let formReady = $derived(firstname.trim() !== '' && parentEmail.trim() !== '' && grade !== '');

	// Functions

	function formatDate(iso: string): string {
		return new Date(iso).toLocaleDateString('fr-FR', {
			day: 'numeric',
			month: 'long',
			year: 'numeric'
		});
	}

	function gradeLabel(code: string): string {
		return (GRADE_CODES as readonly string[]).includes(code)
			? formatGradeForDisplay(code as GradeCode)
			: code;
	}

	function className(id: string): string | undefined {
		return data.classes.find((c) => c.id === id)?.name;
	}

	function isExpired(invitation: Invitation): boolean {
		return new Date(invitation.expires_at).getTime() <= Date.now();
	}

	/** Ce que la ligne dit de l'invitation : courriel non parti, expirée, ou en attente. */
	function statusLabel(invitation: Invitation): string {
		if (!invitation.email_sent_at) return 'Courriel non parti';
		if (isExpired(invitation)) return `Expirée le ${formatDate(invitation.expires_at)}`;
		return `Expire le ${formatDate(invitation.expires_at)}`;
	}

	function showResult(resultData: ActionResultData, ok: boolean) {
		const message = resultData?.message ?? (ok ? 'C’est fait.' : 'Une erreur est survenue.');
		if (ok && resultData?.emailSent !== false) toaster.success(message);
		else if (ok) toaster.warning(message);
		else toaster.error(message);
	}

	const submitInvite: SubmitFunction = () => {
		sending = true;
		return async ({ result, update }) => {
			sending = false;
			if (result.type === 'success') {
				showResult(result.data as ActionResultData, true);
				firstname = '';
				parentEmail = '';
				grade = '';
				targetClassId = NEW_CLASS;
				typedClassName = null;
				await update({ reset: false });
			} else if (result.type === 'failure') {
				showResult(result.data as ActionResultData, false);
			} else {
				await update();
			}
		};
	};

	function submitRowAction(id: string): SubmitFunction {
		return () => {
			busyId = id;
			return async ({ result, update }) => {
				busyId = null;
				if (result.type === 'success') {
					showResult(result.data as ActionResultData, true);
					await update();
				} else if (result.type === 'failure') {
					showResult(result.data as ActionResultData, false);
					await update();
				} else {
					await update();
				}
			};
		};
	}
</script>

<svelte:head>
	<title>Cours particuliers — Administration — Chiphre</title>
</svelte:head>

<section class="mx-auto max-w-4xl space-y-8 p-6">
	<header>
		<h1 class="text-2xl font-bold tracking-tight">Cours particuliers</h1>
		{#if data.school}
			<p class="mt-1 text-muted-foreground">
				École : {data.school.name}. Le parent reçoit un lien valable 7 jours qui crée l’espace de
				l’élève, dans une nouvelle classe ou dans celle que vous choisissez.
			</p>
		{/if}
	</header>

	{#if !data.school}
		<p class="rounded-md border border-border bg-muted p-4 text-sm" role="status">
			Aucune école n’est réglée pour les cours particuliers.
		</p>
	{:else}
		{#if !data.school.hasSchoolYear}
			<p
				class="rounded-md border border-warning bg-warning/10 p-4 text-sm text-foreground"
				role="status"
			>
				{data.school.name} n’a pas d’année scolaire en cours : créez-la avant d’envoyer une invitation.
			</p>
		{/if}

		<div class="rounded-lg border border-border bg-card p-6">
			<h2 class="text-lg font-semibold">Inviter un élève</h2>
			<p class="mt-1 text-sm text-muted-foreground">
				À tout âge, le parent donne son accord en créant l’espace. Le carnet de liaison de la classe
				est activé, et le parent en reçoit le lien.
			</p>
			<form
				method="POST"
				action="?/invite"
				class="mt-4 grid gap-4 sm:grid-cols-2"
				use:enhance={submitInvite}
			>
				<div class="space-y-1.5">
					<Label for="invite-firstname">Prénom de l’élève</Label>
					<Input
						id="invite-firstname"
						name="firstname"
						maxlength={50}
						autocomplete="off"
						required
						bind:value={firstname}
						oninput={() => (typedClassName = null)}
					/>
				</div>
				<div class="space-y-1.5">
					<Label for="invite-email">Adresse du parent</Label>
					<Input
						id="invite-email"
						name="parentEmail"
						type="email"
						maxlength={254}
						autocomplete="off"
						required
						bind:value={parentEmail}
					/>
				</div>
				<div class="space-y-1.5">
					<span class="block text-sm leading-none font-medium" aria-hidden="true">Niveau</span>
					<MySelect
						type="single"
						name="grade"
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
						name="targetClassId"
						items={classItems}
						triggerAriaLabel={`Classe : ${className(targetClassId) ?? 'Nouvelle classe'}`}
						bind:value={targetClassId}
					/>
					<p class="text-sm text-muted-foreground">
						Une classe qui porte l’identifiant d’un élève n’est pas proposée : ses camarades le
						liraient.
					</p>
					{#if targetClassId !== NEW_CLASS}
						<p class="text-sm text-muted-foreground">
							Si le carnet de ce groupe n’était pas activé, les autres parents qui ont donné leur
							accord recevront aussi leur lien.
						</p>
					{/if}
				</div>
				{#if targetClassId === NEW_CLASS}
					<div class="space-y-1.5 sm:col-span-2">
						<Label for="invite-class-name">Nom de la classe</Label>
						<Input
							id="invite-class-name"
							name="className"
							maxlength={CLASS_NAME_MAX}
							autocomplete="off"
							aria-describedby="invite-class-name-help"
							bind:value={() => newClassName, (value) => (typedClassName = value)}
							onblur={() => (typedClassName = typedClassName?.trim() ? typedClassName : null)}
						/>
						<p id="invite-class-name-help" class="text-sm text-muted-foreground">
							Visible de l’élève et de ses camarades. Si le nom est déjà pris, ajoutez un repère : «
							Jade 4e mardi », « Jade 4e visio ». Ni nom de famille, ni difficulté scolaire.
						</p>
					</div>
				{/if}
				<div class="sm:col-span-2">
					<Button type="submit" disabled={!canSend || !formReady || sending}>
						{sending ? 'Envoi…' : 'Envoyer l’invitation'}
					</Button>
				</div>
			</form>
		</div>

		<div>
			<h2 class="text-lg font-semibold">Invitations en attente</h2>
			{#if data.invitations.length === 0}
				<p class="mt-2 text-sm text-muted-foreground">Aucune invitation en attente.</p>
			{:else}
				<ul class="mt-3 divide-y divide-border rounded-lg border border-border">
					{#each data.invitations as invitation (invitation.id)}
						<li class="flex flex-wrap items-center justify-between gap-3 p-4">
							<div class="min-w-0">
								<p class="font-medium">
									{invitation.firstname}
									<span class="text-sm font-normal text-muted-foreground">
										· {gradeLabel(invitation.grade)}
										{#if invitation.target_class_id}
											· {className(invitation.target_class_id) ??
												'classe indisponible : une nouvelle sera créée'}
										{:else if invitation.class_name}
											· nouvelle classe «&nbsp;{invitation.class_name}&nbsp;»
										{/if}
										{#if invitation.transfer_student_id}
											· a déjà un compte
										{/if}</span
									>
								</p>
								<p class="truncate text-sm text-muted-foreground">{invitation.parent_email}</p>
								<p class="text-sm text-muted-foreground">
									{#if invitation.email_sent_at}
										Envoyée le {formatDate(invitation.email_sent_at)} ·
									{/if}
									<span
										class={!invitation.email_sent_at || isExpired(invitation)
											? 'font-medium text-destructive'
											: ''}>{statusLabel(invitation)}</span
									>
								</p>
							</div>
							<div class="flex gap-2">
								<form method="POST" action="?/resend" use:enhance={submitRowAction(invitation.id)}>
									<input type="hidden" name="id" value={invitation.id} />
									<Button
										type="submit"
										variant="outline"
										size="sm"
										disabled={!canSend || busyId !== null || invitation.sent_count >= data.maxSends}
									>
										Renvoyer
									</Button>
								</form>
								<form method="POST" action="?/cancel" use:enhance={submitRowAction(invitation.id)}>
									<input type="hidden" name="id" value={invitation.id} />
									<Button type="submit" variant="ghost" size="sm" disabled={busyId !== null}>
										Annuler
									</Button>
								</form>
							</div>
						</li>
					{/each}
				</ul>
			{/if}
		</div>
	{/if}
</section>
