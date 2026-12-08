<script lang="ts">
	/**
	 * La vue Données : la grille (tableur intégré, lot 1).
	 *
	 * Une liste est une colonne NOMMÉE ; les colonnes sans nom gardent leurs
	 * cellules dans la grille. Une cellule se lit comme une entrée de liste
	 * (`1,5`, `1/6`, sinon un mot) ; `12 ; 15 ; 9` tapé dans une cellule se
	 * répartit vers le bas (P2). Un tableau collé se pose à partir de la cellule
	 * choisie ; copier écrit des décimaux à virgule (§4). Phase 0 :
	 * `docs/archive/wip/atelier-tableur-phase0.md`.
	 *
	 * La vue n'a aucun état de modèle : cellules et noms vivent dans l'`Atelier`.
	 * Elle ne garde que la sélection (une cellule, ou une zone) et la frappe en cours.
	 */
	import { onMount, tick, untrack } from 'svelte';
	import { z } from 'zod';
	import { useAtelier } from '#lib/atelier/context.ts';
	import { isList, type ListObject } from '#lib/atelier/types.ts';
	import {
		cellName,
		columnLetter,
		csvText,
		CSV_TOO_BIG,
		csvCellRefusal,
		GRID_COLUMNS,
		GRID_ROWS,
		hasTitleRow,
		MAX_CSV_BYTES,
		MAX_TITLE_LENGTH,
		readCsvFile,
		readTable,
		tableText
	} from '#lib/atelier/grid.ts';
	import { cascadeMessage } from '#lib/atelier/removal.ts';
	import { functionHint } from '#lib/atelier/grid-functions.ts';
	import type { RemovedWithDependents } from '#lib/atelier/atelier.svelte.ts';
	import type { CellValue } from '#lib/atelier/formula.ts';
	import { isSafeLatex } from '#lib/atelier/safe-latex.ts';
	import { convertLatexToMarkup } from 'mathlive';
	import { speakLatexInFrench } from '#lib/utils/formula-speech/french.ts';
	import { summarizeList } from '#lib/statistics/describe.ts';
	import { listChart } from '#lib/atelier/chart.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { ConfirmDialog } from '#lib/components/ui/confirm-dialog/index.ts';
	import StatChart from '#lib/components/markdown/nodes/StatChart.svelte';
	import ListHistogram from './ListHistogram.svelte';
	import ListDotPlot from './ListDotPlot.svelte';
	import MySelect from '#lib/components/MySelect.svelte';
	import { AlignCenter, AlignLeft, AlignRight, Bold, Eraser, Italic } from '@lucide/svelte';
	import type { Component } from 'svelte';
	import {
		MAX_FORMAT_DECIMALS,
		THEME_COLORS,
		applyPatch,
		formatRounds,
		formatShown,
		stylePatchSchema,
		type Alignment,
		type CellStyle,
		type NumberFormat,
		type StylePatch,
		type ThemeColor
	} from '#lib/atelier/cell-format.ts';
	import { COLOR_LABELS, fillColorCss, textColorCss } from '#lib/atelier/cell-colors.ts';

	/** Où va la frappe en cours : dans la cellule, ou dans la barre au-dessus. */
	type Editing = 'cell' | 'bar' | null;

	/** Le format de nombre choisi dans la barre d'outils : `exact` = pas de format. */
	type NumberKind = NumberFormat['kind'] | 'exact';

	/** Au moins 10 lignes et 5 colonnes, même vide ; la zone utilisée plus sa marge (§2). */
	/** Le format propre à la grille dans le presse-papiers : les textes exacts. */
	const GRID_CLIPBOARD_TYPE = 'application/x-chiphre-grille';

	/** La case d'où une zone a été copiée : un presse-papiers forgé n'en donne pas d'autre. */
	const clipboardOriginSchema = z.object({
		column: z
			.number()
			.int()
			.min(0)
			.max(GRID_COLUMNS - 1),
		row: z.number().int().min(1).max(GRID_ROWS)
	});
	const EMPTY_GRID = 'La grille est vide : rien à télécharger.';

	/** Au plus une grille entière de styles copiés (un presse-papiers peut être forgé). */
	const clipboardStylesSchema = z
		.array(z.array(stylePatchSchema).max(GRID_COLUMNS))
		.max(GRID_ROWS + 1);

	const NO_COLOR = 'aucune';
	/** Les choix de la barre, plus bas que ceux d'un formulaire (44 px au doigt, par `select-trigger`). */
	const COMPACT_TRIGGER =
		'select-trigger h-8 w-auto gap-1 rounded-md border border-input bg-background px-2 text-sm inline-flex items-center justify-between';
	const COLOR_ITEMS = [
		{ value: NO_COLOR, label: 'Aucune' },
		...THEME_COLORS.map((color) => ({ value: color, label: COLOR_LABELS[color] }))
	];
	const NUMBER_KIND_LABELS: Readonly<Record<NumberKind, string>> = {
		exact: 'Écriture exacte',
		decimals: 'Nombre',
		percent: 'Pourcentage',
		currency: 'Monnaie (€)'
	};
	const NUMBER_KIND_ITEMS = (Object.keys(NUMBER_KIND_LABELS) as NumberKind[]).map((kind) => ({
		value: kind,
		label: NUMBER_KIND_LABELS[kind]
	}));
	/** Les décimales d'un format qu'on vient de choisir : celles de V4 (pourcentage sans décimale). */
	const DEFAULT_DECIMALS: Readonly<Record<NumberFormat['kind'], number>> = {
		decimals: 2,
		percent: 0,
		currency: 2
	};
	const DECIMALS_ITEMS = Array.from({ length: MAX_FORMAT_DECIMALS + 1 }, (_, n) => ({
		value: String(n),
		label: `${n} décimale${n > 1 ? 's' : ''}`
	}));
	const ALIGNMENTS: readonly { value: Alignment; label: string; icon: Component }[] = [
		{ value: 'left', label: 'Aligner à gauche', icon: AlignLeft },
		{ value: 'center', label: 'Centrer', icon: AlignCenter },
		{ value: 'right', label: 'Aligner à droite', icon: AlignRight }
	];

	/** Le pointeur appuyé dans une case glisse à partir de ce déplacement (px). */
	const DRAG_START = 4;
	const MIN_ROWS = 10;
	const MIN_COLUMNS = 5;
	const ROW_MARGIN = 10;
	const COLUMN_MARGIN = 3;

	interface Props {
		/**
		 * La zone à sélectionner en arrivant (Tabuler, lot 3 : le tableau écrit) ;
		 * lue à la création seulement — le conteneur recrée la vue pour en changer.
		 */
		initialZone?: { left: number; right: number; top: number; bottom: number } | null;
		/** Écrire une ligne dans la console (« Écrire » de l'histogramme, L3b) ; vrai si elle a réussi */
		write?: (line: string) => boolean;
	}

	let { initialZone = null, write }: Props = $props();
	const uid = $props.id();

	const atelier = useAtelier();

	const startZone = untrack(() => initialZone);
	let selected = $state(
		startZone === null ? { column: 0, row: 1 } : { column: startZone.left, row: startZone.top }
	);
	/** L'autre coin d'une zone sélectionnée (Maj + flèche, Maj + clic, glisser), sinon `null`. */
	let anchor = $state<{ column: number; row: number } | null>(
		startZone === null ? null : { column: startZone.right, row: startZone.bottom }
	);
	/** Un glisser de souris en cours, depuis une cellule. */
	let dragging = $state(false);
	/**
	 * Où le pointeur a été appuyé, tant que le glisser n'a pas commencé (`null` ensuite) :
	 * il commence à `DRAG_START` px de là. Firefox envoie `pointerenter` quand la grille
	 * bouge sous un pointeur immobile (barre de mise en forme qui change de hauteur au
	 * clic, #1469).
	 */
	let pressedAt: { x: number; y: number } | null = null;
	/** La poignée tirée : la dernière ligne visée par la recopie, sinon `null` (§5). */
	let filling = $state<number | null>(null);
	/** « Recopier vers le bas… » : le champ « jusqu'à la ligne » est-il ouvert ? (Q-L2-2) */
	let fillAsk = $state(false);
	let fillTo = $state('');
	let editing = $state<Editing>(null);
	let draft = $state('');
	let refusal = $state('');
	/** La colonne dont on tape le nom, et ce qui est tapé. */
	let naming = $state<number | null>(null);
	let nameDraft = $state('');
	/** Le retrait de nom qui attend confirmation : la liste emporte des dépendants. */
	let pendingUnname = $state<{ column: number; name: string; dependents: string[] } | null>(null);
	let confirmUnname = $state(false);

	let grid: HTMLElement | undefined = $state();
	let bar: HTMLInputElement | undefined = $state();
	/**
	 * Le relais du presse-papiers. ⚠️ Safari n'envoie `paste` (et `copy` sans
	 * texte sélectionné) qu'à un champ : Ctrl/⌘+V ou C sur une cellule donne le
	 * focus à ce champ caché le temps du geste.
	 */
	let relay: HTMLTextAreaElement | undefined = $state();

	const extent = $derived(atelier.usedExtent);
	const columns = $derived(
		Array.from(
			{
				length: Math.min(
					GRID_COLUMNS,
					Math.max(MIN_COLUMNS, extent.columns + COLUMN_MARGIN, selected.column + 2)
				)
			},
			(_, i) => i
		)
	);
	const rows = $derived(
		Array.from(
			{
				length: Math.min(GRID_ROWS, Math.max(MIN_ROWS, extent.rows + ROW_MARGIN, selected.row + 1))
			},
			(_, i) => i + 1
		)
	);
	const lists = $derived(atelier.objects.filter(isList));
	const empty = $derived(extent.columns === 0);
	const selectedText = $derived(atelier.cell(selected.column, selected.row));
	/**
	 * Sous la barre, ce qu'une formule a à dire (Q-L2-1) : la phrase de son
	 * erreur, ou pourquoi elle est vide (« A1 est vide. », T5).
	 */
	const selectedNote = $derived.by(() => {
		const value = atelier.cellValue(selected.column, selected.row);
		return value.kind === 'error' || value.kind === 'empty' ? (value.message ?? '') : '';
	});

	/**
	 * L'écriture mathématique d'une valeur, composée une fois par texte LaTeX :
	 * une grille compte des centaines de cases. ⚠️ Passée au crible de
	 * `isSafeLatex` : une formule peut venir d'un lien reçu, et la case la
	 * compose en `{@html}` — refusée, la case reste en texte.
	 */
	const MAX_MARKUPS = 5000;
	const markups = new Map<string, { markup: string; spoken: string }>();
	function composed(latex: string | null | undefined): { markup: string; spoken: string } | null {
		if (!latex || !isSafeLatex(latex)) return null;
		let done = markups.get(latex);
		if (done === undefined) {
			// Borné : un curseur glissé crée de nouvelles écritures à chaque cran (revue)
			if (markups.size > MAX_MARKUPS) markups.clear();
			done = {
				markup: convertLatexToMarkup(latex, { defaultMode: 'inline-math' }),
				spoken: speakLatexInFrench(latex)
			};
			markups.set(latex, done);
		}
		return done;
	}

	/** Les cases qui tirent au hasard (lot 5) : « Relancer » n'apparaît que s'il y en a (Q-L5-2). */
	const randomCount = $derived((atelier.revision, atelier.randomCells));
	/** Ce que dit « Relancer » au lecteur d'écran. */
	let drawAnnouncement = $state('');

	/** « Relancer » (lot 5, T8) : de nouveaux tirages ; Ctrl+Z les défait (Q-L5-3). */
	async function relaunch() {
		if (randomCount === 0) return;
		atelier.relaunch();
		// Le focus revient à la grille : Ctrl+Z, juste après, y défait le tirage
		// (sur le bouton, il n'atteignait pas la grille — revue)
		focusSelected();
		// Vider puis écrire : la même phrase deux fois de suite est relue (revue)
		drawAnnouncement = '';
		await tick();
		drawAnnouncement = `Nouveaux tirages : ${randomCount} case${randomCount > 1 ? 's' : ''}.`;
	}

	/** F9 relance, comme dans les tableurs (Q-L5-2) — tant que la vue Données est là. */
	function windowKeys(event: KeyboardEvent) {
		// Ni répétition (F9 maintenu vidait l'historique de la grille), ni Ctrl/⌘/Alt
		if (event.key !== 'F9' || randomCount === 0) return;
		if (event.repeat || event.ctrlKey || event.metaKey || event.altKey) return;
		event.preventDefault();
		relaunch();
	}

	/** L'aide sous la barre (lot 4, §5) : la forme de la fonction qu'on écrit, sinon `null`. */
	const formulaHint = $derived(editing === null ? null : functionHint(draft));

	/** « Valeur exacte » sous la barre : quand la case montre autre chose que l'écriture exacte. */
	const selectedExact = $derived.by(() => {
		const value = atelier.cellValue(selected.column, selected.row);
		if (value.kind !== 'number' || !value.exact || value.exactLatex === null) return null;
		// Aussi pour `√2`, `π` : la case les écrit, mais leur texte (lu par un lecteur
		// d'écran) est `≈ 1,4142` — la valeur exacte doit pouvoir se lire (revue).
		// Et pour `509/128`, que la case écrit `3,9765625` (Q-L3-2, lot 3). Pas pour
		// ce que la case écrit déjà exact (`1/3`, `0,25`, `2`) — sauf sous un format
		// de nombre qui l'arrondit : `0,33` garde « Valeur exacte : 1/3 » (Q-MF-1)
		// — et seulement si l'arrondi perd quelque chose (`2` → `2,00` : rien à dire, revue)
		const rounds =
			activeStyle.number !== undefined && formatRounds(value.value, activeStyle.number);
		if (value.shownExact === true && !rounds) return null;
		const done = composed(value.exactLatex);
		return done === null ? null : { ...done, latex: value.exactLatex };
	});

	/** Ce que montre une case : la valeur d'une formule, le mot court d'une erreur (Q-L2-1). */
	function shownOf(value: CellValue): string {
		switch (value.kind) {
			case 'number':
				return value.shown;
			case 'word':
				return value.text;
			case 'error':
				return value.label;
			case 'empty':
				return '';
		}
	}
	// -------------------------------------------------------------------------
	// Mise en forme (Q-MF-1 à Q-MF-3)
	// -------------------------------------------------------------------------

	/** Le style de la case active : la barre d'outils le montre (`aria-pressed`). */
	const activeStyle = $derived(atelier.styleAt(selected.column, selected.row));
	const activeNumberKind = $derived<NumberKind>(activeStyle.number?.kind ?? 'exact');

	/**
	 * Mettre en forme la zone sélectionnée : un geste de la grille (T6). Le focus
	 * revient à la grille, pour que Ctrl+Z y défasse le geste (leçon de « Relancer »).
	 * Les choix de la barre sont liés par fonctions (`bind:value={get, set}`) : un
	 * geste refusé (plafond) ne laisse pas un choix affiché qui n'a pas été posé (revue).
	 */
	function restyle(patch: StylePatch) {
		// Une frappe refusée reste en cours (le clic a validé, sans succès) : on ne
		// pose rien et le refus reste affiché (revue)
		if (editing !== null) return;
		const done = atelier.applyStyle(zone, patch);
		refusal = done.ok ? '' : done.message;
		focusSelected();
	}

	function clearFormatting() {
		if (editing !== null) return;
		const done = atelier.clearStyle(zone);
		refusal = done.ok ? '' : done.message;
		focusSelected();
	}

	/** Gras, italique, alignement : un bouton enfoncé ramène la zone au défaut. */
	const toggleBold = () => restyle({ bold: !activeStyle.bold });
	const toggleItalic = () => restyle({ italic: !activeStyle.italic });
	const toggleAlign = (align: Alignment) =>
		restyle({ align: activeStyle.align === align ? null : align });

	const colorOf = (value: string): ThemeColor | null =>
		value === NO_COLOR ? null : (THEME_COLORS.find((color) => color === value) ?? null);
	const colorLabel = (color: ThemeColor | undefined) =>
		color === undefined ? 'aucune' : COLOR_LABELS[color].toLowerCase();

	function chooseNumberKind(value: string) {
		const kind = NUMBER_KIND_ITEMS.find((item) => item.value === value)?.value;
		if (kind === undefined) return;
		if (kind === 'exact') {
			restyle({ number: null });
			return;
		}
		// Changer de format garde les décimales choisies (Q-MF-1)
		const decimals = activeStyle.number?.decimals ?? DEFAULT_DECIMALS[kind];
		restyle({ number: { kind, decimals } });
	}

	function chooseDecimals(value: string) {
		const decimals = Number(value);
		const current = activeStyle.number;
		if (current === undefined || !Number.isInteger(decimals)) return;
		restyle({ number: { kind: current.kind, decimals } });
	}

	/** Le style posé sur une case, en variables CSS : un fond reste visible sous la sélection. */
	function cellCss(style: CellStyle): string | undefined {
		const parts = [
			style.color && `--texte: ${textColorCss(style.color)}`,
			style.fill && `--fond: ${fillColorCss(style.fill)}`,
			style.align && `text-align: ${style.align}`
		].filter((part) => typeof part === 'string');
		return parts.length === 0 ? undefined : parts.join('; ');
	}

	/** La zone sélectionnée : la cellule seule, ou le rectangle jusqu'à l'ancre. */
	const zone = $derived({
		left: Math.min(selected.column, anchor?.column ?? selected.column),
		right: Math.max(selected.column, anchor?.column ?? selected.column),
		top: Math.min(selected.row, anchor?.row ?? selected.row),
		bottom: Math.max(selected.row, anchor?.row ?? selected.row)
	});
	const inZone = (column: number, row: number) =>
		column >= zone.left && column <= zone.right && row >= zone.top && row <= zone.bottom;

	// -------------------------------------------------------------------------
	// Aperçu d'une colonne nommée
	// -------------------------------------------------------------------------

	/** Le nombre de valeurs écartées, quand il y en a (§4 E1 de la v1). */
	function skippedNote(skipped: number): string {
		if (skipped === 0) return '';
		return skipped === 1 ? '1 valeur ignorée' : `${skipped} valeurs ignorées`;
	}

	/** Un aperçu chiffré, pour que la colonne dise quelque chose sans clic. */
	function numericSummary(values: readonly number[]): string {
		const outcome = summarizeList(values);
		if (outcome === null) return '';
		if (!outcome.ok) return outcome.message;
		const stats = outcome.value;
		const fr = (n: number) => Number(n.toFixed(2)).toString().replace('.', ',');
		return `n = ${stats.count} · moyenne ${fr(stats.mean)}`;
	}

	/** L'aperçu d'une liste qualitative (Q84) : entrées et modalités, pas de moyenne */
	function qualitativeSummary(categories: readonly string[], because?: string): string {
		const distinct = new Set(categories).size;
		// Q92 : la cause d'une liste mélangée, pour un `2x` tapé par erreur
		const why = because === undefined ? '' : `, à cause de « ${because} »`;
		return `liste qualitative${why} · ${categories.length} entrée${categories.length > 1 ? 's' : ''} · ${distinct} modalité${distinct > 1 ? 's' : ''}`;
	}

	function summaryOf(list: ListObject): string {
		const main = list.categories
			? qualitativeSummary(list.categories, list.qualitativeBecause)
			: numericSummary(list.values);
		const skipped = skippedNote(list.skipped);
		return skipped === '' ? main : `${main} · ${skipped}`;
	}

	// Les id ne reprennent pas le nom de la liste (texte saisi) : un id peut partir
	// dans `error_logs` (cible d'une interaction lente, `inp-tracker.ts`)
	const listNumbers = new Map<string, number>();
	function listNumber(name: string): number {
		if (!listNumbers.has(name)) listNumbers.set(name, listNumbers.size);
		return listNumbers.get(name) ?? 0;
	}
	const summaryId = (name: string) => `${uid}-apercu-${listNumber(name)}`;
	const chartMessageId = (name: string) => `${uid}-diagramme-${listNumber(name)}`;

	// -------------------------------------------------------------------------
	// Sélection et frappe
	// -------------------------------------------------------------------------

	async function focusSelected() {
		await tick();
		const cell = grid?.querySelector<HTMLElement>(
			`[data-cell="${cellName(selected.column, selected.row)}"]`
		);
		cell?.focus();
	}

	// Arrivé par Tabuler (lot 3) : le focus suit le tableau, pour que Ctrl+Z ou
	// Entrée agissent dans la grille et non plus dans le formulaire de la carte
	onMount(() => {
		if (startZone !== null) void focusSelected();
	});

	/** Sélectionner une cellule ; `extend` garde l'autre coin et sélectionne la zone. */
	function select(column: number, row: number, extend = false) {
		anchor = extend ? (anchor ?? { ...selected }) : null;
		selected = {
			column: Math.max(0, Math.min(GRID_COLUMNS - 1, column)),
			row: Math.max(1, Math.min(GRID_ROWS, row))
		};
	}

	function startEditing(where: Exclude<Editing, null>, text: string) {
		editing = where;
		draft = text;
		refusal = '';
	}

	function cancel() {
		editing = null;
		draft = '';
		refusal = '';
		focusSelected();
	}

	/** Valider la frappe, puis se déplacer. Un refus garde la frappe et le dit. */
	function commit(move?: { column: number; row: number }): boolean {
		if (editing === null) return true;
		const edited = atelier.editCells([{ column: selected.column, row: selected.row, text: draft }]);
		if (!edited.ok) {
			refusal = edited.message;
			return false;
		}
		editing = null;
		draft = '';
		refusal = '';
		if (move) select(selected.column + move.column, selected.row + move.row);
		return true;
	}

	/** Les textes bruts de la zone, ligne par ligne. */
	function zoneTexts(): string[][] {
		const texts: string[][] = [];
		for (let row = zone.top; row <= zone.bottom; row++) {
			const line: string[] = [];
			for (let column = zone.left; column <= zone.right; column++) {
				line.push(atelier.cell(column, row));
			}
			texts.push(line);
		}
		return texts;
	}

	/**
	 * Ce qui part vers un autre logiciel (copie, CSV) : la VALEUR d'une formule
	 * — un tableur ne lirait pas la formule de l'atelier (lot 2 §5) ; une
	 * formule vide ou en erreur part vide.
	 */
	function exportedText(column: number, row: number): string {
		const text = atelier.cell(column, row);
		if (!text.trimStart().startsWith('=')) return text;
		const value = atelier.cellValue(column, row);
		return value.kind === 'number' ? String(value.value) : '';
	}

	function zoneExported(): string[][] {
		return zoneTexts().map((line, i) =>
			line.map((_, j) => exportedText(zone.left + j, zone.top + i))
		);
	}

	function clearZone() {
		const edits = zoneTexts().flatMap((line, i) =>
			line.map((_, j) => ({ column: zone.left + j, row: zone.top + i, text: '' }))
		);
		const edited = atelier.editCells(edits);
		refusal = edited.ok ? '' : edited.message;
	}

	/** Les touches de la frappe en cours, dans la cellule comme dans la barre. */
	function editingKeys(event: KeyboardEvent): void {
		const moves: Record<string, { column: number; row: number }> = {
			Enter: { column: 0, row: event.shiftKey ? -1 : 1 },
			Tab: { column: event.shiftKey ? -1 : 1, row: 0 },
			ArrowDown: { column: 0, row: 1 },
			ArrowUp: { column: 0, row: -1 }
		};
		if (event.key === 'Escape') {
			event.preventDefault();
			cancel();
			return;
		}
		// Ctrl/⌘+D pendant la frappe : ni recopie, ni dialogue « favori » du navigateur
		if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'd') {
			event.preventDefault();
			return;
		}
		const move = moves[event.key];
		if (move === undefined) return;
		event.preventDefault();
		if (commit(move)) focusSelected();
	}

	/** Les touches d'une cellule sélectionnée ; pendant la frappe, celles de la frappe. */
	function cellKeys(event: KeyboardEvent): void {
		if (editing === 'cell') {
			editingKeys(event);
			return;
		}
		const arrows: Record<string, { column: number; row: number }> = {
			ArrowLeft: { column: -1, row: 0 },
			ArrowRight: { column: 1, row: 0 },
			ArrowUp: { column: 0, row: -1 },
			ArrowDown: { column: 0, row: 1 },
			Enter: { column: 0, row: event.shiftKey ? -1 : 1 }
		};
		const arrow = arrows[event.key];
		if (arrow !== undefined) {
			event.preventDefault();
			// Maj + flèche étend la zone ; Maj + Entrée remonte, sans étendre
			const extend = event.shiftKey && event.key !== 'Enter';
			select(selected.column + arrow.column, selected.row + arrow.row, extend);
			focusSelected();
			return;
		}
		// Ctrl/⌘+Z et Ctrl+Y ne sont pas traités ici : ils remontent à l'atelier,
		// dont la pile commune contient les gestes de la grille (lot 5, Q3)
		const key = event.key.toLowerCase();
		// Ctrl/⌘+D recopie la première ligne de la zone vers le bas (§5) ; une case
		// seule reçoit celle du dessus, comme dans un tableur
		if ((event.ctrlKey || event.metaKey) && key === 'd') {
			event.preventDefault();
			const single = zone.top === zone.bottom;
			if (single && zone.top === 1) return;
			fill(single ? { ...zone, top: zone.top - 1 } : zone);
			return;
		}
		// Ctrl/⌘+B et +I : gras, italique (Q-MF-2), sur toute la zone
		// (ni Maj : Ctrl+Maj+B reste au navigateur ; ni répétition : maintenue, la
		// touche alternait et remplissait l'historique, comme F9 — revue)
		if (
			(event.ctrlKey || event.metaKey) &&
			!event.altKey &&
			!event.shiftKey &&
			(key === 'b' || key === 'i')
		) {
			event.preventDefault();
			if (event.repeat) return;
			if (key === 'b') toggleBold();
			else toggleItalic();
			return;
		}
		// Ctrl/⌘ + C ou V : le geste passe par le relais (voir `relay`). Une touche
		// relâchée y rend le focus à la cellule, même sans `copy` ni `paste` (Ctrl
		// sur Mac n'en envoie pas)
		if ((event.ctrlKey || event.metaKey) && ['c', 'v'].includes(event.key.toLowerCase())) {
			if (event.key.toLowerCase() === 'c' && relay !== undefined) {
				relay.value = tableText(zoneExported());
				relay.select();
			}
			relay?.focus();
			return;
		}
		if (event.key === 'F2') {
			event.preventDefault();
			startEditing('cell', selectedText);
			return;
		}
		if (event.key === 'Delete' || event.key === 'Backspace') {
			event.preventDefault();
			clearZone();
			return;
		}
		// Taper remplace le contenu, comme dans un tableur
		if (event.key.length === 1 && !event.ctrlKey && !event.metaKey && !event.altKey) {
			event.preventDefault();
			startEditing('cell', event.key);
		}
	}

	/**
	 * Changer de cellule pendant une frappe la VALIDE (revue de la PR 2 : l'appui
	 * du pointeur passe avant le `blur` du champ, et la frappe était perdue).
	 * Une frappe refusée, elle, ne suit pas la sélection : elle est abandonnée,
	 * le refus reste affiché. Appuyer dans la cellule en cours d'édition ne fait rien.
	 */
	function leaveDraft(column: number, row: number) {
		if (editing === null || (selected.column === column && selected.row === row)) return;
		if (commit()) return;
		editing = null;
		draft = '';
	}

	/** Appui sur une cellule : la sélectionner (Maj : étendre la zone), et commencer un glisser. */
	function pressCell(event: PointerEvent, column: number, row: number) {
		// Dans le champ de la cellule en cours d'édition : déplacer le curseur, rien d'autre
		if ((event.target as HTMLElement).closest('input')) return;
		// Une recopie dont le `pointerup` s'est perdu (relâché hors du navigateur)
		// ne doit rien recopier depuis la nouvelle zone (revue)
		filling = null;
		leaveDraft(column, row);
		select(column, row, event.shiftKey);
		dragging = event.button === 0 && !event.shiftKey;
		pressedAt = { x: event.clientX, y: event.clientY };
		focusSelected();
	}

	/** Le glisser passe sur une cellule : la zone s'étend jusqu'à elle. */
	function enterCell(event: PointerEvent, column: number, row: number) {
		if (filling !== null) {
			if ((event.buttons & 1) !== 0) filling = Math.max(row, zone.bottom);
			return;
		}
		if (!dragging || (event.buttons & 1) === 0) return;
		if (pressedAt !== null) {
			const moved = Math.hypot(event.clientX - pressedAt.x, event.clientY - pressedAt.y);
			if (moved < DRAG_START) return;
			pressedAt = null;
		}
		select(column, row, true);
	}

	function doubleClickCell(column: number, row: number) {
		leaveDraft(column, row);
		select(column, row);
		startEditing('cell', atelier.cell(column, row));
	}

	/** Le champ de la cellule perd le focus : la frappe est validée, sauf vers la barre. */
	function cellInputBlur(event: FocusEvent) {
		if (editing !== 'cell') return;
		if (event.relatedTarget === bar) {
			editing = 'bar';
			return;
		}
		commit();
	}

	function barInput(event: Event & { currentTarget: HTMLInputElement }) {
		if (editing === null) refusal = '';
		editing = 'bar';
		draft = event.currentTarget.value;
	}

	function barKeys(event: KeyboardEvent) {
		if (editing === null) return;
		editingKeys(event);
	}

	function barBlur() {
		if (editing === 'bar') commit();
	}

	// -------------------------------------------------------------------------
	// Coller, copier, télécharger (§4)
	// -------------------------------------------------------------------------

	function backToCell() {
		focusSelected();
	}

	function pasteInGrid(event: ClipboardEvent) {
		const target = event.target as HTMLElement | null;
		const inCell = target?.closest('td[role="gridcell"]') !== null;
		if (!(inCell || target === relay || target === bar)) return;
		const text = event.clipboardData?.getData('text/plain') ?? '';
		// La frappe en cours, ou la barre, reçoit un texte d'une seule case comme
		// un champ ordinaire : au curseur (revue : coller dans la barre remplaçait
		// la cellule)
		if ((editing !== null || target === bar) && !/[\t\n\r]/.test(text)) return;
		event.preventDefault();
		editing = null;
		draft = '';
		const { table, origin, styles } = pastedTable(event, text);
		const pasted = atelier.pasteTable(zone.left, zone.top, table, origin, styles);
		refusal = pasted.ok ? '' : pasted.message;
		backToCell();
	}

	/**
	 * Le tableau collé : celui que la grille a copié, avec ses textes EXACTS
	 * (`1/3` reste `1/3`), sinon le texte d'un autre logiciel.
	 */
	function pastedTable(
		event: ClipboardEvent,
		text: string
	): {
		table: string[][];
		origin?: { column: number; row: number };
		styles?: CellStyle[][];
	} {
		const own = event.clipboardData?.getData(GRID_CLIPBOARD_TYPE) ?? '';
		if (own !== '') {
			try {
				const copied: unknown = JSON.parse(own);
				const { cells, origin, styles } = (
					Array.isArray(copied) ? { cells: copied } : (copied ?? {})
				) as {
					cells?: unknown;
					origin?: unknown;
					styles?: unknown;
				};
				const table = Array.isArray(cells) ? cells : null;
				if (
					table !== null &&
					table.every((line) => Array.isArray(line) && line.every((c) => typeof c === 'string'))
				) {
					// Q-L2-4 : les formules se décalent depuis la case d'où elles ont été copiées
					const from = clipboardOriginSchema.safeParse(origin);
					// Q-MF-4 : la mise en forme suit, si elle a la forme du tableau copié
					const shaped = clipboardStylesSchema.safeParse(styles);
					const fits =
						shaped.success &&
						shaped.data.length === table.length &&
						shaped.data.every((line, i) => line.length === table[i].length);
					return {
						table: table as string[][],
						...(from.success && { origin: from.data }),
						// Sans origine valable, une ligne de titres peut être devinée : les
						// styles se décaleraient d'une ligne (revue) — on les laisse
						...(fits &&
							from.success && {
								styles: shaped.data.map((line) => line.map((p) => applyPatch({}, p)))
							})
					};
				}
			} catch {
				// Illisible : on relit le texte, comme un collage venu d'ailleurs
			}
		}
		return { table: readTable(text) };
	}

	function copyFromGrid(event: ClipboardEvent) {
		const target = event.target as HTMLElement | null;
		const inCell = target?.closest('td[role="gridcell"]') !== null;
		// Pendant une frappe, le champ copie son texte sélectionné, comme partout
		if (!(inCell || target === relay) || editing !== null) return;
		event.preventDefault();
		const texts = zoneTexts();
		// Pour les tableurs : des décimaux à virgule ; pour la grille : les textes exacts
		event.clipboardData?.setData('text/plain', tableText(zoneExported()));
		// Q-MF-4 : la mise en forme part avec (`{}` : la case collée revient au défaut)
		const styles = texts.map((line, i) =>
			line.map((_, j) => atelier.styleAt(zone.left + j, zone.top + i))
		);
		event.clipboardData?.setData(
			GRID_CLIPBOARD_TYPE,
			JSON.stringify({ origin: { column: zone.left, row: zone.top }, cells: texts, styles })
		);
		backToCell();
	}

	/** Le champ de fichier, caché : « Ouvrir un CSV… » le déclenche. */
	let csvInput: HTMLInputElement | undefined = $state();

	/**
	 * « Ouvrir un CSV… » (phase 0 §3, Q-RE-4) : le fichier, lu dans le navigateur
	 * (rien n'est envoyé), se pose comme un collage à partir de la case choisie —
	 * tout ou rien, titres devinés, un geste que Ctrl+Z défait.
	 */
	async function openCsv(event: Event & { currentTarget: HTMLInputElement }) {
		const input = event.currentTarget;
		const file = input.files?.[0];
		// Vidé : rouvrir le même fichier redonne un `change`
		input.value = '';
		if (file === undefined) return;
		// La taille d'abord : un fichier énorme n'est jamais lu en mémoire
		if (file.size > MAX_CSV_BYTES) {
			refusal = CSV_TOO_BIG;
			return;
		}
		const read = readCsvFile(new Uint8Array(await file.arrayBuffer()));
		if (!read.ok) {
			refusal = read.message;
			return;
		}
		// Ce qu'une case du fichier ne peut pas être, dit avec sa ligne (revue)
		const unfit = csvCellRefusal(read.table);
		if (unfit !== null) {
			refusal = unfit;
			return;
		}
		editing = null;
		draft = '';
		const at = cellName(zone.left, zone.top);
		const pasted = atelier.pasteTable(zone.left, zone.top, read.table);
		if (!pasted.ok) {
			refusal = pasted.message;
			return;
		}
		refusal = '';
		toaster.success(openedMessage(read.table, at));
		focusSelected();
	}

	/** « 12 lignes et 3 colonnes posées à partir de A1. » */
	function openedMessage(table: readonly (readonly string[])[], at: string): string {
		const titled = hasTitleRow(table);
		const rowCount = table.length - (titled ? 1 : 0);
		// Les cases vides en fin de ligne (`1,5;40;;`) ne font pas des colonnes (revue)
		const columnCount = Math.max(
			...table.map((line) => line.findLastIndex((cell) => cell.trim() !== '') + 1)
		);
		const plural = (n: number, word: string) => `${n} ${word}${n > 1 ? 's' : ''}`;
		const titles = titled ? ', avec leurs titres,' : '';
		return `${plural(rowCount, 'ligne')} et ${plural(columnCount, 'colonne')}${titles} posées à partir de ${at}.`;
	}

	/** Les cellules de la zone utilisée, et la ligne des titres s'il y en a un. */
	function downloadCsv() {
		const columnsUsed = Array.from({ length: extent.columns }, (_, i) => i);
		const titles = columnsUsed.map((column) => atelier.titleOf(column));
		const rowsUsed = Array.from({ length: extent.rows }, (_, i) =>
			columnsUsed.map((column) => exportedText(column, i + 1))
		);
		const content = '\uFEFF' + csvText(titles.some((t) => t !== '') ? titles : null, rowsUsed);
		const url = URL.createObjectURL(new Blob([content], { type: 'text/csv;charset=utf-8' }));
		const link = document.createElement('a');
		link.href = url;
		link.download = 'donnees-atelier.csv';
		// Dans la page, et l'adresse libérée plus tard (même raison que l'export de Calcul)
		document.body.append(link);
		link.click();
		link.remove();
		setTimeout(() => URL.revokeObjectURL(url), 1000);
	}

	function titleChange(column: number, event: Event & { currentTarget: HTMLInputElement }) {
		const set = atelier.setTitle(column, event.currentTarget.value);
		refusal = set.ok ? '' : set.message;
	}

	function titleKeys(event: KeyboardEvent & { currentTarget: HTMLInputElement }) {
		if (event.key === 'Enter') event.currentTarget.blur();
	}

	/** Recopier une zone vers le bas ; un refus se dit. */
	function fill(target: { left: number; right: number; top: number; bottom: number }) {
		const filled = atelier.fillDown(target);
		refusal = filled.ok ? '' : filled.message;
	}

	/** La poignée : appuyée, la recopie suit le pointeur jusqu'à la case lâchée. */
	function startFill(event: PointerEvent) {
		event.preventDefault();
		event.stopPropagation();
		filling = zone.bottom;
	}

	/** Un geste annulé (appel système, défilement tactile) : la recopie est abandonnée. */
	function cancelPointer() {
		dragging = false;
		filling = null;
	}

	function endPointer() {
		dragging = false;
		if (filling === null) return;
		const bottom = filling;
		filling = null;
		if (bottom > zone.bottom) fill({ ...zone, bottom });
	}

	/** « Recopier vers le bas… » : jusqu'à la ligne tapée. */
	function fillKeys(event: KeyboardEvent) {
		if (event.key === 'Escape') {
			fillAsk = false;
			focusSelected();
			return;
		}
		if (event.key !== 'Enter') return;
		event.preventDefault();
		const bottom = Number(fillTo);
		if (!Number.isInteger(bottom) || bottom <= zone.top) {
			refusal = `Indique une ligne après la ligne ${zone.top}.`;
			return;
		}
		fill({ ...zone, bottom });
		fillAsk = false;
		focusSelected();
	}

	/** Un champ qui apparaît prend le focus, curseur en fin de texte. */
	function focusAtEnd(node: HTMLInputElement) {
		node.focus();
		node.setSelectionRange(node.value.length, node.value.length);
	}

	// -------------------------------------------------------------------------
	// Nommer une colonne, retirer son nom (§1)
	// -------------------------------------------------------------------------

	function startNaming(column: number) {
		naming = column;
		nameDraft = '';
		refusal = '';
	}

	function nameKeys(event: KeyboardEvent) {
		if (naming === null) return;
		if (event.key === 'Escape') {
			event.preventDefault();
			naming = null;
			return;
		}
		if (event.key !== 'Enter') return;
		event.preventDefault();
		const named = atelier.nameColumn(naming, nameDraft.trim());
		if (!named.ok) {
			refusal = named.message;
			return;
		}
		naming = null;
		refusal = '';
	}

	function unname(column: number, name: string) {
		const dependents = [...atelier.removalOf(name)];
		if (dependents.length > 0) {
			pendingUnname = { column, name, dependents };
			confirmUnname = true;
			return;
		}
		unnameNow(column, name);
	}

	function unnameNow(column: number, name: string) {
		const result = atelier.unnameColumn(column);
		if (!result.ok) {
			refusal = result.message;
			return;
		}
		toaster.message(`La colonne ${columnLetter(column)} n’est plus la liste ${name}.`, {
			action: { label: 'Annuler', onClick: () => undoUnname(result) }
		});
	}

	function undoUnname(result: RemovedWithDependents) {
		if (!atelier.undoRemoval(result)) {
			toaster.warning('L’atelier a changé depuis : le nom ne peut plus être remis.');
		}
	}
