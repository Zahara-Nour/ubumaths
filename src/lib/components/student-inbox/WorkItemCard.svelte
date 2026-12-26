<!--
	WorkItemCard
	============
	One row in the unified student work inbox. Renders a single `WorkItem`
	from any of the four assignment sources (assessment, exercise, worksheet,
	python) in a consistent, source-aware card.

	The whole card is a link (`href={item.href}`) so the click target is large
	on mobile. The CTA button is a *decorative* `<span>` styled with
	`buttonVariants` — nested `<a>` would be invalid HTML, so we keep a single
	interactive element (the wrapping anchor).

	Visual semantics:
	- Badge color encodes the source (Test/Exercice/Fiche/Python).
	- A discreet dot is rendered when the student has opened the item but not
	  finished it (`viewed && status === 'todo'`).
	- "Done" items (rendered inside the "Fait cette semaine" section) show
	  `Fait <relative>` instead of the due date.
-->

<script lang="ts">
	import { lore } from '#lib/config/lore.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import { buttonVariants } from '#lib/components/ui/button/button.svelte';
	import {
		ClipboardList,
		BookOpen,
		FileText,
		Code,
		FileCode,
		GraduationCap,
		Layers,
		Clock,
		NotebookPen,
		Puzzle
	} from '@lucide/svelte';
	import { resolvePath } from '#lib/navigation/resolve-path.ts';
	import { format, formatDistanceToNow } from 'date-fns';
	import { fr } from 'date-fns/locale';
	import { formatDeadline } from '#lib/utils/dates.ts';
	import { cn } from '#lib/utils.ts';
	import type { WorkItem, WorkSource } from '#lib/types/student-inbox.ts';
	import { formatGrade } from '#lib/types/evaluation.ts';
	import HomeworkItemCard from './HomeworkItemCard.svelte';

	interface Props {
		item: WorkItem;
	}

	let { item }: Props = $props();

	type BadgeVariant = 'default' | 'secondary' | 'destructive' | 'outline' | 'warning' | 'success';

	interface SourceMeta {
		label: string;
		badgeVariant: BadgeVariant;
		cta: string;
		icon: typeof FileText;
	}

	// Source-specific visual + textual mapping. Kept as a static map so the
	// values are obvious at a glance and easy to tweak in code review.
	const SOURCE_META: Record<WorkSource, SourceMeta> = {
		assessment: {
			label: 'Test',
			badgeVariant: 'destructive',
			cta: 'Commencer',
			icon: ClipboardList
		},
		exercise: {
			label: lore.learning.exercise,
			badgeVariant: 'default',
			cta: 'Travailler',
			icon: BookOpen
		},
		worksheet: {
			label: 'Fiche',
			badgeVariant: 'secondary',
			cta: 'Consulter',
			icon: FileText
		},
		python: {
			label: 'Python',
			badgeVariant: 'outline',
			cta: 'Coder',
			icon: Code
		},
		python_notebook: {
			label: 'Notebook',
			badgeVariant: 'outline',
			cta: 'Ouvrir',
			icon: NotebookPen
		},
		python_file: {
			label: 'Fichier Python',
			badgeVariant: 'outline',
			cta: 'Ouvrir',
			icon: FileCode
		},
		blockly: {
			label: 'Blocs',
			badgeVariant: 'outline',
			cta: 'Programmer',
			icon: Puzzle
		},
		series: {
			label: 'Série',
			badgeVariant: 'default',
			cta: 'Commencer',
			icon: Layers
		},
		// Rendu par HomeworkItemCard (case « Fait », pas de lien) ; gardé ici
		// pour que la table couvre toutes les sources.
		homework: {
			label: 'Cahier de texte',
			badgeVariant: 'secondary',
			cta: 'Voir',
			icon: ClipboardList
		}
	};

	const meta = $derived(SOURCE_META[item.source]);
	const SourceIcon = $derived(meta.icon);

	// Une série faite se refait, avec de nouveaux nombres
	const ctaLabel = $derived(
		item.source === 'series' && item.status === 'done' ? 'Refaire' : meta.cta
	);

	// `viewed` is currently only ever true for exercises (the other 3 sources
	// don't expose a tracking column to the aggregator).
	const showViewedDot = $derived(item.viewed && item.status === 'todo');

	// Due-date / done-date line. When status === 'done' the item lives in
	// "Fait cette semaine"; `formatDeadline` returns "Expiré" for past dates
	// which would render as "Fait Expiré", so we use `formatDistanceToNow`
	// for the done case (returns e.g. "il y a 2 jours").
	const dateLabel = $derived.by(() => {
		if (item.status === 'done' && item.doneAt) {
			return `Fait ${formatDistanceToNow(new Date(item.doneAt), { locale: fr, addSuffix: true })}`;
		}
		if (item.dueAt && item.source === 'series') {
			// Une date sans heure, stockée en fin de journée UTC : lue telle quelle, sinon l'heure
			// de Paris la ferait glisser au lendemain (comme HomeworkItemCard)
			const day = new Date(`${item.dueAt.slice(0, 10)}T12:00:00`);
			return `Pour le ${format(day, 'EEEE d MMMM', { locale: fr })}`;
		}
		if (item.dueAt) {
			return formatDeadline(item.dueAt, 'detailed');
		}
		return null;
	});

	const ctaVariant = $derived(item.status === 'done' ? 'outline' : 'default');
