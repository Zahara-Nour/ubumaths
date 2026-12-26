<!--
	Riddle Validation Detail Page
	==============================
	Detailed view for teacher to validate a student's riddle answer
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import type { PageData } from './$types';
	import {
		getDifficultyLabel,
		getDifficultyColor,
		formatAttemptNumber,
		calculateGidouilles
	} from '#lib/types/riddle.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import UserAvatar from '#lib/components/UserAvatar.svelte';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { MarkdownRenderer } from '#lib/components/markdown/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { goto } from '$app/navigation';
	import { submitAction } from '#lib/utils/form-action.ts';
	import { CheckCircle2, XCircle, AlertTriangle } from '@lucide/svelte';
	import { formatDistanceToNow } from 'date-fns';
	import { fr } from 'date-fns/locale';

	let { data }: { data: PageData } = $props();

	let feedback = $state('');
	let isSubmitting = $state(false);
	let selectedValidation: boolean | null = $state(null);

	// Valeur pour le record de la semaine ; l'élève, lui, reçoit au plus 1 gidouille par
	// jour pour les énigmes, comme en correction automatique (écart L203)
	const weeklyRecordValue = $derived(
		calculateGidouilles(data.attempt.riddle.difficulty, data.attempt.attempt_number)
	);

	async function handleValidate(isCorrect: boolean) {
		if (isSubmitting) return;

		const confirmMessage = isCorrect
			? `Confirmer la validation de la réponse ? Le ${lore.entities.student} recevra 1 gidouille si c’est sa première énigme réussie du jour.`
			: `Confirmer le refus de la réponse ? Le ${lore.entities.student} pourra réessayer.`;

		if (!confirm(confirmMessage)) return;

		isSubmitting = true;
		selectedValidation = isCorrect;

		const formData = new FormData();
		formData.append('is_correct', String(isCorrect));
		if (feedback.trim()) formData.append('feedback', feedback.trim());

		const outcome = await submitAction('?/validate', formData);

		if (!outcome.ok) {
			toaster.error(outcome.message);
			isSubmitting = false;
			selectedValidation = null;
			return;
		}

		toaster.success(isCorrect ? 'Réponse validée avec succès' : 'Réponse refusée');

		// L'action redirige vers la liste après avoir écrit le verdict. Appelée en
		// `fetch`, la redirection n'est PAS suivie par le navigateur : c'est à nous
		// de naviguer, sinon la page reste sur une réponse déjà traitée.
		if (outcome.redirect) {
			await goto(outcome.redirect);
		}
	}

	function formatTimeAgo(dateString: string) {
		return formatDistanceToNow(new Date(dateString), { addSuffix: true, locale: fr });
	}
</script>

<svelte:head>
	<title>Valider la réponse - Chiphre</title>
</svelte:head>

