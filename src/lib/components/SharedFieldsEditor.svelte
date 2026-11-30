<!--
	Shared Fields Editor
	====================

	Card with 7 collapsible sub-sections for shared variation defaults:
	1. Shared statement
	2. Shared variables
	3. Shared correction
	4. Required form
	5. Blank defaults (precision, form, unit)
	6. Validation rules (JSON)
	7. Answer formats (JSON)

	All value props are $bindable().
-->

<script lang="ts">
	import type { QuestionVariable, PrecisionType } from '#lib/questions/types.ts';
	import type { TemplateMarkdown } from '#lib/ubumark/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Collapsible from '#lib/components/ui/collapsible/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import VariableEditor from './VariableEditor.svelte';
	import { MarkdownEditor } from '#lib/components/markdown/index.ts';
	import MySelect from './MySelect.svelte';
	import MyCheckbox from './MyCheckbox.svelte';
	import PrecisionEditor from './PrecisionEditor.svelte';
	import { ChevronDown, CircleQuestionMark } from '@lucide/svelte';
	import {
		ACCEPTABLE_PLACEHOLDER,
		FORM_MESSAGE_PLACEHOLDER,
		REQUIRED_FORM_OPTIONS
	} from '#lib/questions/form-options.ts';
	import { IMPOSSIBLE_LABEL_MAX } from '#lib/questions/impossible-answer.ts';
	import type { CalculusEditorState } from '#lib/questions/calculus/calculus-editor.ts';

	interface Props {
		open: boolean;
		sharedStatement: TemplateMarkdown;
		sharedVariables: QuestionVariable[];
		sharedCorrectionString: string;
		sharedRequiredFormSelect: string;
		sharedRequiredFormPattern: string;
		sharedRequiredFormAcceptable: string;
		/** Message de l'auteur quand le motif n'est pas respecté (n° 75) */
		sharedRequiredFormMessage: string;
		sharedBlankPrecision: PrecisionType;
		sharedBlankRequiredFormSelect: string;
		sharedBlankRequiredFormPattern: string;
		sharedBlankRequiredFormAcceptable: string;
		sharedBlankRequiredFormMessage: string;
		sharedBlankUnitExpected: boolean;
		sharedBlankUnitRequired: string;
		sharedBlankAcceptDecimal: boolean;
		/** Argument : une réponse juste à un multiple de 2π près est juste */
		sharedBlankAngleModulo: boolean;
		/** Case : `\binom{32}{5}`, `6!` justes (notation combinatoire non calculée) */
		sharedBlankAcceptCombinatorial: boolean;
		/** Case : `12,5 %` juste pour 1/8 (un pourcentage est une proportion) */
		sharedBlankAcceptPercent: boolean;
		sharedBlankIntervals: boolean;
		/** Case intervalles : une borne fermée attendue peut être ouverte */
		sharedBlankOpenableBounds: boolean;
		sharedBlankEquation: boolean;
		sharedBlankVector: boolean;
		sharedBlankVectorCollinear: boolean;
		sharedBlankMatrix: boolean;
		/** Case ordinaire : bouton « impossible » (la réponse peut ne pas exister) */
		sharedBlankImpossible: boolean;
		/** Texte du bouton « impossible » */
		sharedBlankImpossibleLabel: string;
		/** Case « primitive » ou « solution-ed » et ses champs */
		sharedBlankCalculus: CalculusEditorState;
		sharedValidationRulesJson: string;
		sharedAnswerFormatsJson: string;
		sharedVariableHelpOpen: boolean;
	}

	let {
		open = $bindable(),
		sharedStatement = $bindable(),
		sharedVariables = $bindable(),
		sharedCorrectionString = $bindable(),
		sharedRequiredFormSelect = $bindable(),
		sharedRequiredFormPattern = $bindable(),
		sharedRequiredFormAcceptable = $bindable(),
		sharedRequiredFormMessage = $bindable(),
		sharedBlankPrecision = $bindable(),
		sharedBlankRequiredFormSelect = $bindable(),
		sharedBlankRequiredFormPattern = $bindable(),
		sharedBlankRequiredFormAcceptable = $bindable(),
		sharedBlankRequiredFormMessage = $bindable(),
		sharedBlankUnitExpected = $bindable(),
		sharedBlankUnitRequired = $bindable(),
		sharedBlankAcceptDecimal = $bindable(),
		sharedBlankAngleModulo = $bindable(),
		sharedBlankAcceptCombinatorial = $bindable(),
		sharedBlankAcceptPercent = $bindable(),
		sharedBlankIntervals = $bindable(),
		sharedBlankOpenableBounds = $bindable(),
		sharedBlankEquation = $bindable(),
		sharedBlankVector = $bindable(),
		sharedBlankVectorCollinear = $bindable(),
		sharedBlankMatrix = $bindable(),
		sharedBlankImpossible = $bindable(),
		sharedBlankImpossibleLabel = $bindable(),
		sharedBlankCalculus = $bindable(),
		sharedValidationRulesJson = $bindable(),
		sharedAnswerFormatsJson = $bindable(),
		sharedVariableHelpOpen = $bindable()
	}: Props = $props();

	// JSON validation feedback (derived from bound props)
	let validationRulesJsonError = $derived.by(() => {
		const trimmed = sharedValidationRulesJson.trim();
		if (!trimmed || trimmed === '[]') return '';
		try {
			const parsed = JSON.parse(trimmed);
			if (!Array.isArray(parsed)) return 'Doit être un tableau JSON';
			return '';
		} catch (e) {
			return e instanceof Error ? e.message : 'JSON invalide';
		}
	});

	let answerFormatsJsonError = $derived.by(() => {
		const trimmed = sharedAnswerFormatsJson.trim();
		if (!trimmed || trimmed === '{}') return '';
		try {
			const parsed = JSON.parse(trimmed);
			if (typeof parsed !== 'object' || Array.isArray(parsed) || parsed === null)
				return 'Doit être un objet JSON';
			return '';
		} catch (e) {
			return e instanceof Error ? e.message : 'JSON invalide';
		}
	});

	// Local collapsible states
	let statementOpen = $state(false);
	let variablesOpen = $state(true);
	let correctionOpen = $state(false);
	let requiredFormOpen = $state(false);
	let blankDefaultsOpen = $state(false);
	let validationOpen = $state(false);
	let formatsOpen = $state(false);