</script>

<svelte:window onpointerup={endPointer} onpointercancel={cancelPointer} onkeydown={windowKeys} />

<div class="donnees" onpaste={pasteInGrid} oncopy={copyFromGrid}>
	<div class="barre">
		<label class="adresse" for="atelier-barre-cellule">
			{cellName(selected.column, selected.row)}
		</label>
		<input
			bind:this={bar}
			id="atelier-barre-cellule"
			type="text"
			autocomplete="off"
			spellcheck="false"
			autocorrect="off"
			autocapitalize="off"
			value={editing === null ? selectedText : draft}
			aria-describedby={formulaHint === null ? undefined : 'atelier-aide-formule'}
			oninput={barInput}
			onkeydown={barKeys}
			onblur={barBlur}
		/>
		{#if randomCount > 0}
			<button
				type="button"
				class="relancer"
				onclick={relaunch}
				aria-keyshortcuts="F9"
				title="Nouveaux tirages (F9)">Relancer</button
			>
		{/if}
	</div>
	<!-- Le reste de la vue. Au téléphone, lui seul défile : la barre reste en haut (écart
	     E41 : remonter jusqu'à elle repoussait la grille d'environ 300 px) ; ailleurs,
	     `display: contents`, rien ne change -->
	<div class="corps">
		<!-- La mise en forme de la zone sélectionnée (Q-MF-2) ; sur téléphone, elle passe à la ligne -->
		<div class="mise-en-forme" role="group" aria-label="Mise en forme">
			<button
				type="button"
				class="forme"
				aria-pressed={activeStyle.bold === true}
				aria-label="Gras"
				aria-keyshortcuts="Control+B Meta+B"
				title="Gras (Ctrl/⌘+B)"
				onclick={toggleBold}><Bold size={16} aria-hidden="true" /></button
			>
			<button
				type="button"
				class="forme"
				aria-pressed={activeStyle.italic === true}
				aria-label="Italique"
				aria-keyshortcuts="Control+I Meta+I"
				title="Italique (Ctrl/⌘+I)"
				onclick={toggleItalic}><Italic size={16} aria-hidden="true" /></button
			>
			{#each ALIGNMENTS as alignment (alignment.value)}
				<button
					type="button"
					class="forme"
					aria-pressed={activeStyle.align === alignment.value}
					aria-label={alignment.label}
					title={alignment.label}
					onclick={() => toggleAlign(alignment.value)}
					><alignment.icon size={16} aria-hidden="true" /></button
				>
			{/each}
			<!-- Le nom visible de chaque choix ; le lecteur d'écran entend « Couleur du texte : … » -->
			<span class="choix">
				<span class="etiquette" aria-hidden="true">Texte</span>
				<MySelect
					type="single"
					fitContent
					triggerClass={COMPACT_TRIGGER}
					items={COLOR_ITEMS}
					bind:value={
						() => activeStyle.color ?? NO_COLOR, (value) => restyle({ color: colorOf(value) })
					}
					triggerAriaLabel="Couleur du texte : {colorLabel(activeStyle.color)}"
				/>
			</span>
			<span class="choix">
				<span class="etiquette" aria-hidden="true">Fond</span>
				<MySelect
					type="single"
					fitContent
					triggerClass={COMPACT_TRIGGER}
					items={COLOR_ITEMS}
					bind:value={
						() => activeStyle.fill ?? NO_COLOR, (value) => restyle({ fill: colorOf(value) })
					}
					triggerAriaLabel="Couleur du fond : {colorLabel(activeStyle.fill)}"
				/>
			</span>
			<span class="choix">
				<span class="etiquette" aria-hidden="true">Format</span>
				<MySelect
					type="single"
					fitContent
					triggerClass={COMPACT_TRIGGER}
					items={NUMBER_KIND_ITEMS}
					bind:value={() => activeNumberKind, chooseNumberKind}
					triggerAriaLabel="Format de nombre : {NUMBER_KIND_LABELS[activeNumberKind].toLowerCase()}"
				/>
				{#if activeStyle.number}
					<MySelect
						type="single"
						fitContent
						triggerClass={COMPACT_TRIGGER}
						items={DECIMALS_ITEMS}
						bind:value={() => String(activeStyle.number?.decimals ?? 0), chooseDecimals}
						triggerAriaLabel="Décimales : {activeStyle.number.decimals}"
					/>
				{/if}
			</span>
			<button
				type="button"
				class="forme effacer"
				title="Effacer la mise en forme de la zone"
				onclick={clearFormatting}
				><Eraser size={16} aria-hidden="true" /> Effacer la mise en forme</button
			>
		</div>
		<p class="annonce-tirage sr-only" role="status">{drawAnnouncement}</p>
		<p class="refus" role="status">{refusal}</p>
		<!-- Une ligne réservée : aide, message ou valeur exacte (une seule à la fois). Sans
	     elle, la grille sautait d'une rangée selon la case choisie — et pendant un clic,
	     la case sous le pointeur enfoncé changeait : la zone s'étendait (verifs-auto) -->
		<div class="sous-barre" class:avec-aide={formulaHint !== null}>
			{#if formulaHint !== null}
				<!-- L'aide des fonctions du tableur (lot 4, §5) : lue à la demande (aria-describedby),
		     pas annoncée à chaque frappe -->
				<p class="note aide-formule" id="atelier-aide-formule">{formulaHint}</p>
			{/if}
			{#if editing === null && selectedNote !== ''}
				<p class="note">{selectedNote}</p>
			{/if}
			{#if editing === null && selectedExact}
				<!-- Q2 : la valeur exacte se voit à la sélection, même quand la case montre ≈ -->
				<p class="note valeur-exacte">
					Valeur exacte :
					<!-- `data-latex` : ce que lisent les vérifications automatisées (`e2e/verifs/`) -->
					<span aria-hidden="true" data-latex={selectedExact.latex}>
						<!-- eslint-disable-next-line svelte/no-at-html-tags -- LaTeX de toLatex, passé par isSafeLatex -->
						{@html selectedExact.markup}
					</span>
					<span class="sr-only">{selectedExact.spoken}</span>
				</p>
			{/if}
		</div>
		<textarea
			bind:this={relay}
			class="relais"
			tabindex="-1"
			aria-label="Presse-papiers de la grille"
			onkeyup={backToCell}
			onblur={() => relay !== undefined && (relay.value = '')}></textarea>

		{#if empty}
			<p class="consigne">
				Tape tes valeurs dans la grille, une par case. Nomme une colonne (L, M…) pour en faire une
				liste : statistiques, nuage et diagrammes s’en servent.
			</p>
		{/if}

		<div class="defilement">
			<table bind:this={grid} role="grid" aria-label="Grille des données">
				<thead>
					<tr>
						<th class="coin" scope="col"><span class="sr-only">Lignes</span></th>
						{#each columns as column (column)}
							{@const letter = columnLetter(column)}
							{@const list = atelier.listAt(column)}
							<th
								scope="col"
								data-column={letter}
								aria-describedby={list
									? `${summaryId(list.name)} ${chartMessageId(list.name)}`
									: undefined}
							>
								<span class="lettre">{letter}</span>
								{#if list}
									<span class="nom-liste">{list.name}</span>
									<button
										type="button"
										class="retirer"
										aria-label="Retirer le nom {list.name} de la colonne {letter}"
										title="Retirer le nom"
										onclick={() => unname(column, list.name)}>×</button
									>
								{:else if naming === column}
									<input
										class="saisie-nom"
										type="text"
										maxlength="4"
										autocomplete="off"
										spellcheck="false"
										aria-label="Nom de la liste de la colonne {letter}"
										bind:value={nameDraft}
										onkeydown={nameKeys}
										onblur={() => (naming = null)}
										{@attach focusAtEnd}
									/>
								{:else}
									<button
										type="button"
										class="nommer"
										aria-label="Nommer la colonne {letter}"
										onclick={() => startNaming(column)}>nommer</button
									>
								{/if}
								<input
									class="titre"
									type="text"
									maxlength={MAX_TITLE_LENGTH}
									autocomplete="off"
									placeholder="titre"
									aria-label="Titre de la colonne {letter}"
									value={atelier.titleOf(column)}
									onchange={(event) => titleChange(column, event)}
									onkeydown={titleKeys}
								/>
							</th>
						{/each}
					</tr>
					{#if lists.length > 0}
						<tr class="apercus">
							<th scope="row"><span class="sr-only">Aperçu</span></th>
							{#each columns as column (column)}
								{@const list = atelier.listAt(column)}
								<td>
									{#if list}
										<!-- Un <span> : la règle globale `main p` impose sa taille -->
										<span
											id={summaryId(list.name)}
											data-apercu={list.name}
											class={list.message ? 'probleme' : 'apercu'}
										>
											{list.message ?? summaryOf(list)}
										</span>
									{/if}
								</td>
							{/each}
						</tr>
					{/if}
				</thead>
				<tbody>
					{#each rows as row (row)}
						<tr>
							<th scope="row" class="numero">{row}</th>
							{#each columns as column (column)}
								{@const address = cellName(column, row)}
								{@const isSelected = selected.column === column && selected.row === row}
								{@const selectedZone = inZone(column, row)}
								{@const value = atelier.cellValue(column, row)}
								{@const style = atelier.styleAt(column, row)}
								<!-- Q-MF-1 : un format de nombre arrondit l'affichage, jamais la valeur -->
								{@const formatted = formatShown(value, style)}
								{@const text =
									isSelected && editing === 'bar' ? draft : (formatted ?? shownOf(value))}
								{@const math =
									(isSelected && editing !== null) || formatted !== null
										? null
										: value.kind === 'number'
											? composed(value.latex)
											: null}
								<td
									role="gridcell"
									data-cell={address}
									tabindex={isSelected ? 0 : -1}
									aria-selected={selectedZone}
									aria-label="{address} : {text || 'vide'}"
									data-latex={math === null || value.kind !== 'number' ? undefined : value.latex}
									class:nombre={value.kind === 'number'}
									class:en-erreur={value.kind === 'error'}
									class:gras={style.bold === true}
									class:italique={style.italic === true}
									style={cellCss(style)}
									class:zone={selectedZone && !isSelected}
									class:active={isSelected}
									class:a-recopier={filling !== null &&
										column >= zone.left &&
										column <= zone.right &&
										row > zone.bottom &&
										row <= filling}
									onpointerdown={(event) => pressCell(event, column, row)}
									onpointerenter={(event) => enterCell(event, column, row)}
									ondblclick={() => doubleClickCell(column, row)}
									onkeydown={cellKeys}
								>
									{#if isSelected && editing === 'cell'}
										<input
											class="edition"
											type="text"
											autocomplete="off"
											spellcheck="false"
											autocorrect="off"
											autocapitalize="off"
											aria-label="Contenu de {address}"
											bind:value={draft}
											onblur={cellInputBlur}
											{@attach focusAtEnd}
										/>
									{:else}
										{#if math}
											<!-- eslint-disable-next-line svelte/no-at-html-tags -- LaTeX de toLatex, passé par isSafeLatex -->
											{@html math.markup}
										{:else}
											{text}
										{/if}
										{#if column === zone.right && row === zone.bottom && editing === null}
											<!-- La poignée : à tirer vers le bas pour recopier (§5) -->
											<span
												class="poignee"
												role="presentation"
												onpointerdown={startFill}
												title="Tirer vers le bas pour recopier"
											></span>
										{/if}
									{/if}
								</td>
							{/each}
						</tr>
					{/each}
				</tbody>
			</table>
		</div>

		<div class="outils">
			{#if fillAsk}
				<label class="recopie-champ">
					Recopier jusqu’à la ligne
					<input
						class="recopie"
						type="text"
						inputmode="numeric"
						autocomplete="off"
						bind:value={fillTo}
						onkeydown={fillKeys}
						{@attach focusAtEnd}
					/>
				</label>
			{:else}
				<!-- Q-L2-2 : indispensable sur tablette, où une zone ne se sélectionne pas au doigt -->
				<button
					type="button"
					class="telecharger"
					title="Recopier la ligne {zone.top} vers le bas (Ctrl/⌘+D)"
					onclick={() => {
						fillTo = String(Math.min(GRID_ROWS, zone.bottom + 5));
						fillAsk = true;
					}}>Recopier vers le bas…</button
				>
			{/if}
			<button
				type="button"
				class="telecharger"
				disabled={empty}
				title={empty ? EMPTY_GRID : ''}
				onclick={downloadCsv}>Télécharger en CSV</button
			>
			<button
				type="button"
				class="telecharger"
				title="Poser un fichier CSV à partir de la case {cellName(zone.left, zone.top)}"
				onclick={() => csvInput?.click()}>Ouvrir un CSV…</button
			>
			<input
				bind:this={csvInput}
				type="file"
				accept=".csv,.txt,text/csv,text/plain"
				class="fichier-csv"
				tabindex="-1"
				aria-hidden="true"
				onchange={openCsv}
			/>
		</div>

		<p class="aide">
			La virgule est décimale : <code>3,14</code> est un seul nombre. Une fraction comme
			<code>1/6</code> se lit aussi. Colle un tableau copié d’un tableur : il se pose à partir de la case
			choisie.
		</p>

		<!-- Diagrammes vivants (outils statistiques, Q36) : recalculés à chaque
	     validation, parce qu'ils relisent la liste au lieu d'en garder une copie -->
		{#each lists as list (list.name)}
			{@const shown = atelier.chartOf(list.name)}
			{#if shown?.kind === 'histogramme'}
				<!-- L'histogramme réglable (lois-post-bac, L3b) : ses curseurs ne changent que le dessin -->
				<section class="diagramme" data-diagramme={list.name}>
					<ListHistogram name={list.name} {write} />
				</section>
			{:else if shown?.kind === 'points'}
				<!-- Le diagramme en points (lois-post-bac, L3c) : un point par individu -->
				<section class="diagramme" data-diagramme={list.name}>
					<ListDotPlot name={list.name} />
				</section>
			{:else if shown}
				{@const chart = listChart(atelier, list.name, shown.partner, shown.kind)}
				<section class="diagramme" data-diagramme={list.name}>
					{#if chart.ok}
						<StatChart node={chart.node} />
						{#if chart.note}
							<!-- P1 : les lignes sans effectif, écartées — jamais en silence -->
							<p class="note">{chart.note}</p>
						{/if}
					{:else}
						<p class="probleme" id={chartMessageId(list.name)}>{chart.message}</p>
					{/if}
				</section>
			{/if}
		{/each}
	</div>
</div>

<ConfirmDialog
	bind:open={confirmUnname}
	title="Retirer le nom {pendingUnname?.name ?? ''} ?"
	description={pendingUnname ? cascadeMessage(pendingUnname.name, pendingUnname.dependents) : ''}
	confirmLabel="Retirer le nom"
	onConfirm={() => {
		if (pendingUnname) unnameNow(pendingUnname.column, pendingUnname.name);
	}}
/>

<style>
	.donnees {
		container: donnees / inline-size;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
		padding: 0.75rem;
		height: 100%;
		min-height: 0;
	}

	.barre {
		display: flex;
		gap: 0.5rem;
		align-items: center;
	}

	.adresse {
		min-width: 3rem;
		font-family: var(--font-mono, monospace);
		font-size: 0.875rem;
		font-weight: 600;
		color: var(--color-muted-foreground);
	}

	.barre input {
		flex: 1;
		min-width: 0;
		padding: 0.25rem 0.5rem;
		border: 1px solid var(--color-border);
		border-radius: 0.25rem;
		background: var(--color-background);
		color: var(--color-foreground);
		font-family: var(--font-mono, monospace);
	}

	.mise-en-forme {
		display: flex;
		flex-wrap: wrap;
		gap: 0.25rem;
		align-items: center;
	}

	.forme {
		display: inline-flex;
		align-items: center;
		gap: 0.25rem;
		min-width: 2rem;
		min-height: 2rem;
		justify-content: center;
		padding: 0 0.375rem;
		border: 1px solid var(--color-border);
		border-radius: 0.25rem;
		background: var(--color-background);
		color: var(--color-foreground);
		font-size: 0.8125rem;
		cursor: pointer;
	}

	.forme[aria-pressed='true'] {
		border-color: var(--color-primary);
		background: color-mix(in srgb, var(--color-primary) 22%, var(--color-background));
	}

	.forme:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 1px;
	}

	/* Une étiquette ne se sépare pas de son choix quand la barre passe à la ligne */
	.choix {
		display: inline-flex;
		align-items: center;
		gap: 0.25rem;
	}

	.etiquette {
		margin-left: 0.375rem;
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
	}

	.refus {
		margin: 0;
		min-height: 1.1rem;
		font-size: 0.8125rem;
		color: var(--color-destructive);
	}

	.consigne {
		margin: 0;
		color: var(--color-muted-foreground);
		font-size: 0.875rem;
		max-width: 44rem;
	}

	.defilement {
		overflow: auto;
		min-height: 0;
		flex: 1;
		border: 1px solid var(--color-border);
		border-radius: 0.375rem;
		background: var(--color-card);
	}

	.corps {
		display: contents;
	}

	/* Téléphone (une colonne, ≤ 720 px, comme « Mes objets ») : la barre, la mise en
	   forme, la consigne et les boutons prennent toute la hauteur, et la grille, qui
	   n'a que le reste, tombait à 2 px (2026-11-23). Elle garde de quoi montrer
	   quelques lignes, et c'est le corps de la vue qui défile, sous la barre. */
	@media (max-width: 720px) {
		.corps {
			display: flex;
			flex: 1;
			flex-direction: column;
			gap: 0.5rem;
			min-height: 0;
			overflow-y: auto;
		}

		/* Une case amenée à l'écran pendant qu'on l'écrit s'arrête sous l'aide collée en haut */
		.corps:has(.avec-aide) {
			scroll-padding-top: 3rem;
		}

		/* L'aide d'une fonction, le temps de l'écrire dans la barre, reste en haut de ce
		   qui défile (par-dessus la grille) : elle se voit pendant la frappe */
		.sous-barre.avec-aide {
			position: sticky;
			top: 0;
			z-index: 4;
			background: var(--color-background);
			/* Un liseré sous l'aide : sa seconde ligne ne touche pas la grille qui passe dessous */
			box-shadow:
				0 0.25rem 0 var(--color-background),
				0 calc(0.25rem + 1px) 0 var(--color-border);
		}

		.defilement {
			flex: 1 0 auto;
			min-height: min(14rem, 60dvh);
			max-height: 70dvh;
		}
	}

	table {
		border-collapse: separate;
		border-spacing: 0;
		font-size: 0.875rem;
	}

	th,
	td {
		border-right: 1px solid var(--color-border);
		border-bottom: 1px solid var(--color-border);
		padding: 0 0.375rem;
		height: 1.75rem;
		white-space: nowrap;
	}

	thead th {
		position: sticky;
		top: 0;
		z-index: 2;
		min-width: 5.5rem;
		background: var(--color-muted);
		font-weight: 600;
		text-align: left;
	}

	.coin,
	.numero,
	.apercus th {
		position: sticky;
		left: 0;
		z-index: 1;
		min-width: 2.5rem;
		background: var(--color-muted);
		color: var(--color-muted-foreground);
		font-weight: 500;
		text-align: right;
	}

	.coin {
		z-index: 3;
	}

	.lettre {
		color: var(--color-muted-foreground);
		margin-right: 0.375rem;
	}

	.nom-liste {
		color: var(--color-foreground);
	}

	.nommer,
	.retirer {
		border: none;
		background: none;
		padding: 0 0.25rem;
		font-size: 0.75rem;
		color: var(--color-muted-foreground);
		cursor: pointer;
	}

	.nommer:hover,
	.retirer:hover {
		color: var(--color-foreground);
	}

	.saisie-nom {
		width: 3rem;
		padding: 0 0.25rem;
		border: 1px solid var(--color-border);
		border-radius: 0.1875rem;
		background: var(--color-background);
		color: var(--color-foreground);
	}

	.apercus td {
		background: var(--color-muted);
		white-space: normal;
		max-width: 12rem;
	}

	.apercu,
	.probleme {
		display: block;
		margin: 0;
		font-size: 0.75rem;
		font-weight: 400;
	}

	.apercu {
		color: var(--color-muted-foreground);
	}

	.probleme {
		color: var(--color-destructive);
	}

	/* `--fond` et `--texte` : la mise en forme de la case (cell-colors.ts, contrastes mesurés) */
	td {
		min-width: 5.5rem;
		cursor: cell;
		background: var(--fond, var(--color-card));
		color: var(--texte, var(--color-foreground));
	}

	td.gras {
		font-weight: 700;
	}

	td.italique {
		font-style: italic;
	}

	/* Q-L2-1 : le mot court d'une erreur, en rouge ; la phrase est sous la barre */
	td.en-erreur {
		color: var(--color-destructive);
		font-style: italic;
	}

	td.nombre {
		text-align: right;
		font-variant-numeric: tabular-nums;
	}

	/* Le cadre pour la case active seule ; le reste de la zone est teinté */
	td.active {
		outline: 2px solid var(--color-primary);
		outline-offset: -2px;
	}

	td:focus-visible {
		outline: 2px solid var(--color-primary);
		outline-offset: -2px;
	}

	.edition {
		width: 100%;
		min-width: 0;
		border: none;
		padding: 0;
		background: transparent;
		color: inherit;
		font: inherit;
		outline: none;
	}

	/* Une ligne sur un écran large ; deux sur un étroit, où les aides et messages longs
	   (`ECARTYPEP(`, `SI(`, « k n'est pas défini… ») et une grande fraction passent à la
	   ligne — mesuré : 28 px sur une ligne, 39 sur deux, jamais trois à 320 px (revue) */
	.sous-barre {
		min-height: 1.75rem;
	}

	@container donnees (max-width: 40rem) {
		.sous-barre {
			min-height: 2.5rem;
		}
	}

	.note {
		margin: 0;
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
	}

	/* Hors de l'écran, jamais caché : un champ caché ne recevrait pas le collage */
	.relais {
		position: fixed;
		left: -9999px;
		width: 1px;
		height: 1px;
		opacity: 0;
	}

	.titre {
		display: block;
		width: 100%;
		min-width: 0;
		margin-top: 0.125rem;
		padding: 0 0.125rem;
		border: 1px solid transparent;
		border-radius: 0.1875rem;
		background: transparent;
		color: var(--color-foreground);
		font-weight: 400;
		font-size: 0.75rem;
	}

	.titre:hover,
	.titre:focus {
		border-color: var(--color-border);
		background: var(--color-background);
	}

	td {
		position: relative;
	}

	/* La poignée : un petit carré au coin de la zone, à tirer vers le bas */
	.poignee {
		position: absolute;
		right: -4px;
		bottom: -4px;
		width: 8px;
		height: 8px;
		background: var(--color-primary);
		border: 1px solid var(--color-card);
		cursor: ns-resize;
		z-index: 1;
		touch-action: none;
	}

	td.a-recopier {
		background: color-mix(in srgb, var(--color-primary) 8%, var(--fond, var(--color-card)));
		outline: 1px dashed var(--color-primary);
		outline-offset: -1px;
	}

	.recopie-champ {
		display: inline-flex;
		gap: 0.375rem;
		align-items: center;
		font-size: 0.8125rem;
	}

	.recopie {
		width: 4.5rem;
		padding: 0.125rem 0.25rem;
		border: 1px solid var(--color-border);
		border-radius: 0.1875rem;
		background: var(--color-background);
		color: var(--color-foreground);
	}

	/* Une teinte légère : le texte de la zone doit rester lisible */
	td.zone {
		background: color-mix(in srgb, var(--color-primary) 14%, var(--fond, var(--color-card)));
	}

	.outils {
		display: flex;
		gap: 0.5rem;
	}

	.telecharger {
		padding: 0.25rem 0.625rem;
		border: 1px solid var(--color-border);
		border-radius: 0.25rem;
		background: var(--color-background);
		color: var(--color-foreground);
		font-size: 0.8125rem;
		cursor: pointer;
	}

	.fichier-csv {
		display: none;
	}

	.telecharger:disabled {
		opacity: 0.5;
		cursor: not-allowed;
	}

	.aide {
		margin: 0;
		font-size: 0.8125rem;
		color: var(--color-muted-foreground);
	}

	.diagramme {
		max-width: 44rem;
	}

	code {
		font-family: var(--font-mono, monospace);
		background: var(--color-muted);
		padding: 0 0.25rem;
		border-radius: 0.1875rem;
	}

	.relancer {
		min-height: 1.75rem;
		padding: 0 0.625rem;
		border: 1px solid var(--color-border);
		border-radius: 0.375rem;
		background: var(--color-background);
		font: inherit;
		cursor: pointer;
		white-space: nowrap;
	}
</style>
