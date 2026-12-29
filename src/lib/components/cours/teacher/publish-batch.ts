/**
 * « Tout publier » : ce qui part, et ce que la confirmation annonce.
 *
 * Logique pure, sans Svelte, pour être testée seule.
 */

import type { ChapterContentType } from '#lib/types/chapters.ts';

/** Ce qu'il faut savoir d'une ressource du plan pour décider si elle part. */
export interface Publishable {
	contentType: ChapterContentType;
	contentId: string;
	label: string;
	publishedAt: string | null;
	hidden: boolean;
	/** Exercice Blocs archivé : il ne se publie plus. */
	archived?: boolean;
}

/** Un élément envoyé au serveur ; `label` ne sert qu'à nommer un refusé. */
export interface BatchItem {
	contentType: ChapterContentType;
	itemId: string;
	label: string;
}

/** Le serveur borne le libellé à cette longueur. */
const MAX_LABEL_LENGTH = 200;

/** Dans l'ordre où la confirmation les cite. */
const TYPE_NAMES: [ChapterContentType, singular: string, plural: string][] = [
	['checklist', 'objectif', 'objectifs'],
	['document', 'document', 'documents'],
	['series', 'série', 'séries'],
	['worksheet', 'fiche', 'fiches'],
	['exercise', 'exercice', 'exercices'],
	['blockly', 'exercice Blocs', 'exercices Blocs']
];

/** Les éléments encore préparés : ni publiés, ni masqués, ni archivés. */
export function pendingItems(resources: readonly Publishable[]): BatchItem[] {
	return resources
		.filter((r) => r.publishedAt === null && !r.hidden && !r.archived)
		.map((r) => ({
			contentType: r.contentType,
			itemId: r.contentId,
			label: r.label.slice(0, MAX_LABEL_LENGTH)
		}));
}

/** La phrase de confirmation : combien, de quoi, et ce qui est donné à la classe. */
export function describePublication(items: readonly BatchItem[]): string {
	const count = (type: ChapterContentType) => items.filter((i) => i.contentType === type).length;
	const parts = TYPE_NAMES.filter(([type]) => count(type) > 0).map(
		([type, singular, plural]) => `${count(type)} ${count(type) > 1 ? plural : singular}`
	);
	const list =
		parts.length > 1 ? `${parts.slice(0, -1).join(', ')} et ${parts[parts.length - 1]}` : parts[0];

	const sentences = [
		items.length > 1
			? `${list} seront visibles par les élèves.`
			: `${list} sera visible par les élèves.`
	];
	if (count('worksheet') > 0) {
		sentences.push('Les fiches seront distribuées à toute la classe, immédiatement.');
	}
	if (count('exercise') + count('blockly') > 0) {
		sentences.push('Les exercices seront ouverts à toute la classe.');
	}
	return sentences.join(' ');
}
