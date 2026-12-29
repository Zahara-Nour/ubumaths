/**
 * Liste des modèles du dialogue « Créer depuis un modèle »
 * ========================================================
 *
 * Le serveur refuse d'instancier un brouillon ou un modèle archivé. La liste
 * les montre quand même (le professeur sait qu'ils existent), mais grisés et
 * nommés : on ne peut plus choisir un modèle voué au refus.
 */

import { describe, it, expect } from 'vitest';
import type { GradeCode } from '#lib/types/grades.ts';
import {
	ALL_GRADES,
	defaultTemplateGrade,
	filterTemplatesByGrade,
	templateGradeItems,
	templateSelectItems
} from '../template-select-items';

describe('templateSelectItems', () => {
	it('un modèle publié : choisissable, titre seul', () => {
		expect(
			templateSelectItems([{ id: 'a', title: 'Fonctions', status: 'published', isOwner: true }])
		).toEqual([{ value: 'a', label: 'Fonctions', disabled: false }]);
	});

	it('un brouillon : grisé, marqué « brouillon »', () => {
		expect(
			templateSelectItems([{ id: 'b', title: 'Second degré', status: 'draft', isOwner: true }])
		).toEqual([{ value: 'b', label: 'Second degré (brouillon)', disabled: true }]);
	});

	it('un modèle archivé : grisé, marqué « archivé »', () => {
		expect(
			templateSelectItems([{ id: 'c', title: 'Vecteurs', status: 'archived', isOwner: true }])
		).toEqual([{ value: 'c', label: 'Vecteurs (archivé)', disabled: true }]);
	});

	it('le modèle public d’un autre garde sa mention « (public) »', () => {
		expect(
			templateSelectItems([{ id: 'd', title: 'Suites', status: 'published', isOwner: false }])
		).toEqual([{ value: 'd', label: 'Suites (public)', disabled: false }]);
	});
});

describe('choix du niveau dans « Créer depuis un modèle »', () => {
	const modele = (id: string, grades: GradeCode[]) => ({
		id,
		title: `Chapitre ${id}`,
		status: 'published' as const,
		isOwner: true,
		grades
	});
	// Volontairement mélangés, comme la liste d'avant.
	const modeles = [
		modele('t1', ['T_SPE']),
		modele('s1', ['6']),
		modele('sans', []),
		modele('t2', ['T_SPE', 'T_COMP']),
		modele('s2', ['6'])
	];
	const ids = (liste: { id: string }[]) => liste.map((m) => m.id);

	it('un niveau ne montre que ses modèles, dans l’ordre reçu', () => {
		expect(ids(filterTemplatesByGrade(modeles, '6'))).toEqual(['s1', 's2']);
		expect(ids(filterTemplatesByGrade(modeles, 'T_COMP'))).toEqual(['t2']);
	});

	it('« tous les niveaux » : rien ne manque, regroupé par niveau, sans niveau à la fin', () => {
		expect(ids(filterTemplatesByGrade(modeles, ALL_GRADES))).toEqual([
			's1',
			's2',
			't1',
			't2',
			'sans'
		]);
	});

	it('les niveaux proposés : ceux qui ont un modèle, dans l’ordre de la scolarité', () => {
		expect(templateGradeItems(modeles).map((i) => i.value)).toEqual([
			'6',
			'T_SPE',
			'T_COMP',
			ALL_GRADES
		]);
	});

	it('au départ : le niveau de la classe', () => {
		expect(defaultTemplateGrade(modeles, '6')).toBe('6');
	});

	it('classe sans niveau, ou niveau sans modèle : tous les niveaux', () => {
		expect(defaultTemplateGrade(modeles, null)).toBe(ALL_GRADES);
		expect(defaultTemplateGrade(modeles, 'T_EXP')).toBe(ALL_GRADES);
	});

	it('« tous les niveaux » : le libellé dit le niveau', () => {
		expect(templateSelectItems([modele('s1', ['6'])], true)[0].label).toBe('6e · Chapitre s1');
		expect(templateSelectItems([modele('sans', [])], true)[0].label).toBe('Chapitre sans');
	});
});
