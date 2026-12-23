<!--
	Carte « Case N : choix » de l'éditeur de cases (chantier figure-et-choix, PR 1b)
	===============================================================================

	Le bloc ```choix de l'énoncé fait foi : la carte le lit (choix, `plusieurs:`,
	`melanger:`) et le réécrit à sa place à chaque modification. La bonne réponse
	est portée par la case (`expectedAnswer` : `"1"`, `"0;2"`, indices d'origine).

	- Bloc mal écrit (réglage ou ligne illisible, non fermé) : messages du parseur
	  et champ de texte seul ; le bloc se corrige dans l'énoncé, jamais réécrit.
	- Réponse calculée (`{{eval:…}}`) ou hors des choix : champ de texte,
	  « Cocher à la main » revient aux ronds.

	- Outil 124 : sous chaque mauvaise option, « Message si l'élève coche ce choix » et
	  son nom court (`expectedErrors`, `answer` = indice du choix). Supprimer un choix
	  renumérote les messages. Numéro calculé : montré, écrit hors de l'éditeur ;
	  erreur prévue d'aucun choix (case devenue choix) : signalée, se retire.

	PROPS:
	- statement: énoncé où vit le bloc (bindable)
	- ordinal: rang du bloc parmi les blocs choix de l'énoncé (0 = le premier)
	- caseNumber: numéro de la case affiché (1 = la première)
	- expectedAnswer: bonne réponse de la case (bindable)
	- expectedErrors: un message par mauvaise option (bindable, `undefined` si aucun)
	- editable: `false` quand l'énoncé est le partagé : le modifier d'ici décalerait
	  les réponses des autres variations ; seule la bonne réponse se coche
-->

<script lang="ts">
	import { templateMarkdown, type TemplateMarkdown } from '#lib/ubumark/index.ts';
	import {
		choiceIndexesAfterRemoval,
		readCheckedChoices,
		readChoiceCase,
		writeChoiceCase,
		type ChoiceCaseDraft
	} from '#lib/questions/choice-case-editor.ts';
	import { formatChoiceAnswer } from '#lib/questions/choice-case.ts';
	import { choiceOfError, isComputedChoice } from '#lib/questions/choice-errors.ts';
	import type { ExpectedError } from '#lib/questions/types.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import MyCheckbox from './MyCheckbox.svelte';
	import { Plus, Trash2 } from '@lucide/svelte';

	interface Props {
		statement: TemplateMarkdown;
		ordinal: number;
		caseNumber: number;
		expectedAnswer: string;
		expectedErrors?: ExpectedError[];
		editable?: boolean;
	}

	// Constantes
	const DYNAMIC_ANSWER_SEED = '{{eval:}}';
	/** Plafonds du schéma (`EXPECTED_ERRORS_MAX`, `EXPECTED_ERROR_TEXT_MAX`, `EXPECTED_ERROR_LABEL_MAX`) */
	const ERRORS_MAX = 10;
	const TEXT_MAX = 500;
	const LABEL_MAX = 80;

	let {
		statement = $bindable(),
		ordinal,
		caseNumber,
		expectedAnswer = $bindable(),
		expectedErrors = $bindable(),
		editable = true
	}: Props = $props();

	// Plusieurs cartes sur la page : un groupe radio chacune
	const uid = $props.id();

	let block = $derived(readChoiceCase(statement, ordinal));
	let checked = $derived(
		block ? readCheckedChoices(expectedAnswer ?? '', block.choices.length) : null
	);
	// Réponse qui ne se coche pas : calculée, ou hors des choix
	let textMode = $derived(!block?.rewritable || checked === null);

	// Nombre de bonnes réponses : signalé ici ; le refus d'enregistrer vit dans
	// `choiceAnswerCountErrors` (formulaire et serveur)
	let answerCountWarning = $derived.by(() => {
		if (!block || checked === null) return '';
		if (checked.length === 0) {
			return block.multiple ? 'Coche au moins une bonne réponse.' : 'Coche la bonne réponse.';
		}
		if (checked.length > 1 && !block.multiple) {
			return 'Une seule bonne réponse sans « plusieurs bonnes réponses ».';
		}
		return '';
	});

	// Bloc illisible : on ne sait pas à quel choix va un message, rien n'est dit orphelin
	let choiceCount = $derived(block?.rewritable ? block.choices.length : null);
	let computedErrors = $derived((expectedErrors ?? []).filter((e) => isComputedChoice(e.answer)));
	let strayErrors = $derived(
		choiceCount === null ? [] : (expectedErrors ?? []).filter((e) => isStray(e, choiceCount))
	);

	// D'aucun choix, ou second message d'un choix (la carte ne montre que le premier)
	function isStray(error: ExpectedError, count: number): boolean {
		if (isComputedChoice(error.answer)) return false;
		const index = choiceOfError(error.answer, count);
		return index === null || errorOf(index) !== error;
	}

	function errorOf(index: number): ExpectedError | undefined {
		return expectedErrors?.find((e) => e.answer.trim() === String(index));
	}

	function setErrors(next: ExpectedError[]) {
		expectedErrors = next.length > 0 ? next : undefined;
	}

	// Noms courts des messages vidés : rendus si le prof récrit le message
	let clearedLabels: Record<number, string> = {};

	// Message effacé : l'erreur prévue disparaît (Zod refuse un message vide)
	function setMessage(index: number, message: string) {
		const current = errorOf(index);
		const all = expectedErrors ?? [];
		if (message.trim() === '') {
			if (current?.label) clearedLabels[index] = current.label;
			setErrors(all.filter((e) => e !== current));
		} else if (current) setErrors(all.map((e) => (e === current ? { ...e, message } : e)));
		else {
			const label = clearedLabels[index];
			delete clearedLabels[index];
			setErrors([...all, { answer: String(index), message, ...(label && { label }) }]);
		}
	}

	function setLabel(index: number, label: string) {
		const current = errorOf(index);
		setErrors(
			(expectedErrors ?? []).map((e) => {
				if (e !== current) return e;
				const { label: _label, ...rest } = e;
				return label.trim() === '' ? rest : { ...rest, label };
			})
		);
	}

	/** Messages après la suppression du choix `removed` : le sien part, les suivants reculent */
	function errorsAfterRemoval(removed: number, count: number): ExpectedError[] {
		return (expectedErrors ?? []).flatMap((e) => {
			const index = choiceOfError(e.answer, count);
			if (index === null || index < removed) return [e];
			return index === removed ? [] : [{ ...e, answer: String(index - 1) }];
		});
	}

	function letter(index: number): string {
		return String.fromCharCode(65 + index);
	}

	function write(draft: ChoiceCaseDraft) {
		statement = templateMarkdown(writeChoiceCase(statement, ordinal, draft));
	}

	function draftOf(current: NonNullable<typeof block>): ChoiceCaseDraft {
		return { multiple: current.multiple, shuffle: current.shuffle, choices: [...current.choices] };
	}

	function setChoice(index: number, text: string) {
		if (!block) return;
		const draft = draftOf(block);
		draft.choices[index] = text;
		write(draft);
	}

	function addChoice() {
		if (!block) return;
		const draft = draftOf(block);
		draft.choices.push('');
		write(draft);
	}

	function removeChoice(index: number) {
		if (!block || checked === null) return;
		const draft = draftOf(block);
		clearedLabels = {};
		if (expectedErrors) setErrors(errorsAfterRemoval(index, draft.choices.length));
		draft.choices.splice(index, 1);
		expectedAnswer = formatChoiceAnswer(choiceIndexesAfterRemoval(checked, index));
		write(draft);
	}

	function toggleCorrect(index: number) {
		if (!block || checked === null) return;
		if (!block.multiple) {
			expectedAnswer = formatChoiceAnswer([index]);
			return;
		}
		expectedAnswer = formatChoiceAnswer(
			checked.includes(index) ? checked.filter((i) => i !== index) : [...checked, index]
		);
	}

	// « Plusieurs bonnes réponses » décoché : on garde la première bonne réponse
	function setMultiple(value: boolean) {
		if (!block) return;
		write({ ...draftOf(block), multiple: value });
		if (!value && checked && checked.length > 1) {
			expectedAnswer = formatChoiceAnswer(checked.slice(0, 1));
		}
	}

	function setShuffle(value: boolean) {
		if (!block) return;
		write({ ...draftOf(block), shuffle: value });
	}
</script>

<!-- Message d'une mauvaise option ; bonne option : seulement s'il lui en reste un, à effacer -->
{#snippet choiceMessage(index: number)}
	{@const error = errorOf(index)}
	{@const isCorrect = !textMode && checked !== null && checked.includes(index)}
	{#if error || !isCorrect}
		<div class="space-y-1 sm:pl-10">
			<Input
				value={error?.message ?? ''}
				oninput={(event) => setMessage(index, event.currentTarget.value)}
				maxlength={TEXT_MAX}
				disabled={!error && (expectedErrors?.length ?? 0) >= ERRORS_MAX}
				placeholder="Message si l'élève coche ce choix (facultatif)"
				aria-label="Message si l'élève coche {letter(index)}"
			/>
			{#if error}
				<Input
					value={error.label ?? ''}
					oninput={(event) => setLabel(index, event.currentTarget.value)}
					maxlength={LABEL_MAX}
					placeholder="Nom court (pour vous, facultatif)"
					aria-label="Nom court pour {letter(index)} (facultatif)"
				/>
			{/if}
			{#if error && isCorrect}
				<p class="text-xs text-destructive">
					Ce choix est une bonne réponse : efface son message, sinon le modèle ne se générera pas.
				</p>
			{/if}
		</div>
	{/if}
{/snippet}

<div class="space-y-3 rounded-md border p-3" data-testid="choice-case-{caseNumber}">
	<p class="text-sm font-medium">Case {caseNumber} : choix</p>

	{#if block && block.errors.length > 0}
		<ul class="list-inside list-disc text-sm text-destructive" role="alert">
			{#each block.errors as message, i (i)}
				<li>{message}</li>
			{/each}
		</ul>
	{/if}

	{#if !block}
		<p class="text-sm text-muted-foreground">Bloc choix introuvable dans l'énoncé.</p>
	{:else if !block.rewritable}
		<p class="text-xs text-muted-foreground">Corrige le bloc ```choix dans l'énoncé.</p>
	{/if}

	{#if textMode}
		<div class="space-y-2">
			<Label for="choice-case-answer-{uid}">
				Bonne réponse{block?.rewritable ? ' (réponse calculée)' : ''}
			</Label>
			<Input id="choice-case-answer-{uid}" bind:value={expectedAnswer} class="font-mono" />
			<p class="text-xs text-muted-foreground">
				Indices des bons choix (0 pour le premier), séparés par « ; », ou une formule
				<code>{DYNAMIC_ANSWER_SEED}</code>.
			</p>
			{#if block?.rewritable}
				<Button variant="outline" size="sm" type="button" onclick={() => (expectedAnswer = '')}>
					Cocher à la main
				</Button>
			{/if}
		</div>
	{/if}

	{#if block?.rewritable && !editable}
		<p class="text-xs text-muted-foreground">
			Choix à modifier dans l'énoncé partagé{block.multiple
				? ' · plusieurs bonnes réponses'
				: ''}{block.shuffle ? '' : ' · pas de mélange'}.
		</p>
	{/if}

	{#if block?.rewritable}
		{#if editable}
			<div class="flex flex-wrap gap-4">
				<MyCheckbox
					checked={block.multiple}
					onCheckedChange={(v) => setMultiple(v === true)}
					label="Plusieurs bonnes réponses"
				/>
				<MyCheckbox
					checked={block.shuffle}
					onCheckedChange={(v) => setShuffle(v === true)}
					label="Mélanger les choix"
				/>
			</div>
		{/if}

		<div class="space-y-2">
			{#each block.choices as choice, index (index)}
				<div class="flex items-start gap-3">
					{#if !textMode && checked}
						<div class="flex items-center pt-2">
							{#if block.multiple}
								<MyCheckbox
									checked={checked.includes(index)}
									onCheckedChange={() => toggleCorrect(index)}
									aria-label="Choix {letter(index)} : bonne réponse"
								/>
							{:else}
								<input
									type="radio"
									name="choice-case-correct-{uid}"
									value={index}
									checked={checked.includes(index)}
									onchange={() => toggleCorrect(index)}
									aria-label="Choix {letter(index)} : bonne réponse"
									class="h-4 w-4"
								/>
							{/if}
						</div>
					{/if}
					<span class="pt-2 font-mono text-sm">{letter(index)}</span>
					{#if !editable}
						<span class="flex-1 pt-2 font-mono text-sm whitespace-pre-wrap">{choice}</span>
					{:else}
						<Textarea
							value={choice}
							oninput={(e: Event) => setChoice(index, (e.target as HTMLTextAreaElement).value)}
							rows={Math.max(1, choice.split('\n').length)}
							placeholder="Choix {letter(index)} (formules $…$, variables {'{{a}}'})"
							aria-label="Choix {letter(index)}"
							class="min-h-0 flex-1 font-mono"
						/>
						<Button
							variant="destructive"
							size="icon"
							type="button"
							onclick={() => removeChoice(index)}
							disabled={block.choices.length <= 2 || checked === null}
							aria-label="Supprimer le choix {letter(index)}"
						>
							<Trash2 class="h-4 w-4" />
						</Button>
					{/if}
				</div>
				{@render choiceMessage(index)}
			{/each}
		</div>

		{#if computedErrors.length > 0}
			<div class="text-xs text-muted-foreground" data-testid="messages-calcules">
				<p>Messages dont le numéro de choix est calculé :</p>
				<ul class="list-inside list-disc">
					{#each computedErrors as error, i (i)}
						<li>{error.answer} : {error.message}</li>
					{/each}
				</ul>
			</div>
		{/if}

		{#if strayErrors.length > 0}
			<div
				class="flex items-center justify-between gap-2 rounded-md border border-destructive/40 p-2 text-xs text-destructive"
				data-testid="erreurs-prevues-orphelines"
			>
				<p>
					Erreur(s) prévue(s) d'aucun choix, ou en double sur un choix ({strayErrors
						.map((e) => e.answer)
						.join(' ; ')}) : le modèle ne se générera pas.
				</p>
				<Button
					variant="outline"
					size="sm"
					type="button"
					onclick={() => setErrors((expectedErrors ?? []).filter((e) => !strayErrors.includes(e)))}
				>
					Retirer
				</Button>
			</div>
		{/if}

		<div class="flex flex-wrap gap-2">
			{#if editable}
				<Button variant="outline" size="sm" type="button" class="gap-2" onclick={addChoice}>
					<Plus class="h-4 w-4" />
					Ajouter un choix
				</Button>
			{/if}
			{#if !textMode}
				<Button
					variant="outline"
					size="sm"
					type="button"
					onclick={() => (expectedAnswer = DYNAMIC_ANSWER_SEED)}
				>
					Réponse calculée
				</Button>
			{/if}
		</div>

		{#if answerCountWarning}
			<p role="alert" class="text-sm text-destructive">{answerCountWarning}</p>
		{/if}
	{/if}
</div>
