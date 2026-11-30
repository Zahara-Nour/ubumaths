<!--
	EchiquierTableau.svelte
	=======================

	Le dessin d'un bloc ```echiquier (chantier `outil-echiquier`, outil n° 67) : un tableau dont
	les en-têtes de lignes sont des grandeurs et les en-têtes de colonnes des objets, les
	données dans les cases.

	- En lecture : du texte.
	- En saisie (`saisie`) : chaque en-tête et chaque case est une liste (MySelect) ; une croix
	  retire une ligne ou une colonne ; « + Ligne » et « + Colonne », sous le tableau, en ajoutent. Un en-tête déjà
	  pris ailleurs n'est plus proposé.
	- `verdict` : bord vert (juste) ou rouge (faux) ; en-têtes et cases fausses en rouge.

	@module components/markdown/nodes/EchiquierTableau
-->
<script lang="ts">
	import MySelect from '#lib/components/MySelect.svelte';
	import type { TableauEchiquier } from '#lib/ubumark/utils/echiquier-answer.ts';
	import { cleEchiquier } from '#lib/ubumark/parser/echiquier-parser.ts';

	interface Saisie {
		choixLignes: readonly string[];
		choixColonnes: readonly string[];
		donnees: readonly string[];
		onchange: (tableau: TableauEchiquier) => void;
	}

	interface Props {
		tableau: TableauEchiquier;
		/** Les listes et les boutons ; absent : en lecture */
		saisie?: Saisie;
		/** true : bord vert ; false : bord rouge ; null : neutre */
		verdict?: boolean | null;
		lignesFausses?: readonly number[];
		colonnesFausses?: readonly number[];
		casesFausses?: readonly (readonly [number, number])[];
		/** Listes et boutons désactivés (après la validation) */
		verrouille?: boolean;
		label: string;
	}

	let {
		tableau,
		saisie,
		verdict = null,
		lignesFausses = [],
		colonnesFausses = [],
		casesFausses = [],
		verrouille = false,
		label
	}: Props = $props();

	/** Valeur d'une case sans donnée dans sa liste (bits-ui ne garde pas une valeur vide) */
	const VIDE = '__vide__';

	const etat = $derived(verdict === true ? 'juste' : verdict === false ? 'faux' : 'neutre');

	/** Les en-têtes proposés à un en-tête : sauf ceux déjà pris par les autres */
	function itemsEnTete(choix: readonly string[], pris: readonly string[], rang: number) {
		const autres = new Set(pris.filter((_, i) => i !== rang).map(cleEchiquier));
		return choix.filter((t) => !autres.has(cleEchiquier(t))).map((t) => ({ value: t, label: t }));
	}

	const itemsDonnees = $derived(
		saisie
			? [{ value: VIDE, label: '—' }, ...saisie.donnees.map((d) => ({ value: d, label: d }))]
			: []
	);

	const peutAjouterLigne = $derived(
		saisie !== undefined && tableau.lignes.length < saisie.choixLignes.length
	);
	const peutAjouterColonne = $derived(
		saisie !== undefined && tableau.colonnes.length < saisie.choixColonnes.length
	);

	const caseFausse = (l: number, c: number) =>
		casesFausses.some(([fl, fc]) => fl === l && fc === c);

	const nomLigne = (l: number) => tableau.lignes[l] || `ligne ${l + 1}`;
	const nomColonne = (c: number) => tableau.colonnes[c] || `colonne ${c + 1}`;

	function ecrire(tableauNeuf: TableauEchiquier) {
		saisie?.onchange(tableauNeuf);
	}

	function choisirLigne(l: number, valeur: string) {
		ecrire({ ...tableau, lignes: tableau.lignes.map((t, i) => (i === l ? valeur : t)) });
	}

	function choisirColonne(c: number, valeur: string) {
		ecrire({ ...tableau, colonnes: tableau.colonnes.map((t, i) => (i === c ? valeur : t)) });
	}

	function choisirCase(l: number, c: number, valeur: string) {
		const donnee = valeur === VIDE ? '' : valeur;
		ecrire({
			...tableau,
			cases: tableau.cases.map((ligne, i) =>
				i === l ? ligne.map((d, j) => (j === c ? donnee : d)) : ligne
			)
		});
	}

	function ajouterLigne() {
		ecrire({
			...tableau,
			lignes: [...tableau.lignes, ''],
			cases: [...tableau.cases, tableau.colonnes.map(() => '')]
		});
	}

	function ajouterColonne() {
		ecrire({
			...tableau,
			colonnes: [...tableau.colonnes, ''],
			cases: tableau.cases.map((ligne) => [...ligne, ''])
		});
	}

	function retirerLigne(l: number) {
		ecrire({
			...tableau,
			lignes: tableau.lignes.filter((_, i) => i !== l),
			cases: tableau.cases.filter((_, i) => i !== l)
		});
	}

	function retirerColonne(c: number) {
		ecrire({
			...tableau,
			colonnes: tableau.colonnes.filter((_, i) => i !== c),
			cases: tableau.cases.map((ligne) => ligne.filter((_, j) => j !== c))
		});
	}
</script>

