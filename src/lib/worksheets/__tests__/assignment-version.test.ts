/**
 * Version d'une affectation vue par le prof (ADR 0050, A7, A8, Q13)
 */
import { describe, it, expect } from 'vitest';
import {
	assignableVersionItems,
	assignmentVersionBadge,
	latestReadyVersionId,
	switchVersionMessage,
	type AssignableVersion
} from '../assignment-version.ts';

const v1: AssignableVersion = { id: 'v1', number: 1, note: null, status: 'ready' };
const v2: AssignableVersion = { id: 'v2', number: 2, note: ' exercice 4 retiré ', status: 'ready' };
const v3: AssignableVersion = { id: 'v3', number: 3, note: 'à finir', status: 'preparing' };

describe('menu de version du formulaire d’affectation', () => {
	it('versions prêtes seulement, la plus récente d’abord, avec la note', () => {
		expect(assignableVersionItems([v1, v2, v3])).toEqual([
			{ value: 'v2', label: 'v2 · exercice 4 retiré' },
			{ value: 'v1', label: 'v1' }
		]);
	});

	it('une note qui commence par son numéro se lit seule', () => {
		expect(
			assignableVersionItems([v1, { ...v2, note: 'v2 : exercice 4 retiré' }]).map((i) => i.label)
		).toEqual(['v2 : exercice 4 retiré', 'v1']);
		expect(
			assignableVersionItems([v1, { ...v2, note: 'v20 ans après' }]).map((i) => i.label)
		).toEqual(['v2 · v20 ans après', 'v1']);
	});

	it('une seule version prête (la v2 en préparation) : pas de menu', () => {
		expect(assignableVersionItems([v1, { ...v2, status: 'preparing' }])).toEqual([]);
	});

	it('par défaut : la dernière prête', () => {
		expect(latestReadyVersionId([v1, v2, v3])).toBe('v2');
		expect(latestReadyVersionId([v3])).toBeNull();
	});
});

describe('badge de version d’une carte d’affectation', () => {
	it('fiche à une seule version : rien', () => {
		expect(assignmentVersionBadge([v1], 'v1')).toBeNull();
	});

	it('en v1 alors que la v2 est prête : « Passer à la v2 »', () => {
		expect(assignmentVersionBadge([v1, v2, v3], 'v1')).toEqual({
			number: 1,
			newer: { id: 'v2', number: 2 }
		});
	});

	it('déjà sur la dernière prête, la v3 en préparation : aucune proposition', () => {
		expect(assignmentVersionBadge([v1, v2, v3], 'v2')).toEqual({ number: 2, newer: null });
	});

	it('la v2 seulement en préparation : la v1 reste sans proposition', () => {
		expect(assignmentVersionBadge([v1, { ...v2, status: 'preparing' }], 'v1')).toEqual({
			number: 1,
			newer: null
		});
	});
});

describe('message de confirmation', () => {
	it('accorde au nombre d’élèves', () => {
		expect(switchVersionMessage(28)).toBe(
			'28 élèves verront la nouvelle composition à leur prochaine ouverture.'
		);
		expect(switchVersionMessage(1)).toBe(
			'1 élève verra la nouvelle composition à sa prochaine ouverture.'
		);
		expect(switchVersionMessage(0)).toBe('Aucun élève n’a encore cette fiche.');
	});
});
