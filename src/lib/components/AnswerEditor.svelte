<!--
	Answer Editor Component
	=======================

	Dynamic answer editor that changes based on question type.

	QUESTION TYPES:
	- fill_in_blanks: Blanks with expected answers (un QCM est une case choix, ADR 0033)

	PROPS:
	- questionType: QuestionType
	- blanks: TemplateBlank[] (bindable, for fill-in-blanks)
	- statement: énoncé effectif de la variation (bindable, texte à trous) : ses
	  blocs ```choix deviennent des cartes « Case N : choix » qui le réécrivent ;
	  « Ajouter une case choix » et « Vrai / Faux » y ajoutent un bloc en fin
	  (chantier figure-et-choix, PR 1b) ; ses blocs ```figure-de-travail, des
	  cartes en lecture seule « Figure de travail — non notée » (lot 2)
	- statementShared: l'énoncé est le partagé (la variation n'a pas le sien) :
	  cartes en lecture seule (on coche seulement) et pas d'ajout de case choix,
	  sinon les réponses des autres variations se décaleraient

	Sous chaque case à écriture ordinaire : ses erreurs prévues
	(`ExpectedErrorsEditor`, chantier idees-format, idée 3)
-->

<script lang="ts">
	import { untrack } from 'svelte';
	import type { QuestionType, TemplateBlank } from '#lib/questions/types.ts';
	import type { TemplateMarkdown } from '#lib/ubumark/index.ts';
	import { templateMarkdown } from '#lib/ubumark/index.ts';
	import {
		appendChoiceCase,
		statementCaseKinds,
		typedTextCases,
		type ChoiceCaseDraft,
		withBlockCases
	} from '#lib/questions/choice-case-editor.ts';
	import { readWorkFigureCases, type WorkFigureCase } from '#lib/questions/work-figure-editor.ts';
	import ChoiceCaseEditor from './ChoiceCaseEditor.svelte';
	import { hasEnoughWords, NOT_ENOUGH_WORDS_MESSAGE } from '#lib/questions/word-pool.ts';
	import ExpectedErrorsEditor from './ExpectedErrorsEditor.svelte';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Plus, Trash2 } from '@lucide/svelte';

	interface Props {
		questionType: QuestionType;
		blanks?: TemplateBlank[];
		statement?: TemplateMarkdown;
		statementShared?: boolean;
		/** Amorcer un trou vide quand il n'y en a pas */
		seedEmpty?: boolean;
	}

	// Constantes
	/** Préréglage « Vrai / Faux » (V7) : une case choix à deux choix, jamais mélangée (Q106) */
	const TRUE_FALSE_CONTENTS = ['Vrai', 'Faux'];
	/** Blocs ajoutés en fin d'énoncé par l'éditeur de cases */
	const NEW_CHOICE_CASE: ChoiceCaseDraft = { multiple: false, shuffle: true, choices: ['', ''] };
	const TRUE_FALSE_CASE: ChoiceCaseDraft = {
		multiple: false,
		shuffle: false,
		choices: TRUE_FALSE_CONTENTS
	};

	let {
		questionType,
		blanks = $bindable([]),
		statement = $bindable(),
		statementShared = false,
		seedEmpty = true
	}: Props = $props();

	// Genre de chaque case de l'énoncé (ordre du générateur) : une case choix a sa carte
	let caseKinds = $derived(statement === undefined ? [] : statementCaseKinds(statement));
	// Cases texte tapées (`[_]` hors formule, hors bloc) : seules à avoir d'autres réponses justes
	let typedText = $derived(statement === undefined ? new Set<number>() : typedTextCases(statement));
	// Cases des blocs omises de `blanks[]` (permis au générateur, et cas d'un énoncé
	// collé dans un formulaire parti d'une entrée) : remises à leur rang, réponse vide,
	// pour que chaque carte soit celle de sa case — sinon la carte de la figure prend
	// l'entrée que le générateur donne au choix (« aucune bonne réponse »). Seulement
	// après une modification de l'énoncé : ouvrir un modèle ne le marque pas modifié.
	const openingStatement = untrack(() => statement);
	$effect(() => {
		if (questionType !== 'fill_in_blanks' || statement === undefined) return;
		if (statement === openingStatement) return;
		const aligned = withBlockCases(blanks, statement, () => ({ expectedAnswer: '' }));
		if (!aligned) return;
		blanks = aligned;
	});

	// Figures de travail de l'énoncé : cartes en lecture seule, jamais notées
	let workFigures = $derived(
		statement === undefined ? new Map<number, WorkFigureCase>() : readWorkFigureCases(statement)
	);

	// Initialize fields based on question type
	$effect(() => {
		if (!seedEmpty) return;
		if (questionType === 'fill_in_blanks' && (!blanks || blanks.length === 0)) {
			blanks = [{ expectedAnswer: '' }];
		}
	});

	// Fill-in-blanks: Add blank
	function addBlank() {
		blanks = [...blanks, { expectedAnswer: '' }];
	}

	// Fill-in-blanks: Remove blank
	function removeBlank(index: number) {
		blanks = blanks.filter((_, i) => i !== index);
	}

	function splitOutsideMarkers(text: string): string[] {
		const entries = [''];
		let depth = 0;
		for (let i = 0; i < text.length; i++) {
			const pair = text.slice(i, i + 2);
			if (pair === '{{' || (pair === '}}' && depth > 0)) {
				depth += pair === '{{' ? 1 : -1;
				entries[entries.length - 1] += pair;
				i++;
			} else if (text[i] === ';' && depth === 0) entries.push('');
			else entries[entries.length - 1] += text[i];
		}
		return entries;
	}

	// Case texte : « pavé ; pavé droit » → ['pavé', 'pavé droit'] ; rien d'écrit → champ retiré
	function parseWordList(text: string): string[] | undefined {
		// « ; » dans un `{{…}}` : il n'y sépare pas deux entrées
		const entries = splitOutsideMarkers(text)
			.map((entry) => entry.trim())
			.filter((entry) => entry !== '');
		return entries.length > 0 ? entries : undefined;
	}

	// Rang d'une case choix parmi les blocs choix de l'énoncé
	function choiceOrdinal(caseIndex: number): number {
		return caseKinds.slice(0, caseIndex).filter((kind) => kind === 'choice').length;
	}

	// Case choix ajoutée en fin d'énoncé : elle est la dernière case, la liste
	// des cases est complétée jusqu'à elle
	function addChoiceCase(draft: ChoiceCaseDraft) {
		if (statement === undefined) return;
		statement = templateMarkdown(appendChoiceCase(statement, draft));
		const count = statementCaseKinds(statement).length;
		const missing = Math.max(0, count - blanks.length);
		blanks = [...blanks, ...Array.from({ length: missing }, () => ({ expectedAnswer: '' }))];
		// Liste plus longue que les cases (trou retiré du texte) : la nouvelle case
		// n'hérite pas de la réponse d'un ancien trou
		blanks[count - 1] = { expectedAnswer: '' };
	}
