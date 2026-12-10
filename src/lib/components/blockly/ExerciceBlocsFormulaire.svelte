<!--
  ExerciceBlocsFormulaire.svelte

  Formulaire d'un exercice Blocs, côté prof (journal `blockly-playground`, PR 2c) : titre,
  consigne, niveau, public ou non, programme de départ (blocs figés : clic droit « Figer ce
  bloc »), solution, cas (valeurs de départ, visibles ou cachés, lignes attendues en mode
  « affichages »), exigences. « Essayer » montre la page de l'élève, vérifiée dans le navigateur
  (le prof a la solution) ; « Enregistrer » refuse une solution qui ne réussit pas ses cas (le
  serveur le revérifie).
-->
<script lang="ts">
	import type * as Blockly from 'blockly';
	import * as BlocklyCore from 'blockly';
	import { Plus, Trash2, Eye, Save, Lock, LockOpen, Copy } from '@lucide/svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import { Textarea } from '#lib/components/ui/textarea/index.ts';
	import MySelect from '#lib/components/MySelect.svelte';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import BlocsBacASable from './BlocsBacASable.svelte';
	import ExerciceBlocsEleve from './ExerciceBlocsEleve.svelte';
	import { figerTout, marquerFiges } from './figer.ts';
	import { CAS_MAX, VARIABLES_DE_DEPART_MAX } from '#lib/shared/blockly/exercices/configuration.ts';
	import {
		BLOCS_PAR_NOM,
		casVide,
		corpsDepuisFormulaire,
		LIBELLES_NIVEAUX,
		NIVEAUX_EXERCICE,
		type CorpsExercice,
		type FormulaireExercice
	} from '#lib/shared/blockly/exercices/formulaire.ts';
	import {
		problemesDeLaSolution,
		verifierExercice
	} from '#lib/shared/blockly/exercices/verification.ts';
	import { resumeDesValeurs } from '#lib/shared/blockly/exercices/saisie.ts';

	// =============================================================================
	// Types
	// =============================================================================

	interface Props {
		initial: FormulaireExercice;
		/** Libellé du bouton d'enregistrement (« Créer l'exercice », « Enregistrer »). */
		libelleEnregistrer: string;
		/**
		 * Envoie le corps ; lève une `Error` au message lisible, avec `problemes` si le serveur
		 * refuse la solution.
		 */
		onenregistrer: (corps: CorpsExercice) => Promise<void>;
	}

	// =============================================================================
	// Constantes
	// =============================================================================

	const NIVEAUX = NIVEAUX_EXERCICE.map((value) => ({ value, label: LIBELLES_NIVEAUX[value] }));

	const MODES = [
		{ value: 'solution', label: 'Comparer à ma solution (affichages et dessin)' },
		{ value: 'affichages', label: 'Comparer aux lignes que j’écris pour chaque cas' }
	];

	// =============================================================================
	// Variables
	// =============================================================================

	let { initial, libelleEnregistrer, onenregistrer }: Props = $props();

	// Copie de travail : le parent ne la relit pas (svelte-ignore : la valeur initiale suffit)
	// svelte-ignore state_referenced_locally
	let f = $state<FormulaireExercice>(structuredClone(initial));

	// Programmes chargés une seule fois dans les éditeurs (jamais réécrits pendant la saisie)
	// svelte-ignore state_referenced_locally
	const departInitial = initial.starter;
	// svelte-ignore state_referenced_locally
	const solutionInitiale = initial.solution;

	let espaceDepart = $state<Blockly.WorkspaceSvg | null>(null);
	let espaceSolution = $state<Blockly.WorkspaceSvg | null>(null);

	let prochaineCle = $state(1000);

	let erreurs = $state<string[]>([]);
	let enregistrement = $state(false);

	/** Configuration figée au clic sur « Essayer » (null : aperçu fermé). */
	let essai = $state<{ cle: number; corps: CorpsExercice } | null>(null);

	/** Cas lancé par « Lancer » dans l'éditeur de la solution. */
	let casSolution = $state('0');

	// =============================================================================
	// État dérivé
	// =============================================================================

	const choixInterdits = $derived(
		BLOCS_PAR_NOM.filter((b) => b.types.every((t) => f.blocsInterdits.includes(t))).map(
			(b) => b.value
		)
	);

	/** Valeurs du cas choisi pour « Lancer » la solution (celles qui se lisent). */
	const lectureCas = $derived(corpsDepuisFormulaire({ ...f, title: f.title || '-' }));
	const casLisibles = $derived(lectureCas.ok ? lectureCas.corps.configuration.cas : []);
	const choixCasSolution = $derived(
		casLisibles.map((cas, i) => ({
			value: String(i),
			label: `Cas ${i + 1} : ${resumeDesValeurs(cas.valeurs)}`
		}))
	);

	// =============================================================================
	// Fonctions
	// =============================================================================

	/** La solution repart du programme de départ (blocs figés compris, qu'elle doit garder). */
	function partirDuDepart(): void {
		if (!espaceSolution) return;
		espaceSolution.clear();
		BlocklyCore.serialization.workspaces.load($state.snapshot(f.starter), espaceSolution);
		marquerFiges(espaceSolution);
	}

	function choisirNiveau(valeur: string): void {
		const niveau = NIVEAUX_EXERCICE.find((n) => n === valeur);
		if (niveau) f.level = niveau;
	}

	function choisirInterdits(valeurs: string[]): void {
		f.blocsInterdits = BLOCS_PAR_NOM.filter((b) => valeurs.includes(b.value)).flatMap(
			(b) => b.types
		);
	}

	function ajouterCas(): void {
		if (f.cas.length >= CAS_MAX) return;
		f.cas.push(casVide(prochaineCle++));
	}

	function retirerCas(cle: number): void {
		if (f.cas.length <= 1) return;
		f.cas = f.cas.filter((c) => c.cle !== cle);
	}

	/** Lit le formulaire et vérifie la solution dans le navigateur ; null si quelque chose manque. */
	function lire(): CorpsExercice | null {
		const lu = corpsDepuisFormulaire(f);
		if (!lu.ok) {
			erreurs = lu.erreurs;
			return null;
		}
		const problemes = problemesDeLaSolution({
			configuration: lu.corps.configuration,
			depart: lu.corps.starter,
			solution: lu.corps.solution
		});
		if (problemes.length > 0) {
			erreurs = ['Ta solution ne réussit pas ses propres cas :', ...problemes];
			return null;
		}
		erreurs = [];
		return lu.corps;
	}

	function handleEssayer(): void {
		const corps = lire();
		essai = corps ? { cle: (essai?.cle ?? 0) + 1, corps } : null;
	}

	async function handleEnregistrer(): Promise<void> {
		if (enregistrement) return;
		const corps = lire();
		if (!corps) return;
		enregistrement = true;
		try {
			await onenregistrer(corps);
		} catch (e) {
			const problemes =
				e instanceof Error && 'problemes' in e && Array.isArray(e.problemes)
					? e.problemes.filter((p): p is string => typeof p === 'string')
					: [];
			erreurs = [e instanceof Error ? e.message : 'Enregistrement impossible.', ...problemes];
		} finally {
			enregistrement = false;
		}
	}

	/** Vérification de l'aperçu : dans le navigateur, avec la solution du formulaire. */
	async function verifierEssai(programme: Record<string, unknown>) {
		if (!essai) throw new Error('Aperçu fermé.');
		const { configuration, starter, solution } = essai.corps;
		return verifierExercice({ configuration, depart: starter, solution }, programme);
	}

	function configurationDeLEleve(corps: CorpsExercice) {
		const { cas, mode, exigences } = corps.configuration;
		return {
			mode,
			exigences,
			casVisibles: cas
				.filter((c) => !c.cache)
				.map((c) =>
					c.affichages ? { valeurs: c.valeurs, affichages: c.affichages } : { valeurs: c.valeurs }
				),
			casCaches: cas.filter((c) => c.cache).length
		};
	}