</script>

{#if item.source === 'homework'}
	<HomeworkItemCard {item} />
{:else}
	<a
		href={resolvePath(item.href)}
		class="group block rounded-lg outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2"
		aria-label="{meta.label} : {item.title}"
	>
		<Card.Root
			class="flex flex-col gap-3 p-4 transition-shadow group-hover:shadow-md sm:flex-row sm:items-center sm:justify-between"
		>
			<!-- Left: badge + title block -->
			<div class="min-w-0 flex-1">
				<div class="mb-1.5 flex flex-wrap items-center gap-2">
					<Badge variant={meta.badgeVariant}>
						<SourceIcon class="mr-1 h-3 w-3" />
						{meta.label}
					</Badge>
					{#if item.formLabel}
						<Badge variant="outline" data-testid="work-item-form">{item.formLabel}</Badge>
					{/if}
					{#if item.bestGrade !== null && item.bestGrade !== undefined}
						<Badge variant="secondary" data-testid="work-item-grade">
							{formatGrade(item.bestGrade)}
						</Badge>
					{/if}
					{#if item.seriesResult && item.seriesResult.total > 0}
						<Badge variant="secondary" data-testid="work-item-series-result">
							{item.seriesResult.correct} sur {item.seriesResult.total}
						</Badge>
					{/if}
					{#if item.resumable}
						<!-- La carte entière mène à la reprise (lien de la carte) -->
						<Badge variant="outline" data-testid="work-item-resume">
							Reprendre la tentative en cours
						</Badge>
					{/if}
					{#if showViewedDot}
						<span
							class="text-base leading-none text-primary/50"
							aria-label="Déjà ouvert"
							title="Déjà ouvert"
						>
							•
						</span>
					{/if}
				</div>

				<h3 class="truncate text-base leading-tight font-semibold">
					{item.title}
				</h3>

				{#if item.note}
					<p class="mt-1 text-sm break-words whitespace-pre-line" data-testid="work-item-note">
						{item.note}
					</p>
				{/if}

				{#if item.className}
					<p class="mt-1 flex items-center gap-1 text-xs text-muted-foreground">
						<GraduationCap class="h-3 w-3 flex-shrink-0" />
						<span class="truncate">{item.className}</span>
					</p>
				{/if}

				{#if dateLabel}
					<p
						class="mt-1 flex items-center gap-1 text-xs"
						class:text-muted-foreground={item.status === 'done'}
						class:text-foreground={item.status === 'todo'}
					>
						<Clock class="h-3 w-3 flex-shrink-0" />
						<span>{dateLabel}</span>
					</p>
				{/if}
			</div>

			<!-- Right: CTA. Decorative <span> styled like a button — the actual
		     click target is the wrapping <a> to keep the HTML semantics clean. -->
			<div class="flex-shrink-0">
				<span
					class={cn(buttonVariants({ variant: ctaVariant, size: 'sm' }), 'w-full sm:w-auto')}
					aria-hidden="true"
				>
					{ctaLabel}
				</span>
			</div>
		</Card.Root>
	</a>
{/if}
