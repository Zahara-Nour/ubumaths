<!--
	Question Template Card Component
	=================================

	Card view display for question templates in the admin list.

	Features:
	- Compact card layout with type badge (+ « Cours » for a course question)
	- Statement preview (first text content)
	- Grade level badges
	- Created date display
	- Action buttons (Preview, Edit, Duplicate, Delete)
	- Hover effects

	Props:
	- template: QuestionTemplate
	- path: chemin dans l'arbre des notions (« Branche › Notion › Sous-notion »,
	  « Non rangé »), calculé par le serveur ; absent = rien d'affiché
	- onPreview: (id: string) => void
	- onEdit: (id: string) => void
	- onDuplicate: (id: string) => void
	- onDelete: (id: string) => void
-->

<script lang="ts">
	import type { QuestionTemplate } from '#lib/questions/types.ts';
	import { getQuestionType, QUESTION_TYPE_LABELS } from '#lib/questions/types.ts';
	import { readIntent, TEMPLATE_INTENT_LABELS } from '#lib/questions/template-intent.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Badge } from '#lib/components/ui/badge/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import { Eye, Pencil, Copy, Trash2 } from '@lucide/svelte';

	interface Props {
		template: QuestionTemplate;
		path?: string | null;
		onPreview: (id: string) => void;
		onEdit: (id: string) => void;
		onDuplicate: (id: string) => void;
		onDelete: (id: string) => void;
	}

	let { template, path = null, onPreview, onEdit, onDuplicate, onDelete }: Props = $props();

	// Intention (ADR 0057) : `null` pour une application
	let intent = $derived(readIntent(template));

	/**
	 * Get badge color for question type
	 */
	function getTypeBadgeClass(type: string): string {
		switch (type) {
			case 'fill_in_blanks':
				return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200';
			case 'course_card':
				return 'bg-sky-100 text-sky-800 dark:bg-sky-900 dark:text-sky-200';
			default:
				return 'bg-muted text-muted-foreground';
		}
	}

	/**
	 * Get display label for question type
	 */
	function getTypeLabel(type: string): string {
		const types: Record<string, string> = QUESTION_TYPE_LABELS;
		return types[type] || type;
	}

	/**
	 * Get display title (with LaTeX support)
	 */
	function getDisplayTitle(template: QuestionTemplate): string {
		if (template.title && template.title.trim().length > 0) {
			// Return title as-is (LaTeX will be rendered by MathLive if needed)
			return template.title.length > 150
				? template.title.substring(0, 150) + '...'
				: template.title;
		}
		// Fallback to old behavior for templates without title
		return getStatementPreview(template);
	}

	/**
	 * Get first text content from statement (for fallback preview)
	 * Used only for templates without title (legacy)
	 */
	function getStatementPreview(template: QuestionTemplate): string {
		// Handle new variations structure
		if (!template.variations || template.variations.length === 0) {
			return '(No variations)';
		}

		const statement = template.variations[0].statement;
		if (!statement || !Array.isArray(statement)) {
			return '(No statement)';
		}

		const textField = statement.find((s) => s.type === 'text');
		if (!textField) return '(No text content)';

		const content = textField.content;
		// Remove LaTeX delimiters for preview
		const cleaned = content.replace(/\$\$/g, '');
		return cleaned.length > 150 ? cleaned.substring(0, 150) + '...' : cleaned;
	}
</script>

<Card.Root class="group transition-shadow hover:shadow-md">
	<Card.Header class="space-y-3">
		<!-- Type badge -->
		<div class="flex items-start justify-between gap-2">
			<div class="flex flex-wrap gap-1">
				<Badge class={getTypeBadgeClass(getQuestionType(template))}>
					{getTypeLabel(getQuestionType(template))}
				</Badge>
				<!-- Intention (ADR 0057) : rien pour une application -->
				{#if intent}
					<Badge variant="outline" title="Intention">{TEMPLATE_INTENT_LABELS[intent]}</Badge>
				{/if}
			</div>
			<span class="text-xs text-muted-foreground">
				{new Date(template.created_at || new Date()).toLocaleDateString('fr-FR')}
			</span>
		</div>

		<!-- Title -->
		<h3 class="line-clamp-2 text-base font-semibold">
			{getDisplayTitle(template)}
		</h3>
	</Card.Header>

	<Card.Content class="space-y-3">
		<!-- Categories -->
		<div class="space-y-1">
			{#if path}
				<div class="flex items-center gap-2 text-xs text-muted-foreground">
					<span class="font-medium">Rangé dans:</span>
					<span>{path}</span>
				</div>
			{/if}
			<div class="flex items-center gap-2 text-xs text-muted-foreground">
				<span class="font-medium">Niveau:</span>
				<Badge variant="secondary" class="text-xs">{template.level}</Badge>
			</div>
		</div>

		<!-- Grades -->
		<div class="flex flex-wrap gap-1">
			{#each template.grades.slice(0, 4) as grade (grade)}
				<Badge variant="outline" class="text-xs">{grade}</Badge>
			{/each}
			{#if template.grades.length > 4}
				<Badge variant="outline" class="text-xs">+{template.grades.length - 4}</Badge>
			{/if}
		</div>

		<!-- Actions -->
		<div class="flex gap-1">
			<Button
				variant="ghost"
				size="sm"
				class="flex-1"
				onclick={() => onPreview(template.id)}
				title="Aperçu"
			>
				<Eye class="mr-1 h-4 w-4" />
				<span class="hidden sm:inline">Aperçu</span>
			</Button>
			<Button
				variant="ghost"
				size="sm"
				class="flex-1"
				onclick={() => onEdit(template.id)}
				title="Modifier"
			>
				<Pencil class="mr-1 h-4 w-4" />
				<span class="hidden sm:inline">Modifier</span>
			</Button>
			<Button variant="ghost" size="sm" onclick={() => onDuplicate(template.id)} title="Dupliquer">
				<Copy class="h-4 w-4" />
			</Button>
			<Button variant="ghost" size="sm" onclick={() => onDelete(template.id)} title="Supprimer">
				<Trash2 class="h-4 w-4 text-destructive" />
			</Button>
		</div>
	</Card.Content>
</Card.Root>