</script>

<div class="flex flex-col gap-8">
	<section class="flex flex-col gap-4" aria-labelledby="titre-exercice">
		<h2 id="titre-exercice" class="text-lg font-semibold">L’exercice</h2>
		<div class="flex flex-col gap-1">
			<Label for="exercice-titre">Titre</Label>
			<Input id="exercice-titre" bind:value={f.title} maxlength={200} />
		</div>
		<div class="flex flex-col gap-1">
			<Label for="exercice-consigne">Consigne</Label>
			<Textarea id="exercice-consigne" bind:value={f.instructions} rows={4} maxlength={10000} />
		</div>
		<div class="flex flex-wrap items-center gap-6">
			<div class="flex items-center gap-2">
				<Label for="exercice-niveau">Niveau</Label>
				<MySelect
					id="exercice-niveau"
					items={NIVEAUX}
					value={f.level}
					onValueChange={choisirNiveau}
					triggerAriaLabel={`Niveau : ${LIBELLES_NIVEAUX[f.level]}`}
				/>
			</div>
			<MyCheckbox bind:checked={f.is_public} label="Public : visible par tous, même sans compte" />
		</div>
	</section>

	<section class="flex flex-col gap-2" aria-labelledby="titre-depart">
		<h2 id="titre-depart" class="text-lg font-semibold">Programme de départ</h2>
		<p class="text-sm text-muted-foreground">
			Ce que l’élève trouve en ouvrant l’exercice (peut rester vide). Clic droit sur un bloc : «
			Figer ce bloc » ; l’élève ne pourra ni le déplacer, ni le modifier, ni le supprimer.
		</p>
		<BlocsBacASable
			nom="depart"
			depart={departInitial}
			cleSauvegarde={null}
			recommencer={false}
			figer
			classeHauteur="h-[55dvh] min-h-72"
			bind:workspace={espaceDepart}
			onprogramme={(etat) => (f.starter = etat)}
		>
			{#snippet actions()}
				<Button
					variant="outline"
					onclick={() => espaceDepart && figerTout(espaceDepart, true)}
					disabled={!espaceDepart}
				>
					<Lock class="size-4" aria-hidden="true" />
					Tout figer
				</Button>
				<Button
					variant="outline"
					onclick={() => espaceDepart && figerTout(espaceDepart, false)}
					disabled={!espaceDepart}
				>
					<LockOpen class="size-4" aria-hidden="true" />
					Tout libérer
				</Button>
			{/snippet}
		</BlocsBacASable>
	</section>

	<section class="flex flex-col gap-2" aria-labelledby="titre-solution">
		<h2 id="titre-solution" class="text-lg font-semibold">Ta solution</h2>
		<p class="text-sm text-muted-foreground">
			Elle reste cachée. Elle doit garder les blocs figés du départ et réussir tous les cas.
		</p>
		<BlocsBacASable
			nom="solution"
			depart={solutionInitiale}
			cleSauvegarde={null}
			recommencer={false}
			classeHauteur="h-[55dvh] min-h-72"
			valeursDeDepart={casLisibles[Number(casSolution)]?.valeurs}
			bind:workspace={espaceSolution}
			onprogramme={(etat) => (f.solution = etat)}
		>
			{#snippet actions()}
				<Button variant="outline" onclick={partirDuDepart} disabled={!espaceSolution}>
					<Copy class="size-4" aria-hidden="true" />
					Partir du programme de départ
				</Button>
			{/snippet}
			{#snippet enTete()}
				{#if choixCasSolution.length > 1}
					<MySelect
						items={choixCasSolution}
						bind:value={casSolution}
						triggerAriaLabel={`« Lancer » avec le ${choixCasSolution[Number(casSolution)]?.label ?? 'cas 1'}`}
					/>
				{:else if choixCasSolution.length === 1}
					<p class="text-sm text-muted-foreground">
						« Lancer » part du {choixCasSolution[0].label}
					</p>
				{/if}
			{/snippet}
		</BlocsBacASable>
	</section>

	<section class="flex flex-col gap-4" aria-labelledby="titre-cas">
		<h2 id="titre-cas" class="text-lg font-semibold">Vérification</h2>
		<div class="flex flex-wrap items-center gap-2">
			<Label for="exercice-mode">On compare</Label>
			<MySelect
				id="exercice-mode"
				items={MODES}
				value={f.mode}
				onValueChange={(v: string) => (f.mode = v === 'affichages' ? 'affichages' : 'solution')}
				triggerAriaLabel={`On compare : ${MODES.find((m) => m.value === f.mode)?.label ?? ''}`}
			/>
		</div>
		<p class="text-sm text-muted-foreground">
			Chaque cas donne des valeurs aux variables avant le programme. Valeurs : <code>4</code>,
			<code>2,5</code>, <code>vrai</code>, <code>bonjour</code>, <code>"4"</code> (texte),
			<code>[1; 2; 3]</code> (liste). Un cas caché n’est jamais montré à l’élève : il voit seulement s’il
			est réussi.
		</p>

		<ol class="flex flex-col gap-3">
			{#each f.cas as cas, i (cas.cle)}
				<li class="flex flex-col gap-2 rounded-md border border-border p-3">
					<div class="flex flex-wrap items-center justify-between gap-2">
						<p class="font-medium">Cas {i + 1}</p>
						<div class="flex items-center gap-3">
							<MyCheckbox bind:checked={cas.cache} label="Caché" />
							<Button
								variant="ghost"
								size="sm"
								onclick={() => retirerCas(cas.cle)}
								disabled={f.cas.length <= 1}
								aria-label={`Retirer le cas ${i + 1}`}
							>
								<Trash2 class="size-4" aria-hidden="true" />
							</Button>
						</div>
					</div>
					{#each cas.valeurs as valeur, k (k)}
						<div class="flex flex-wrap items-center gap-2">
							<Input
								class="w-36"
								bind:value={valeur.nom}
								placeholder="variable"
								aria-label={`Cas ${i + 1} : nom de la variable ${k + 1}`}
								maxlength={50}
							/>
							<span aria-hidden="true">=</span>
							<Input
								class="min-w-0 flex-1"
								bind:value={valeur.texte}
								placeholder="valeur"
								aria-label={`Cas ${i + 1} : valeur de ${valeur.nom || `la variable ${k + 1}`}`}
							/>
							<Button
								variant="ghost"
								size="sm"
								onclick={() => cas.valeurs.splice(k, 1)}
								aria-label={`Cas ${i + 1} : retirer ${valeur.nom || `la variable ${k + 1}`}`}
							>
								<Trash2 class="size-4" aria-hidden="true" />
							</Button>
						</div>
					{/each}
					<div>
						<Button
							variant="outline"
							size="sm"
							onclick={() => cas.valeurs.push({ nom: '', texte: '' })}
							disabled={cas.valeurs.length >= VARIABLES_DE_DEPART_MAX}
						>
							<Plus class="size-4" aria-hidden="true" />
							Ajouter une variable
						</Button>
					</div>
					{#if f.mode === 'affichages'}
						<div class="flex flex-col gap-1">
							<Label for="cas-{cas.cle}-affichages"
								>Ce que la console doit afficher (une ligne par affichage)</Label
							>
							<Textarea
								id="cas-{cas.cle}-affichages"
								bind:value={cas.affichages}
								rows={3}
								class="font-mono"
							/>
						</div>
					{/if}
				</li>
			{/each}
		</ol>
		<div>
			<Button variant="outline" onclick={ajouterCas} disabled={f.cas.length >= CAS_MAX}>
				<Plus class="size-4" aria-hidden="true" />
				Ajouter un cas
			</Button>
		</div>
	</section>

	<section class="flex flex-col gap-3" aria-labelledby="titre-exigences">
		<h2 id="titre-exigences" class="text-lg font-semibold">Exigences</h2>
		<p class="text-sm text-muted-foreground">
			Vérifiées avant les cas ; l’élève les voit dans la consigne.
		</p>
		<div class="flex flex-wrap gap-6">
			<MyCheckbox bind:checked={f.boucle} label="Doit utiliser une boucle" />
			<MyCheckbox bind:checked={f.condition} label="Doit utiliser une condition" />
			<MyCheckbox bind:checked={f.fonction} label="Doit définir une fonction et s’en servir" />
		</div>
		<div class="flex flex-wrap items-center gap-2">
			<Label for="exercice-blocs-max">Nombre de blocs au plus</Label>
			<Input
				id="exercice-blocs-max"
				class="w-24"
				inputmode="numeric"
				bind:value={f.blocsMax}
				placeholder="—"
			/>
		</div>
		<div class="flex flex-wrap items-center gap-2">
			<Label for="exercice-interdits">Blocs interdits</Label>
			<MySelect
				id="exercice-interdits"
				type="multiple"
				items={[...BLOCS_PAR_NOM]}
				value={choixInterdits}
				onValueChange={choisirInterdits}
				placeholder="Aucun"
				triggerAriaLabel={`Blocs interdits : ${
					choixInterdits.length === 0
						? 'aucun'
						: BLOCS_PAR_NOM.filter((b) => choixInterdits.includes(b.value))
								.map((b) => b.label)
								.join(', ')
				}`}
			/>
		</div>
	</section>

	{#if erreurs.length > 0}
		<div
			class="rounded-md border border-destructive px-3 py-2 text-sm text-destructive"
			role="alert"
		>
			<ul class="list-disc pl-5">
				{#each erreurs as erreur, i (i)}
					<li>{erreur}</li>
				{/each}
			</ul>
		</div>
	{/if}

	<div class="flex flex-wrap gap-2">
		<Button variant="outline" onclick={handleEssayer}>
			<Eye class="size-4" aria-hidden="true" />
			Essayer
		</Button>
		<Button onclick={handleEnregistrer} disabled={enregistrement}>
			<Save class="size-4" aria-hidden="true" />
			{enregistrement ? 'Enregistrement…' : libelleEnregistrer}
		</Button>
	</div>

	{#if essai}
		<section
			class="flex flex-col gap-3 rounded-md border-2 border-dashed border-border p-4"
			aria-labelledby="titre-essai"
		>
			<div class="flex flex-wrap items-center justify-between gap-2">
				<h2 id="titre-essai" class="text-lg font-semibold">Essai : la page de l’élève</h2>
				<Button variant="ghost" size="sm" onclick={() => (essai = null)}>Fermer l’essai</Button>
			</div>
			<p class="text-sm text-muted-foreground">
				« Vérifier » tourne ici, dans ton navigateur. Après une modification du formulaire, clique
				de nouveau sur « Essayer ».
			</p>
			{#key essai.cle}
				<ExerciceBlocsEleve
					nom="essai"
					consigne={essai.corps.instructions}
					configuration={configurationDeLEleve(essai.corps)}
					depart={essai.corps.starter}
					cleSauvegarde={null}
					verifier={verifierEssai}
				/>
			{/key}
		</section>
	{/if}
</div>
