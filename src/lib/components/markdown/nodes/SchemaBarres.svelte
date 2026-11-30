<!--
	SchemaBarres — bloc ```schema-barres
	====================================

	Schéma en barres (pré-algèbre, 6e) : des barres l'une sous l'autre, découpées
	en segments, avec accolades. Dessiné depuis `buildSchemaBarresScene`, la même
	scène que le PDF.

	- Nombres à écrire (`?12`, outil n° 32) : sans rien d'autre, un cadre vide par
	  valeur cachée ; `solution: oui` ou `fill` : les nombres écrits (justes en vert,
	  faux en rouge avec `verdicts`) ; `cell` : la case de saisie de l'élève, posée
	  par-dessus le dessin à la place du cadre (rang de la case dans le schéma).

	- Traits `currentColor` ; segments pleins sur le fond discret `--color-muted`,
	  parties manquantes en pointillés sans fond. Aucune couleur d'accent.
	- Nom accessible : « Schéma en barres » puis les noms des barres, jamais les
	  étiquettes (ce serait la réponse).
	- Réduit à la largeur de la colonne (téléphone compris) ; jamais plus grand
	  que sa taille de fiche (`SCHEMA_BARRES_CM_PER_UNIT`). Colonne étroite (case
	  choix sur téléphone) : barres raccourcies pour que le texte garde sa taille
	  (`schemaBarresDrawWidth`, mesurée sur la colonne).
	- Bloc en erreur : messages pour le prof, cadre neutre pour l'élève (Q48).

	@module components/markdown/nodes/SchemaBarres
-->
<script lang="ts">
	import {
		SCHEMA_BARRES_UNAVAILABLE,
		type SchemaBarresNode
	} from '#lib/ubumark/types/schema-barres.ts';
	import {
		SCHEMA_BARRES_CM_PER_UNIT,
		SCHEMA_BARRES_DASH,
		SCHEMA_BARRES_FONT_SIZE,
		SCHEMA_BARRES_STROKE,
		buildSchemaBarresScene,
		schemaBarresDrawWidth,
		schemaBarresLabel
	} from '#lib/ubumark/utils/schema-barres-scene.ts';
	import type { Snippet } from 'svelte';
	import { readAuthoringErrors } from '../authoring-errors';

	interface Props {
		node: SchemaBarresNode;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer (élève par défaut) */
		showErrors?: boolean;
		class?: string;
		/** Nombres écrits dans les cases, rang par rang (vide : cadre) ; prime sur `solution:` */
		fill?: readonly string[];
		/** Juste (true), faux (false) ou rien (null) pour chaque nombre écrit, rang par rang */
		verdicts?: readonly (boolean | null)[];
		/** Case de saisie de l'élève, par rang ; posée à la place du cadre vide */
		cell?: Snippet<[number]>;
	}

	let { node, showErrors, class: className = '', fill, verdicts, cell }: Props = $props();

	const authoring = readAuthoringErrors();
	let errorsVisible = $derived(showErrors ?? authoring());

	// Largeur de la colonne, mesurée (0 avant le montage : barres pleines, comme au PDF).
	// Le conteneur est `w-full` : sa largeur vient du parent, jamais du dessin (sinon,
	// dans un parent à la taille du contenu, le dessin rétrécirait de proche en proche).
	let columnWidth = $state(0);

	let scene = $derived(
		node.spec === null
			? null
			: buildSchemaBarresScene(node.spec, {
					drawWidth: schemaBarresDrawWidth(node.spec, columnWidth),
					...(cell === undefined && {
						fill: fill ?? (node.solution ? node.spec.cases : undefined)
					})
				})
	);

	/** Verdict d'un nombre écrit (teinte) ; null : ni juste ni faux, ou texte ordinaire */
	const verdictOf = (rank: number | undefined) =>
		rank === undefined ? null : (verdicts?.[rank] ?? null);

	/** Position d'un cadre en % de la scène (la case de saisie suit le dessin réduit) */
	const percent = (value: number, total: number) => `${(value / total) * 100}%`;

	/** Sommets d'une accolade, au format de l'attribut `points` */
	const polylinePoints = (points: { x: number; y: number }[]) =>
		points.map((p) => `${p.x},${p.y}`).join(' ');

	const ANCHORS = { start: 'start', middle: 'middle', end: 'end' } as const;
</script>

{#if node.spec === null || scene === null || node.errors.length > 0}
	{#if errorsVisible}
		<div
			class="schema-barres-erreur rounded-md border border-destructive p-3 text-sm text-foreground {className}"
		>
			<p class="font-medium text-destructive">Bloc schema-barres : schéma non dessiné</p>
			<ul class="mt-1 list-disc pl-5">
				{#each node.errors as message, i (i)}
					<li>{message}</li>
				{/each}
			</ul>
		</div>
	{:else}
		<div
			class="schema-barres-indisponible rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
		>
			{SCHEMA_BARRES_UNAVAILABLE}
		</div>
	{/if}
{:else}
	{@const spec = node.spec}
	<div
		class="schema-barres-bloc my-2 flex w-full justify-center {className}"
		bind:clientWidth={columnWidth}
	>
		<div
			class="schema-barres-cadre"
			style:width="{scene.width * SCHEMA_BARRES_CM_PER_UNIT}cm"
			style:aspect-ratio="{scene.width} / {scene.height}"
		>
			<svg
				xmlns="http://www.w3.org/2000/svg"
				viewBox="0 0 {scene.width} {scene.height}"
				role="img"
				aria-label={schemaBarresLabel(spec)}
				class="schema-barres-figure"
				stroke-width={SCHEMA_BARRES_STROKE}
				stroke-linejoin="round"
				stroke-linecap="round"
				font-size={SCHEMA_BARRES_FONT_SIZE}
			>
				{#each scene.rects as rect, i (i)}
					<rect
						class="schema-barres-segment"
						class:schema-barres-manquant={rect.dashed}
						x={rect.x}
						y={rect.y}
						width={rect.width}
						height={rect.height}
						stroke-dasharray={rect.dashed ? SCHEMA_BARRES_DASH.join(' ') : undefined}
					/>
				{/each}
				{#each scene.braces as brace, i (i)}
					<polyline class="schema-barres-accolade" points={polylinePoints(brace.points)} />
				{/each}
				{#each scene.texts as item, i (i)}
					<text
						class="schema-barres-texte"
						class:schema-barres-juste={verdictOf(item.caseRank) === true}
						class:schema-barres-faux={verdictOf(item.caseRank) === false}
						x={item.x}
						y={item.y}
						text-anchor={ANCHORS[item.anchor]}
						dominant-baseline="central">{item.text}</text
					>
				{/each}
				{#if cell === undefined}
					{#each scene.cases as box (box.rank)}
						<rect
							class="schema-barres-case"
							x={box.x}
							y={box.y}
							width={box.width}
							height={box.height}
							rx="3"
							aria-label="à compléter"
						/>
					{/each}
				{/if}
			</svg>
			{#if cell !== undefined}
				{#each scene.cases as box (box.rank)}
					<div
						class="schema-barres-saisie"
						style:left={percent(box.x + box.width / 2, scene.width)}
						style:top={percent(box.y + box.height / 2, scene.height)}
						style:width="max({percent(box.width, scene.width)}, 2.75rem)"
					>
						{@render cell(box.rank)}
					</div>
				{/each}
			{/if}
		</div>
	</div>
{/if}

<style>
	/* Le cadre porte la taille du dessin ; les cases de saisie s'y placent en % */
	.schema-barres-cadre {
		position: relative;
		max-width: 100%;
	}

	.schema-barres-figure {
		display: block;
		width: 100%;
		height: auto;
	}

	/* Case de saisie : centrée sur son cadre, jamais plus petite que le doigt */
	.schema-barres-saisie {
		position: absolute;
		transform: translate(-50%, -50%);
	}

	/* Petite case MathLive : ni menu ni bouton clavier (la toucher ouvre le clavier au
	   téléphone, « Fermer le clavier » le referme) ; un nombre de 4 chiffres y tient */
	.schema-barres-saisie :global(math-field) {
		box-sizing: border-box;
		width: 100%;
		min-width: 0;
		padding: 2px 4px;
	}

	.schema-barres-saisie :global(math-field::part(menu-toggle)),
	.schema-barres-saisie :global(math-field::part(virtual-keyboard-toggle)) {
		display: none;
	}

	.schema-barres-case {
		fill: var(--color-background);
		stroke: currentColor;
	}

	/* Après `.schema-barres-texte` en spécificité : le verdict l'emporte sur currentColor */
	.schema-barres-texte.schema-barres-juste {
		fill: var(--color-success);
		font-weight: 600;
	}

	.schema-barres-texte.schema-barres-faux {
		fill: var(--color-destructive);
		font-weight: 600;
	}

	/* Habillage sur les tokens du thème (light-dark() dans app.css) */
	.schema-barres-segment {
		fill: var(--color-muted);
		stroke: currentColor;
	}

	/* Partie manquante : pas de fond, pointillés */
	.schema-barres-manquant {
		fill: none;
	}

	.schema-barres-accolade {
		fill: none;
		stroke: currentColor;
	}

	.schema-barres-texte {
		fill: currentColor;
		stroke: none;
	}
</style>
