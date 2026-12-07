import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { chargerEvaluation } from './plan';

// Dossier d'évaluation fictif, écrit dans un dossier temporaire
const dossiers: string[] = [];

function planValide() {
	return {
		grades: ['1_SPE'],
		topic: 'Probabilités',
		duration_minutes: 55,
		calculator: 'forbidden',
		description: 'Calculatrice interdite.',
		subjects: [
			{
				label: 'A',
				title: 'Évaluation (sujet A)',
				exercises: [{ key: 'A1', title: 'Questions (sujet A)', category: 'automatisme' }]
			},
			{
				label: 'B',
				title: 'Évaluation (sujet B)',
				exercises: [{ key: 'B1', title: 'Questions (sujet B)', category: 'application' }]
			}
		]
	};
}

function creerDossier(plan: unknown, fichiers: Record<string, string> = {}): string {
	const dossier = mkdtempSync(join(tmpdir(), 'evaluation-'));
	dossiers.push(dossier);
	mkdirSync(join(dossier, 'md'));
	mkdirSync(join(dossier, 'sol'));
	writeFileSync(join(dossier, 'plan.json'), JSON.stringify(plan));
	const defaut = {
		'md/A1.md': 'Énoncé A1',
		'sol/A1.md': 'Corrigé A1',
		'md/B1.md': 'Énoncé B1',
		'sol/B1.md': 'Corrigé B1'
	};
	for (const [chemin, texte] of Object.entries({ ...defaut, ...fichiers })) {
		writeFileSync(join(dossier, chemin), texte);
	}
	return dossier;
}

afterEach(() => {
	for (const d of dossiers.splice(0)) rmSync(d, { recursive: true, force: true });
});

describe('chargerEvaluation', () => {
	it('lit les sujets, leurs exercices, énoncés et corrigés dans l’ordre du plan', () => {
		const evaluation = chargerEvaluation(creerDossier(planValide()));
		expect(evaluation.plan.duration_minutes).toBe(55);
		expect(evaluation.subjects.map((s) => s.title)).toEqual([
			'Évaluation (sujet A)',
			'Évaluation (sujet B)'
		]);
		expect(evaluation.subjects[1].exercises[0]).toMatchObject({
			key: 'B1',
			category: 'application',
			statement: 'Énoncé B1',
			solution: 'Corrigé B1'
		});
	});

	it('refuse un corrigé absent', () => {
		const dossier = creerDossier(planValide());
		rmSync(join(dossier, 'sol', 'B1.md'));
		expect(() => chargerEvaluation(dossier)).toThrow(/Fichier absent : .*sol\/B1\.md/);
	});

	it('refuse un énoncé vide', () => {
		const dossier = creerDossier(planValide(), { 'md/A1.md': '  \n' });
		expect(() => chargerEvaluation(dossier)).toThrow(/Fichier vide : .*md\/A1\.md/);
	});

	it('refuse une catégorie inconnue', () => {
		const plan = planValide();
		plan.subjects[0].exercises[0].category = 'controle';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow(
			/plan\.json refusé — subjects\.0\.exercises\.0\.category/
		);
	});

	it('refuse une clé inattendue dans le plan', () => {
		expect(() => chargerEvaluation(creerDossier({ ...planValide(), points: 20 }))).toThrow(
			/plan\.json refusé/
		);
	});

	it('refuse deux exercices de même titre', () => {
		const plan = planValide();
		plan.subjects[1].exercises[0].title = 'Questions (sujet A)';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow(
			"Titre d'exercice en double : Questions (sujet A)"
		);
	});

	it('refuse deux sujets de même lettre', () => {
		const plan = planValide();
		plan.subjects[1].label = 'A';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow('Lettre de sujet en double : A');
	});

	it('refuse une lettre de sujet qui sortirait du dossier', () => {
		const plan = planValide();
		plan.subjects[1].label = '../x';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow(/subjects\.1\.label/);
	});

	it('refuse une clé qui sortirait du dossier', () => {
		const plan = planValide();
		plan.subjects[1].exercises[0].key = '../x';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow(/subjects\.1\.exercises\.0\.key/);
	});

	it('refuse deux clés identiques à la casse près (même fichier sur macOS)', () => {
		const plan = planValide();
		plan.subjects[1].exercises[0].key = 'a1';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow("Clé d'exercice en double : a1");
	});

	it('refuse un titre contenant un guillemet droit', () => {
		const plan = planValide();
		plan.subjects[0].exercises[0].title = 'Le "jeu" (sujet A)';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow(/exercises\.0\.title/);
	});

	it('refuse un niveau vide', () => {
		expect(() => chargerEvaluation(creerDossier({ ...planValide(), grades: [] }))).toThrow(
			/plan\.json refusé — grades/
		);
	});

	it('lit les lettres de fonctions déclarées', () => {
		const plan = planValide();
		Object.assign(plan.subjects[0].exercises[0], { generic_functions: ['f', 'g'] });
		const evaluation = chargerEvaluation(creerDossier(plan));
		expect(evaluation.subjects[0].exercises[0].generic_functions).toEqual(['f', 'g']);
	});

	it('nomme plan.json quand il est illisible', () => {
		const dossier = creerDossier(planValide());
		writeFileSync(join(dossier, 'plan.json'), '{ "grades": [');
		expect(() => chargerEvaluation(dossier)).toThrow(/plan\.json illisible/);
	});

	it('refuse deux exercices de même clé', () => {
		const plan = planValide();
		plan.subjects[1].exercises[0].key = 'A1';
		expect(() => chargerEvaluation(creerDossier(plan))).toThrow("Clé d'exercice en double : A1");
	});
});
