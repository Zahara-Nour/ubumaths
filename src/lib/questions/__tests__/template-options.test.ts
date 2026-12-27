import { describe, it, expect } from 'vitest';
import {
	searchTemplateOptions,
	templateOptionDetail,
	type TemplateOption
} from '../template-options';

const base = { grades: ['4'], level: 2, draft: false };
const A: TemplateOption = {
	...base,
	id: 'a',
	title: 'Équations du premier degré',
	notion: 'Équations'
};
const B: TemplateOption = { ...base, id: 'b', title: 'Aire du disque', notion: 'Aires' };
const C: TemplateOption = {
	...base,
	id: 'c',
	title: 'Fonction linéaire',
	notion: null,
	level: null
};

describe('searchTemplateOptions', () => {
	it('tous les mots, sans accents, au singulier ou au pluriel, au début d’un mot', () => {
		expect(searchTemplateOptions([A, B, C], 'degre equation')).toEqual([A]);
		expect(searchTemplateOptions([A, B, C], 'aire')).toEqual([B]);
	});
	it('cherche aussi la notion et la classe', () => {
		expect(searchTemplateOptions([A, B, C], 'aires 4eme')).toEqual([B]);
	});
	it('trop court → pas de recherche', () => {
		expect(searchTemplateOptions([A, B, C], ' a ')).toBeNull();
	});
});

it('templateOptionDetail : classe, niveau, notion, sans blanc', () => {
	expect(templateOptionDetail(A)).toMatch(/ · niveau 2 · Équations$/);
	expect(templateOptionDetail(C)).not.toContain('·');
});