<div data-echiquier data-etat={etat}>
	<div class="echiquier-cadre">
		<table class="echiquier" aria-label={label}>
			<thead>
				<tr>
					<td class="echiquier-coin" aria-hidden="true"></td>
					{#each tableau.colonnes as colonne, c (c)}
						<th
							scope="col"
							class="echiquier-entete"
							class:echiquier-faux={colonnesFausses.includes(c)}
							data-echiquier-colonne={c}
						>
							{#if saisie}
								<div class="echiquier-entete-saisie">
									<MySelect
										value={colonne}
										items={itemsEnTete(saisie.choixColonnes, tableau.colonnes, c)}
										placeholder="Objet…"
										fitContent
										disabled={verrouille}
										triggerAriaLabel="Colonne {c + 1} : {colonne || 'à choisir'}"
										onValueChange={(v: string) => choisirColonne(c, v)}
									/>
									{#if tableau.colonnes.length > 1 && !verrouille}
										<button
											type="button"
											class="echiquier-retirer"
											aria-label="Retirer la colonne {nomColonne(c)}"
											onclick={() => retirerColonne(c)}>×</button
										>
									{/if}
								</div>
							{:else}
								{colonne}
							{/if}
						</th>
					{/each}
				</tr>
			</thead>
			<tbody>
				{#each tableau.lignes as ligne, l (l)}
					<tr>
						<th
							scope="row"
							class="echiquier-entete"
							class:echiquier-faux={lignesFausses.includes(l)}
							data-echiquier-ligne={l}
						>
							{#if saisie}
								<div class="echiquier-entete-saisie">
									<MySelect
										value={ligne}
										items={itemsEnTete(saisie.choixLignes, tableau.lignes, l)}
										placeholder="Grandeur…"
										fitContent
										disabled={verrouille}
										triggerAriaLabel="Ligne {l + 1} : {ligne || 'à choisir'}"
										onValueChange={(v: string) => choisirLigne(l, v)}
									/>
									{#if tableau.lignes.length > 1 && !verrouille}
										<button
											type="button"
											class="echiquier-retirer"
											aria-label="Retirer la ligne {nomLigne(l)}"
											onclick={() => retirerLigne(l)}>×</button
										>
									{/if}
								</div>
							{:else}
								{ligne}
							{/if}
						</th>
						{#each tableau.colonnes as _, c (c)}
							{@const donnee = tableau.cases[l]?.[c] ?? ''}
							<td
								class="echiquier-case"
								class:echiquier-faux={caseFausse(l, c)}
								data-echiquier-case="{l},{c}"
							>
								{#if saisie}
									<MySelect
										value={donnee === '' ? VIDE : donnee}
										items={itemsDonnees}
										placeholder="—"
										fitContent
										disabled={verrouille}
										triggerAriaLabel="Case {nomLigne(l)}, {nomColonne(c)} : {donnee || 'vide'}"
										onValueChange={(v: string) => choisirCase(l, c, v)}
									/>
								{:else}
									{donnee}
								{/if}
							</td>
						{/each}
					</tr>
				{/each}
			</tbody>
		</table>
	</div>
	{#if saisie && !verrouille}
		<!-- Sous le tableau, pas à sa droite : visibles sur téléphone sans faire défiler -->
		<div class="echiquier-ajout">
			<button
				type="button"
				class="echiquier-ajouter"
				disabled={!peutAjouterLigne}
				onclick={ajouterLigne}>+ Ligne</button
			>
			<button
				type="button"
				class="echiquier-ajouter"
				disabled={!peutAjouterColonne}
				onclick={ajouterColonne}>+ Colonne</button
			>
		</div>
	{/if}
</div>

<style>
	/* Tableau plus large que l'écran (téléphone) : il défile seul, pas la page */
	.echiquier-cadre {
		max-width: 100%;
		overflow-x: auto;
	}

	.echiquier {
		margin-inline: auto;
		border-collapse: collapse;
		font-size: 0.95rem;
	}

	.echiquier-entete,
	.echiquier-case {
		padding: 0.3rem 0.5rem;
		border: 1px solid var(--color-muted-foreground);
		text-align: center;
		white-space: nowrap;
		background: var(--color-background);
		color: var(--color-foreground);
	}

	.echiquier-entete {
		font-weight: 600;
		background: var(--color-muted);
	}

	[data-etat='juste'] .echiquier-entete,
	[data-etat='juste'] .echiquier-case {
		border-color: var(--color-success);
		border-width: 2px;
	}

	[data-etat='faux'] .echiquier-entete,
	[data-etat='faux'] .echiquier-case {
		border-color: var(--color-destructive);
		border-width: 2px;
	}

	.echiquier-faux {
		color: var(--color-destructive);
		font-weight: 700;
		text-decoration: line-through;
	}

	.echiquier-entete-saisie {
		display: flex;
		align-items: center;
		justify-content: center;
		gap: 0.25rem;
	}

	.echiquier-retirer {
		width: 1.5rem;
		height: 1.5rem;
		border-radius: 9999px;
		color: var(--color-muted-foreground);
		line-height: 1;
	}

	.echiquier-retirer:hover {
		color: var(--color-destructive);
		background: var(--color-background);
	}

	.echiquier-ajout {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 0.5rem;
		margin-top: 0.5rem;
	}

	.echiquier-ajouter {
		padding: 0.2rem 0.6rem;
		border: 1px dashed var(--color-muted-foreground);
		border-radius: 0.375rem;
		font-size: 0.85rem;
		color: var(--color-foreground);
		white-space: nowrap;
	}

	.echiquier-ajouter:disabled {
		opacity: 0.4;
	}
</style>
