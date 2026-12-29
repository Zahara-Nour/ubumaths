/** Ce que « Tout publier » emporte, et ce que sa confirmation annonce. */
import { describe, it, expect } from 'vitest';
import { describePublication, pendingItems, type Publishable } from '../publish-batch';

function r(partiel: Partial<Publishable> = {}): Publishable {
	return {
		contentType: 'checklist',
		contentId: 'a',
		label: 'Dériver',
		publishedAt: null,
		hidden: false,
		...partiel
	};
}

describe('pendingItems', () => {
	it('écarte le publié, le masqué et l’archivé', () => {
		expect(
			pendingItems([
				r(),
				r({ contentId: 'b', publishedAt: '2026-10-02T05:36:02.215Z' }),
				r({ contentId: 'c', hidden: true }),
				r({ contentId: 'd', contentType: 'blockly', archived: true })
			])
		).toEqual([{ contentType: 'checklist', itemId: 'a', label: 'Dériver' }]);
	});

	it('coupe un libellé très long, que le serveur refuserait', () => {
		expect(pendingItems([r({ label: 'x'.repeat(500) })])[0].label).toHaveLength(200);
	});
});

describe('describePublication', () => {
	const de = (...types: Publishable['contentType'][]) =>
		describePublication(types.map((contentType) => ({ contentType, itemId: 'a', label: 'x' })));

	it('compte par type, au pluriel et au singulier', () => {
		expect(de('checklist', 'checklist', 'series')).toBe(
			'2 objectifs et 1 série seront visibles par les élèves.'
		);
		expect(de('series')).toBe('1 série sera visible par les élèves.');
	});

	it('dit que les fiches sont distribuées et les exercices ouverts', () => {
		const texte = de('document', 'worksheet', 'exercise', 'blockly');
		expect(texte).toContain(
			'1 document, 1 fiche, 1 exercice et 1 exercice Blocs seront visibles par les élèves.'
		);
		expect(texte).toContain('Les fiches seront distribuées à toute la classe, immédiatement.');
		expect(texte).toContain('Les exercices seront ouverts à toute la classe.');
	});
});