</script>

<Card.Root>
	<Card.Header>
		<Collapsible.Root bind:open>
			<Collapsible.Trigger
				class="flex w-full items-center justify-between rounded-md p-2 transition-colors hover:bg-muted/50"
			>
				<Card.Title>Champs partagés</Card.Title>
				<ChevronDown class="h-4 w-4 transition-transform duration-200 {open ? 'rotate-180' : ''}" />
			</Collapsible.Trigger>
			<Card.Description>Valeurs par défaut héritées par toutes les variations</Card.Description>
			<Collapsible.Content>
				<Card.Content class="space-y-4">
					<!-- 1. Énoncé partagé -->
					<Collapsible.Root bind:open={statementOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Énoncé partagé</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {statementOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="pt-2">
							<MarkdownEditor
								bind:value={sharedStatement}
								showParameterization={true}
								variables={sharedVariables}
								placeholder="Énoncé partagé par toutes les variations..."
								rows={4}
							/>
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 2. Variables partagées -->
					<Collapsible.Root bind:open={variablesOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="flex items-center gap-2 text-sm font-medium">
								Variables partagées
								<button
									type="button"
									onclick={(e) => {
										e.stopPropagation();
										sharedVariableHelpOpen = true;
									}}
									class="text-muted-foreground transition-colors hover:text-foreground"
									aria-label="Aide sur les variables partagées"
								>
									<CircleQuestionMark class="h-4 w-4" />
								</button>
							</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {variablesOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="pt-2">
							<VariableEditor
								bind:variables={sharedVariables}
								bind:helpDialogOpen={sharedVariableHelpOpen}
							/>
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 3. Correction partagée -->
					<Collapsible.Root bind:open={correctionOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Correction partagée</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {correctionOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="pt-2">
							<MarkdownEditor
								bind:value={sharedCorrectionString}
								showParameterization={true}
								variables={sharedVariables}
								placeholder="Correction partagée par toutes les variations..."
								rows={4}
							/>
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 4. Forme requise -->
					<Collapsible.Root bind:open={requiredFormOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Forme requise</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {requiredFormOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="space-y-2 pt-2">
							<MySelect
								type="single"
								bind:value={sharedRequiredFormSelect}
								items={[...REQUIRED_FORM_OPTIONS]}
							/>
							{#if sharedRequiredFormSelect === 'custom'}
								<Input
									type="text"
									bind:value={sharedRequiredFormPattern}
									placeholder="Pattern personnalisé (ex: a:integer * b:integer)"
								/>
								<Input
									type="text"
									bind:value={sharedRequiredFormAcceptable}
									placeholder={ACCEPTABLE_PLACEHOLDER}
								/>
								<Input
									type="text"
									bind:value={sharedRequiredFormMessage}
									placeholder={FORM_MESSAGE_PLACEHOLDER}
									aria-label="Message si la forme n’est pas respectée"
								/>
							{/if}
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 5. Paramètres des trous (blankDefaults) -->
					<Collapsible.Root bind:open={blankDefaultsOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Paramètres des trous</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {blankDefaultsOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="space-y-4 pt-2">
							<div class="space-y-2">
								<Label>Précision</Label>
								<PrecisionEditor bind:precision={sharedBlankPrecision} />
							</div>
							<div class="space-y-2">
								<Label>Forme requise (trous)</Label>
								<MySelect
									type="single"
									bind:value={sharedBlankRequiredFormSelect}
									items={[...REQUIRED_FORM_OPTIONS]}
								/>
								{#if sharedBlankRequiredFormSelect === 'custom'}
									<Input
										type="text"
										bind:value={sharedBlankRequiredFormPattern}
										placeholder="Pattern personnalisé"
									/>
									<Input
										type="text"
										bind:value={sharedBlankRequiredFormAcceptable}
										placeholder={ACCEPTABLE_PLACEHOLDER}
									/>
									<Input
										type="text"
										bind:value={sharedBlankRequiredFormMessage}
										placeholder={FORM_MESSAGE_PLACEHOLDER}
										aria-label="Message si la forme n’est pas respectée"
									/>
								{/if}
							</div>
							<div class="space-y-2">
								<MyCheckbox bind:checked={sharedBlankUnitExpected} label="Unité requise" />
								{#if sharedBlankUnitExpected}
									<Input
										type="text"
										bind:value={sharedBlankUnitRequired}
										placeholder="Unité imposée (ex: m, kg, cm²)"
									/>
								{/if}
							</div>
							<!-- Attendu 1/2 : 0,5 est juste (décimal exact, même valeur) -->
							<MyCheckbox
								bind:checked={sharedBlankAcceptDecimal}
								label="Accepter le décimal exact"
							/>
							<!-- Proportion : 12,5 % juste pour 1/8 (pourcentage de même valeur) -->
							<MyCheckbox
								bind:checked={sharedBlankAcceptPercent}
								label="Accepter le pourcentage d’une proportion (12,5 % pour 1/8)"
							/>
							<!-- « Donne un argument de z » : -7π/4 juste pour π/4 (à 2π près) -->
							<MyCheckbox
								bind:checked={sharedBlankAngleModulo}
								label="Angle juste à 2π près (un argument)"
							/>
							<!-- Dénombrement : \binom{32}{5}, 6!, 10!/7! justes sans calcul (bac) -->
							<MyCheckbox
								bind:checked={sharedBlankAcceptCombinatorial}
								label="Accepter la notation combinatoire (n!, coefficient binomial)"
							/>
							<!-- Ensemble de solutions : ]-∞;-2[∪]3;+∞[ (clavier « Intervalles ») -->
							<MyCheckbox
								bind:checked={sharedBlankIntervals}
								label="Réponse : ensemble en intervalles"
							/>
							{#if sharedBlankIntervals}
								<!-- Croissance, convexité : ]2;+∞[ juste pour [2;+∞[ (jamais l'inverse) -->
								<MyCheckbox
									bind:checked={sharedBlankOpenableBounds}
									label="Intervalles : une borne fermée peut être ouverte (pas pour une inéquation)"
								/>
							{/if}
							<!-- Équation de droite ou de cercle : y=2x+1 juste pour 2x-y+1=0 -->
							<MyCheckbox
								bind:checked={sharedBlankEquation}
								label="Réponse : équation (droite, cercle)"
							/>
							<!-- Vecteur dans une case : (2;-3) ou en colonne (clavier « Vecteur ») -->
							<MyCheckbox
								bind:checked={sharedBlankVector}
								label="Réponse : vecteur (coordonnées)"
							/>
							{#if sharedBlankVector}
								<!-- Vecteur normal, directeur : (-4;6) juste pour (2;-3) -->
								<MyCheckbox
									bind:checked={sharedBlankVectorCollinear}
									label="Vecteur : tout vecteur colinéaire non nul est juste"
								/>
							{/if}
							<!-- Matrice dans une case : coefficients comparés par valeur (clavier « Matrice ») -->
							<MyCheckbox bind:checked={sharedBlankMatrix} label="Réponse : matrice" />
							<!-- Case ordinaire : bouton « pas factorisable » quand la réponse peut ne pas exister -->
							{#if !sharedBlankIntervals && !sharedBlankEquation && !sharedBlankVector && !sharedBlankMatrix && !sharedBlankCalculus.primitive && !sharedBlankCalculus.solution && !sharedBlankCalculus.resolution && !sharedBlankCalculus.parametric}
								<MyCheckbox
									bind:checked={sharedBlankImpossible}
									label="Bouton « impossible » (la réponse peut ne pas exister)"
								/>
								{#if sharedBlankImpossible}
									<div class="space-y-1 pl-6">
										<Input
											type="text"
											bind:value={sharedBlankImpossibleLabel}
											maxlength={IMPOSSIBLE_LABEL_MAX}
											aria-label="Texte du bouton"
											placeholder="Texte du bouton"
										/>
										<p class="text-xs text-muted-foreground">
											Sur les tirages sans réponse, écrire impossible comme réponse attendue (par
											ex.
											{'{{if:delta<0|impossible|…}}'}).
										</p>
									</div>
								{/if}
							{/if}
							<!-- Primitive de f : x^3+C juste pour 3x^2 (dérivée de la réponse comparée à f) -->
							<MyCheckbox
								bind:checked={sharedBlankCalculus.primitive}
								label="Réponse : primitive d'une fonction"
							/>
							{#if sharedBlankCalculus.primitive}
								<div class="space-y-2 pl-6">
									<Input
										type="text"
										bind:value={sharedBlankCalculus.integrand}
										placeholder="Fonction f à intégrer (ex: {'{{a}}'}x^2)"
										aria-label="Fonction à intégrer"
									/>
									<Input
										type="text"
										bind:value={sharedBlankCalculus.interval}
										placeholder="Intervalle facultatif (ex: ]0;+\infty[)"
										aria-label="Intervalle"
									/>
									<Input
										type="text"
										bind:value={sharedBlankCalculus.variable}
										placeholder="Variable (défaut : x)"
										aria-label="Variable"
									/>
								</div>
							{/if}
							<!-- Solution d'équation différentielle : vérifiée par substitution -->
							<MyCheckbox
								bind:checked={sharedBlankCalculus.solution}
								label="Réponse : solution d'une équation différentielle"
							/>
							{#if sharedBlankCalculus.solution}
								<div class="space-y-2 pl-6">
									<Input
										type="text"
										bind:value={sharedBlankCalculus.equation}
										placeholder="Équation du 1er ordre (ex: y'=2y-6)"
										aria-label="Équation différentielle"
									/>
									<MyCheckbox
										bind:checked={sharedBlankCalculus.general}
										label="Solution générale attendue (avec une constante)"
									/>
									{#if !sharedBlankCalculus.general}
										<Input
											type="text"
											bind:value={sharedBlankCalculus.initial}
											placeholder="Condition initiale facultative (ex: y(0)=4)"
											aria-label="Condition initiale"
										/>
									{/if}
									<Input
										type="text"
										bind:value={sharedBlankCalculus.functionName}
										placeholder="Fonction inconnue (défaut : y)"
										aria-label="Fonction inconnue"
									/>
									<Input
										type="text"
										bind:value={sharedBlankCalculus.variable}
										placeholder="Variable (défaut : x)"
										aria-label="Variable"
									/>
								</div>
							{/if}
							<!-- Équation résolue ligne par ligne : chaque ligne a les mêmes solutions que
							     la précédente, la dernière est « x = … » (case seule dans $$?$$) -->
							<MyCheckbox
								bind:checked={sharedBlankCalculus.resolution}
								label="Réponse : équation résolue ligne par ligne"
							/>
							{#if sharedBlankCalculus.resolution}
								<div class="space-y-2 pl-6">
									<Input
										type="text"
										bind:value={sharedBlankCalculus.equation}
										placeholder="Équation de l'énoncé (ex: {'{{a}}'}x+{'{{b}}'}={'{{c}}'})"
										aria-label="Équation de l'énoncé"
									/>
									<Input
										type="text"
										bind:value={sharedBlankCalculus.variable}
										placeholder="Inconnue (défaut : x)"
										aria-label="Inconnue"
									/>
									<Input
										type="text"
										inputmode="numeric"
										bind:value={sharedBlankCalculus.minLines}
										placeholder="Lignes exigées (défaut : 1, x = … seul accepté)"
										aria-label="Nombre de lignes exigé"
									/>
									<p class="text-xs text-muted-foreground">
										Case seule dans un bloc $$?$$ ; réponse attendue x = solution.
									</p>
								</div>
							{/if}
							<!-- Droite paramétrique de l'espace : toute représentation de la même droite
							     est juste (case seule dans $$?$$, trois lignes x =, y =, z =) -->
							<MyCheckbox
								bind:checked={sharedBlankCalculus.parametric}
								label="Réponse : représentation paramétrique d'une droite (espace)"
							/>
							{#if sharedBlankCalculus.parametric}
								<p class="pl-6 text-xs text-muted-foreground">
									Case seule dans un bloc $$?$$ ; réponse attendue x=1+2t\\y=2\\z=-1+3t.
								</p>
							{/if}
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 6. Règles de validation -->
					<Collapsible.Root bind:open={validationOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Règles de validation</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {validationOpen
									? 'rotate-180'
									: ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="pt-2">
							<textarea
								class="flex min-h-[80px] w-full rounded-md border bg-background px-3 py-2 font-mono text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:outline-none {validationRulesJsonError
									? 'border-destructive'
									: 'border-input'}"
								bind:value={sharedValidationRulesJson}
								rows={5}
								placeholder="[]"></textarea>
							{#if validationRulesJsonError}
								<p class="mt-1 text-xs text-destructive">{validationRulesJsonError}</p>
							{:else}
								<p class="mt-1 text-xs text-muted-foreground">Format JSON (tableau de règles)</p>
							{/if}
						</Collapsible.Content>
					</Collapsible.Root>

					<!-- 7. Formats de réponse -->
					<Collapsible.Root bind:open={formatsOpen}>
						<Collapsible.Trigger
							class="flex w-full items-center justify-between rounded-md border-b p-2 transition-colors hover:bg-muted/50"
						>
							<span class="text-sm font-medium">Formats de réponse</span>
							<ChevronDown
								class="h-4 w-4 transition-transform duration-200 {formatsOpen ? 'rotate-180' : ''}"
							/>
						</Collapsible.Trigger>
						<Collapsible.Content class="pt-2">
							<textarea
								class="flex min-h-[80px] w-full rounded-md border bg-background px-3 py-2 font-mono text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:outline-none {answerFormatsJsonError
									? 'border-destructive'
									: 'border-input'}"
								bind:value={sharedAnswerFormatsJson}
								rows={5}
								placeholder={'{}'}></textarea>
							{#if answerFormatsJsonError}
								<p class="mt-1 text-xs text-destructive">{answerFormatsJsonError}</p>
							{:else}
								<p class="mt-1 text-xs text-muted-foreground">
									Format JSON (clé = nom de variable, valeur = format)
								</p>
							{/if}
						</Collapsible.Content>
					</Collapsible.Root>
				</Card.Content>
			</Collapsible.Content>
		</Collapsible.Root>
	</Card.Header>
</Card.Root>