</script>

<!-- Erreurs prévues restées sur une case devenue figure de travail : la génération
	les refuse, le prof doit pouvoir les voir et les retirer (case choix : sa carte
	le fait, `ChoiceCaseEditor`) -->
{#snippet strayErrors(blank: TemplateBlank)}
	{#if (blank.expectedErrors?.length ?? 0) > 0}
		<div
			class="flex items-center justify-between gap-2 rounded-md border border-destructive/40 p-2 text-xs text-destructive"
			data-testid="erreurs-prevues-orphelines"
		>
			<p>
				Cette case garde {blank.expectedErrors?.length} erreur(s) prévue(s), qui ne vont pas sur une figure
				de travail : le modèle ne se générera pas.
			</p>
			<Button
				variant="outline"
				size="sm"
				type="button"
				onclick={() => {
					blank.expectedErrors = undefined;
					blank.neverChoice = undefined;
				}}
			>
				Retirer
			</Button>
		</div>
	{/if}
{/snippet}

<!-- Autres réponses justes restées sur une case qui n'est plus une case texte tapée
	(énoncé récrit) : la génération les refuse, le prof doit pouvoir les retirer -->
{#snippet strayAlsoAccepted(blank: TemplateBlank, index: number)}
	{#if (blank.alsoAccepted?.length ?? 0) > 0 && !typedText.has(index)}
		<div
			class="flex items-center justify-between gap-2 rounded-md border border-destructive/40 p-2 text-xs text-destructive"
			data-testid="autres-reponses-orphelines"
		>
			<p>
				Cette case garde d'autres réponses justes ({blank.alsoAccepted?.join(' ; ')}), qui ne vont
				que sur une case texte : le modèle ne se générera pas.
			</p>
			<Button
				variant="outline"
				size="sm"
				type="button"
				onclick={() => {
					blank.alsoAccepted = undefined;
				}}
			>
				Retirer
			</Button>
		</div>
	{/if}
{/snippet}

<!-- Mots proposés restés sur une case qui n'est plus une case texte tapée -->
{#snippet strayPool(blank: TemplateBlank, index: number)}
	{#if (blank.pool?.length ?? 0) > 0 && !typedText.has(index)}
		<div
			class="flex items-center justify-between gap-2 rounded-md border border-destructive/40 p-2 text-xs text-destructive"
			data-testid="mots-proposes-orphelins"
		>
			<p>
				Cette case garde des mots proposés ({blank.pool?.join(' ; ')}), qui ne vont que sur une case
				texte : le modèle ne se générera pas.
			</p>
			<Button
				variant="outline"
				size="sm"
				type="button"
				onclick={() => {
					blank.pool = undefined;
				}}
			>
				Retirer
			</Button>
		</div>
	{/if}
{/snippet}

<div class="space-y-4">
	<!-- Fill in Blanks -->
	{#if questionType === 'fill_in_blanks'}
		<Card.Root>
			<Card.Header>
				<Card.Title>Texte à trous</Card.Title>
			</Card.Header>
			<Card.Content class="space-y-4">
				{#if blanks}
					{#each blanks as blank, index (index)}
						{@const workFigure = workFigures.get(index)}
						{#if workFigure}
							<!-- Figure de travail : jamais notée, se modifie dans l'énoncé -->
							<div
								class="space-y-1 rounded-md border bg-muted/30 p-3"
								data-testid="carte-figure-de-travail"
							>
								<p class="text-sm font-medium">Figure de travail — non notée</p>
								<p class="text-xs text-muted-foreground">
									{workFigure.tools.length > 1 ? 'Outils' : 'Outil'} : {workFigure.tools.join(
										', '
									)}. L'élève peut y tracer pour vérifier ; rien n'est noté. Elle se modifie dans
									l'énoncé.
								</p>
								{#each workFigure.errors as message (message)}
									<p class="text-xs text-destructive">{message}</p>
								{/each}
							</div>
							{@render strayErrors(blank)}
							{@render strayAlsoAccepted(blank, index)}
							{@render strayPool(blank, index)}
						{:else if statement !== undefined && caseKinds[index] === 'choice'}
							<ChoiceCaseEditor
								bind:statement
								ordinal={choiceOrdinal(index)}
								caseNumber={index + 1}
								bind:expectedAnswer={blank.expectedAnswer}
								bind:expectedErrors={blank.expectedErrors}
								editable={!statementShared}
							/>
							{@render strayAlsoAccepted(blank, index)}
							{@render strayPool(blank, index)}
						{:else}
							<div class="flex gap-3">
								<div class="flex-1 space-y-2">
									<Label for="blank-answer-{index}">
										Trou #{index + 1} — Réponse attendue
									</Label>
									<Input
										id="blank-answer-{index}"
										bind:value={blank.expectedAnswer}
										class="font-mono"
									/>
									{#if typedText.has(index)}
										<Label for="blank-also-{index}" class="text-xs text-muted-foreground">
											Autres réponses justes, séparées par « ; » (ex. : pavé ; parallélépipède)
										</Label>
										<Input
											id="blank-also-{index}"
											data-testid="autres-reponses-justes"
											value={(blank.alsoAccepted ?? []).join(' ; ')}
											onchange={(event) =>
												(blank.alsoAccepted = parseWordList(event.currentTarget.value))}
											class="font-mono"
										/>
										<Label for="blank-pool-{index}" class="text-xs text-muted-foreground">
											Mots proposés pendant la frappe, séparés par « ; » (ex. : cône ; cube ; boule)
										</Label>
										<Input
											id="blank-pool-{index}"
											value={(blank.pool ?? []).join(' ; ')}
											onchange={(event) => (blank.pool = parseWordList(event.currentTarget.value))}
											aria-describedby="blank-pool-aide-{index}"
											class="font-mono"
										/>
										<div id="blank-pool-aide-{index}" class="text-xs">
											{#if blank.pool?.length}
												<p class="text-muted-foreground">
													La bonne réponse est toujours ajoutée aux mots proposés. Avec 5 mots ou
													plus, l'élève ne la devine pas.
												</p>
												{#if [blank.expectedAnswer, ...blank.pool].some( (text) => text.includes('{{') )}
													<p class="text-muted-foreground">
														La réponse ou un mot change d'un tirage à l'autre : écris toutes les
														réponses possibles, en toutes lettres. Sinon, en comparant deux tirages,
														l'élève repère la bonne.
													</p>
												{/if}
												{#if !hasEnoughWords(blank.pool, blank.expectedAnswer, blank.alsoAccepted)}
													<p class="text-destructive">{NOT_ENOUGH_WORDS_MESSAGE}</p>
												{/if}
											{/if}
										</div>
									{/if}
									<ExpectedErrorsEditor
										bind:errors={blank.expectedErrors}
										bind:neverChoice={blank.neverChoice}
										caseNumber={index + 1}
										textCase={typedText.has(index)}
									/>
									{@render strayAlsoAccepted(blank, index)}
									{@render strayPool(blank, index)}
								</div>
								<Button
									variant="destructive"
									size="icon"
									onclick={() => removeBlank(index)}
									disabled={blanks.length === 1}
									class="mt-8"
								>
									<Trash2 class="h-4 w-4" />
								</Button>
							</div>
						{/if}
					{/each}
				{/if}

				<Button onclick={addBlank} class="w-full gap-2" variant="outline">
					<Plus class="h-4 w-4" />
					Ajouter un trou
				</Button>

				{#if statement !== undefined && statementShared}
					<p class="text-xs text-muted-foreground">
						Énoncé partagé : les cases choix s'ajoutent dans l'énoncé partagé.
					</p>
				{:else if statement !== undefined}
					<div class="flex flex-wrap gap-2">
						<Button
							variant="outline"
							size="sm"
							type="button"
							class="gap-2"
							onclick={() => addChoiceCase(NEW_CHOICE_CASE)}
						>
							<Plus class="h-4 w-4" />
							Ajouter une case choix
						</Button>
						<Button
							variant="outline"
							size="sm"
							type="button"
							onclick={() => addChoiceCase(TRUE_FALSE_CASE)}
						>
							Vrai / Faux
						</Button>
					</div>
				{/if}

				<p class="text-xs text-muted-foreground">
					Les trous sont positionnels par index dans l'énoncé
				</p>
			</Card.Content>
		</Card.Root>
	{/if}
</div>