<div class="container mx-auto max-w-4xl p-4 sm:p-6">
	<BackLink href="/dashboard/teacher/contenu/enigmes/validations" label="Retour aux validations" />

	<!-- Student Info Card -->
	<Card.Root class="mb-6">
		<Card.Header>
			<div class="flex items-start gap-4">
				<UserAvatar
					avatar_url={data.attempt.student.avatar_url}
					role="student"
					firstname={data.attempt.student.firstname}
					lastname={data.attempt.student.lastname}
					class="h-16 w-16"
				/>
				<div class="flex-1">
					<Card.Title class="text-2xl"
						><h1 class="text-2xl! leading-none!">
							{data.attempt.student.firstname || ''}
							{data.attempt.student.lastname || ''}
						</h1></Card.Title
					>
					<Card.Description>
						Énigme #{data.attempt.riddle.riddle_number}: {data.attempt.riddle.title}
					</Card.Description>
					<div class="mt-2 flex flex-wrap items-center gap-2">
						<Badge class={getDifficultyColor(data.attempt.riddle.difficulty)}>
							{getDifficultyLabel(data.attempt.riddle.difficulty)}
						</Badge>
						{#if data.attempt.riddle.genre}
							<Badge variant="outline">{data.attempt.riddle.genre}</Badge>
						{/if}
						<Badge variant="outline">
							{formatAttemptNumber(data.attempt.attempt_number)} tentative
						</Badge>
						<Badge variant="outline" class="bg-yellow-50 dark:bg-yellow-950">
							vaut {weeklyRecordValue} gidouilles pour le record de la semaine
						</Badge>
					</div>
				</div>
			</div>
		</Card.Header>
		<Card.Content>
			<p class="text-sm text-muted-foreground">
				Soumis {formatTimeAgo(data.attempt.created_at)}
			</p>
		</Card.Content>
	</Card.Root>

	<!-- Riddle Statement -->
	<Card.Root class="mb-6">
		<Card.Header>
			<Card.Title>Énoncé de l'énigme</Card.Title>
		</Card.Header>
		<Card.Content>
			<div class="prose max-w-none dark:prose-invert">
				<MarkdownRenderer content={data.attempt.riddle.statement} />
			</div>
			{#if data.attempt.riddle.image_url}
				<img
					src={data.attempt.riddle.image_url}
					alt="Illustration énigme"
					class="mt-4 max-w-full rounded-lg"
				/>
			{/if}
		</Card.Content>
	</Card.Root>

	<!-- Student Answer -->
	<Card.Root class="mb-6 border-2 border-blue-500">
		<Card.Header>
			<Card.Title class="text-blue-700 dark:text-blue-300"
				>Réponse du {lore.entities.student}</Card.Title
			>
		</Card.Header>
		<Card.Content>
			<div class="rounded-lg bg-blue-50 p-4 dark:bg-blue-950">
				<div class="prose max-w-none whitespace-pre-wrap dark:prose-invert">
					{#if data.attempt.submitted_answer?.value}
						{typeof data.attempt.submitted_answer.value === 'string'
							? data.attempt.submitted_answer.value
							: JSON.stringify(data.attempt.submitted_answer.value, null, 2)}
					{:else}
						<span class="text-muted-foreground italic">Aucune réponse fournie</span>
					{/if}
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Correction (Teacher Only) -->
	<Card.Root class="mb-6 border-2 border-primary">
		<Card.Header>
			<Card.Title class="text-primary">Correction (visible pour vous uniquement)</Card.Title>
		</Card.Header>
		<Card.Content>
			<div class="rounded-lg bg-primary/5 p-4">
				<div class="prose max-w-none dark:prose-invert">
					<MarkdownRenderer content={data.attempt.riddle.correction} />
				</div>
			</div>
		</Card.Content>
	</Card.Root>

	<!-- Feedback (Optional) -->
	<Card.Root class="mb-6">
		<Card.Header>
			<Card.Title>Commentaire pour le {lore.entities.student} (optionnel)</Card.Title>
			<Card.Description>
				Ajoutez un commentaire qui sera envoyé au {lore.entities.student} avec votre validation
			</Card.Description>
		</Card.Header>
		<Card.Content>
			<Textarea
				bind:value={feedback}
				placeholder="Ex: Bonne approche, mais attention à..."
				rows={4}
			/>
		</Card.Content>
	</Card.Root>

	<!-- Warning Alert -->
	<Alert.Root class="mb-6">
		<AlertTriangle class="h-4 w-4" />
		<Alert.Title>Attention</Alert.Title>
		<Alert.Description>
			Cette action est définitive. Le {lore.entities.student} sera notifié de votre décision par message.
		</Alert.Description>
	</Alert.Root>

	<!-- Action Buttons -->
	<div class="flex flex-col gap-4 sm:flex-row">
		<Button
			onclick={() => handleValidate(false)}
			variant="destructive"
			size="lg"
			disabled={isSubmitting}
			class="flex-1"
		>
			<XCircle class="mr-2 h-5 w-5" />
			{isSubmitting && selectedValidation === false ? 'Refus en cours...' : 'Refuser la réponse'}
		</Button>
		<Button onclick={() => handleValidate(true)} size="lg" disabled={isSubmitting} class="flex-1">
			<CheckCircle2 class="mr-2 h-5 w-5" />
			{isSubmitting && selectedValidation === true
				? 'Validation en cours...'
				: 'Valider (+1 gidouille au plus)'}
		</Button>
	</div>
</div>
