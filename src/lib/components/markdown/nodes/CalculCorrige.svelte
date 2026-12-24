<!--
	CalculCorrige.svelte
	====================

	Corrigé d'une question « programme de calcul » (bloc ```calcul), sans Blockly : les
	programmes écrits en texte (réécrits en écriture canonique, avec les mots des blocs :
	« mettre résultat à », jamais `résultat =`) et le tableau nombre → résultat sur les essais.

	- Avec la réponse de l'élève : son programme, un programme juste, puis le tableau (ce que
	  son programme affiche, ce qu'il fallait afficher) ; les lignes fausses sont marquées.
	- Sans réponse : le programme de référence et ce qu'il affiche.
	- Programme qui tire au hasard (« nombre aléatoire ») : à la place, un tableau des résultats
	  possibles et de leurs chances, tous les cas examinés (`bilan.ts`) ; un seul tableau si le
	  nombre choisi ne sert pas, sinon un par nombre d'essai (les faux d'abord, 3 au plus).
	- Référence inconnue (énoncé masqué d'une évaluation notée, `attendu: ?`) : jamais d'attendu
	  inventé, la colonne de l'élève seule.

	@module components/markdown/nodes/CalculCorrige
-->
<script lang="ts">
	import { executerCalcul } from '#lib/shared/blockly/calcul/interpreteur.ts';
	import {
		ecrireNombreCalcul,
		reecrireCalcul,
		texteVersEtatCalcul
	} from '#lib/shared/blockly/calcul/notation.ts';
	import {
		jugerProgrammeCalcul,
		bilanMuet,
		lireBilansCalcul,
		lireProgrammeCalcul,
		memesAffichages,
		RIEN_AFFICHE
	} from '#lib/shared/blockly/calcul/jugement.ts';
	import {
		comparerBilans,
		ecrireChances,
		memesChances,
		tireAuHasard,
		utiliseNombreChoisi,
		type Bilan,
		type Chances
	} from '#lib/shared/blockly/calcul/bilan.ts';
	import { readExpectedCalculAnswer } from '#lib/ubumark/utils/calcul-answer.ts';
	import { CALCUL_UNAVAILABLE, type CalculNode } from '#lib/ubumark/types/calcul.ts';

	// =============================================================================
	// Types
	// =============================================================================

	interface Props {
		node: CalculNode;
		/** Programme de l'élève (notation texte) ; null : le corrigé seul */
		answer: string | null;
		/** Verdict de la réponse (sans réponse : ignoré) */
		correct?: boolean;
		/** Réponse attendue de la case (`<essais> | <programme>`), prime sur le bloc */
		expected?: string;
	}

	/** Ce qu'un programme affiche pour un nombre ; null : il s'est arrêté sur une erreur */
	type Cellule = number[] | null;

	interface Ligne {
		nombre: number;
		eleve: Cellule;
		reference: Cellule;
		juste: boolean;
	}

	/** Un tableau « résultat → chances », pour un nombre d'essai (null : il ne sert pas) */
	interface TableauDeChances {
		nombre: number | null;
		lignes: { affichage: string; eleve: string | null; reference: string | null; juste: boolean }[];
		/** Résultats non montrés */
		enPlus: number;
	}

	// =============================================================================
	// Constantes
	// =============================================================================

	const LIGNES_MAX = 20;
	const TABLEAUX_MAX = 3;

	// =============================================================================
	// Props
	// =============================================================================

	let { node, answer, correct = false, expected }: Props = $props();

	// =============================================================================
	// État dérivé
	// =============================================================================

	let spec = $derived(node.spec);
	let lu = $derived(expected !== undefined ? readExpectedCalculAnswer(expected) : null);
	let reference = $derived(lu?.attendu ?? spec?.attendu ?? null);
	let essais = $derived(lu?.essais ?? spec?.essais ?? []);
	/** Blocs admis : ceux du niveau de la question (5e sans `niveau:`) */
	let niveau = $derived(lu?.niveau ?? spec?.niveau ?? '5e');

	/** Un des deux programmes tire au hasard : on montre des chances, pas un affichage par nombre */
	let hasard = $derived(
		(answer !== null && tireAuHasard(answer)) || (reference !== null && tireAuHasard(reference))
	);

	/**
	 * Pourquoi le programme de l'élève est faux sans que le tableau le montre : il s'arrête
	 * (premier essai en erreur), n'affiche rien, ou affiche toujours la même chose (référence connue)
	 */
	let messageEleve = $derived.by((): string | null => {
		if (answer === null) return null;
		if (reference !== null) {
			const message = jugerProgrammeCalcul(answer, reference, essais, niveau).message;
			if (message !== undefined) return message;
		}
		if (hasard) {
			const bilans = lireBilansCalcul(answer, essais, niveau);
			if (!bilans.ok) return bilans.message;
			return bilans.bilans.every(bilanMuet) ? RIEN_AFFICHE : null;
		}
		const sorties = lireProgrammeCalcul(answer, essais, niveau);
		if (!sorties.ok) return sorties.message;
		return sorties.sorties.every((s) => s.length === 0) ? RIEN_AFFICHE : null;
	});

	let tableaux = $derived.by((): TableauDeChances[] => {
		if (!hasard) return [];
		const eleve = answer === null ? null : bilans(answer);
		const attendu = reference === null ? null : bilans(reference);
		const programmes = [answer, reference].filter((p) => p !== null);
		const choisi = programmes.some(utiliseNombreChoisi);
		const tous = (choisi ? essais : essais.slice(0, 1)).flatMap((nombre, i) => {
			const tableau = tableauDeChances(
				choisi ? nombre : null,
				eleve?.[i] ?? null,
				attendu?.[i] ?? null
			);
			return tableau ? [tableau] : [];
		});
		const faux = tous.filter((t) => t.lignes.some((l) => !l.juste));
		return (answer !== null && faux.length > 0 ? faux : tous).slice(0, TABLEAUX_MAX);
	});

	let lignes = $derived.by((): Ligne[] => {
		if (hasard) return [];
		const eleve = answer === null ? null : cellules(answer);
		const attendu = reference === null ? null : cellules(reference);
		return essais.map((nombre, i) => {
			const e = eleve?.[i] ?? null;
			const r = attendu?.[i] ?? null;
			return {
				nombre,
				eleve: e,
				reference: r,
				juste: e !== null && r !== null && memesAffichages(e, r)
			};
		});
	});

	// =============================================================================
	// Fonctions
	// =============================================================================

	/** Ce que le programme affiche pour chaque essai ; programme illisible : rien */
	function cellules(texte: string): Cellule[] | null {
		const etat = texteVersEtatCalcul(texte);
		if (!etat.ok) return null;
		return essais.map((nombre) => {
			const resultat = executerCalcul(etat.etat, nombre, niveau);
			return resultat.ok ? resultat.affichages : null;
		});
	}

	/** Bilans du programme sur les essais ; null s'il s'arrête sur une erreur ou a trop de cas */
	function bilans(texte: string): Bilan[] | null {
		const lus = lireBilansCalcul(texte, essais, niveau);
		return lus.ok ? lus.bilans : null;
	}

	function tableauDeChances(
		nombre: number | null,
		eleve: Bilan | null,
		attendu: Bilan | null
	): TableauDeChances | null {
		const seul = eleve ?? attendu;
		if (seul === null) return null;
		const chances = (bilan: Bilan | null, c: Chances) =>
			bilan ? ecrireChances(c, bilan.equiprobables ? bilan.cas : 1) : null;
		const toutes = comparerBilans(eleve ?? seul, attendu ?? seul).map((ligne) => ({
			affichage: ecrire(ligne.affichages),
			eleve: chances(eleve, ligne.a),
			reference: chances(attendu, ligne.b),
			juste: memesChances(ligne.a, ligne.b)
		}));
		// Coupé : les lignes fausses d'abord comptent ; elles restent dans l'ordre des résultats
		const montrees =
			toutes.length > LIGNES_MAX && toutes.slice(0, LIGNES_MAX).every((l) => l.juste)
				? [...toutes.filter((l) => !l.juste), ...toutes.filter((l) => l.juste)]
				: toutes;
		return {
			nombre,
			lignes: montrees.slice(0, LIGNES_MAX),
			enPlus: Math.max(0, toutes.length - LIGNES_MAX)
		};
	}

	function ecrire(cellule: Cellule): string {
		if (cellule === null) return 'erreur';
		if (cellule.length === 0) return 'rien';
		return cellule.map(ecrireNombreCalcul).join(' ; ');
	}
</script>

{#if spec === null}
	<div
		class="rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground"
	>
		{CALCUL_UNAVAILABLE}
	</div>
{:else}
	<div class="calcul-corrige flex max-w-xl flex-col gap-2 text-sm">
		{#if answer !== null}
			<p>
				<span class="text-muted-foreground">Ton programme :</span>
				<code class="calcul-code">{reecrireCalcul(answer)}</code>
			</p>
		{/if}
		{#if reference !== null}
			<p>
				<span class="text-muted-foreground">Un programme juste :</span>
				<code class="calcul-code">{reecrireCalcul(reference)}</code>
			</p>
		{/if}
		{#each tableaux as tableau (tableau.nombre)}
			{#if tableau.nombre !== null}
				<p class="text-muted-foreground">Avec le nombre {ecrireNombreCalcul(tableau.nombre)} :</p>
			{/if}
			<table class="calcul-tableau w-auto border-collapse">
				<caption class="sr-only">Ce que les programmes peuvent afficher, et leurs chances</caption>
				<thead>
					<tr>
						<th scope="col">Résultat affiché</th>
						{#if tableau.lignes[0]?.eleve !== null}
							<th scope="col">Avec ton programme</th>
						{/if}
						{#if tableau.lignes[0]?.reference !== null}
							<th scope="col">{answer !== null ? 'Il fallait' : 'Chances'}</th>
						{/if}
					</tr>
				</thead>
				<tbody>
					{#each tableau.lignes as ligne, i (i)}
						<tr
							data-juste={ligne.eleve !== null && ligne.reference !== null
								? ligne.juste
								: undefined}
						>
							<th scope="row">{ligne.affichage}</th>
							{#if ligne.eleve !== null}
								<td class={['whitespace-nowrap', !ligne.juste && 'calcul-cellule-fausse']}>
									{ligne.eleve}
								</td>
							{/if}
							{#if ligne.reference !== null}
								<td class="whitespace-nowrap">{ligne.reference}</td>
							{/if}
						</tr>
					{/each}
				</tbody>
			</table>
			{#if tableau.enPlus > 0}
				<p class="text-muted-foreground">
					… et {tableau.enPlus}
					{tableau.enPlus > 1 ? 'autres résultats' : 'autre résultat'}.
				</p>
			{/if}
		{/each}
		{#if !hasard && essais.length > 0 && (answer !== null || reference !== null)}
			<table class="calcul-tableau w-auto border-collapse">
				<caption class="sr-only">Ce que les programmes affichent pour chaque nombre</caption>
				<thead>
					<tr>
						<th scope="col">Nombre choisi</th>
						{#if answer !== null}
							<th scope="col">Ton programme affiche</th>
						{/if}
						{#if reference !== null}
							<th scope="col">{answer !== null ? 'Il fallait afficher' : 'Le programme affiche'}</th
							>
						{/if}
					</tr>
				</thead>
				<tbody>
					{#each lignes as ligne (ligne.nombre)}
						<tr data-juste={answer !== null && reference !== null ? ligne.juste : undefined}>
							<th scope="row">{ecrireNombreCalcul(ligne.nombre)}</th>
							{#if answer !== null}
								<td class={reference !== null && !ligne.juste ? 'calcul-cellule-fausse' : ''}>
									{ecrire(ligne.eleve)}
								</td>
							{/if}
							{#if reference !== null}
								<td>{ecrire(ligne.reference)}</td>
							{/if}
						</tr>
					{/each}
				</tbody>
			</table>
		{/if}
		{#if messageEleve !== null && !correct}
			<p class="text-destructive">{messageEleve}</p>
		{/if}
	</div>
{/if}

<style>
	.calcul-code {
		overflow-wrap: anywhere;
		white-space: pre-wrap;
	}

	.calcul-tableau th,
	.calcul-tableau td {
		border: 1px solid var(--color-border);
		padding: 0.25rem 0.75rem;
		text-align: center;
	}

	.calcul-tableau thead th {
		font-weight: 500;
	}

	.calcul-cellule-fausse {
		color: var(--color-destructive);
		font-weight: 600;
	}
</style>
