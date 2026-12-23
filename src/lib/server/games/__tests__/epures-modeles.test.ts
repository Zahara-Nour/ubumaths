/**
 * Les 20 épures de la campagne, tirées des modèles du lot 1 : chacune se tire, sa solution
 * d'auteur la gagne, un trait de trop la rend « trop longue », un trait de moins « fausse ».
 */
import { readFileSync, readdirSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { constructionExpected, constructionShapes } from '#lib/questions/construction/positions.ts';
import {
	serializeConstructionAnswer,
	type DrawnObject
} from '#lib/questions/construction/answer.ts';
import { NOMBRE_EPURES, valeurEpure } from '#lib/games/epures/campagne.ts';
import { figurePleine, gestesTraces, jugerEpure } from '#lib/games/epures/epures.ts';
import { epureDuModele, lireEpure, lireEpures, MODELES_EPURES } from '../epures-modeles.ts';

const DOSSIER = 'scripts/questions/epures-lot1';
const lignes = readdirSync(DOSSIER)
	.filter((f) => f.endsWith('.json'))
	.sort()
	.map((f) => {
		const brut = JSON.parse(readFileSync(`${DOSSIER}/${f}`, 'utf8'));
		return { ...brut, status: 'published' } as QuestionTemplateRow;
	});

/** Faux client : rend les modèles demandés parmi `publies` */
function client(publies: QuestionTemplateRow[]) {
	return {
		from: () => ({
			select: () => ({
				in: (_: string, ids: string[]) => ({
					eq: async () => ({ data: publies.filter((l) => ids.includes(l.id)), error: null })
				})
			})
		})
	} as unknown as SupabaseClient<Database>;
}

const epures = await lireEpures(client(lignes));
/** Les traits de l'auteur ; pour un milieu, l'élève place aussi le point (pas un geste) */
const solutionDe = (source: string): DrawnObject[] => [
	...constructionShapes(source).epure!.solution,
	...(source.includes('verifier: point')
		? [...constructionExpected(source).positions.values()].map(({ x, y }): DrawnObject => ({
				kind: 'point',
				x,
				y
			}))
		: [])
];

describe('la campagne', () => {
	it('20 épures, dans l’ordre des modèles', () => {
		expect(MODELES_EPURES.map((m) => m.id)).toEqual(lignes.map((l) => l.id));
		expect(MODELES_EPURES.map((m) => m.variations)).toEqual(
			lignes.map((l) => toQuestionTemplate(l).variations.length)
		);
		expect(epures.map((e) => e.numero)).toEqual(
			Array.from({ length: NOMBRE_EPURES }, (_, i) => i + 1)
		);
	});

	it('la même figure à chaque tirage', async () => {
		expect(await lireEpures(client(lignes))).toEqual(epures);
	});

	it.each(epures)('épure $numero : énoncé sans figure, solution gagnante', (epure) => {
		expect(epure.enonce).toMatch(/construis/);
		expect(epure.enonce).not.toContain('```');
		const solution = solutionDe(epure.source);
		const reponse = serializeConstructionAnswer(solution);
		expect(gestesTraces(reponse)).toBe(epure.budget);
		expect(jugerEpure(epure, reponse)).toEqual({
			verdict: 'gagnee',
			gestes: epure.budget,
			message: null
		});
	});

	it.each(epures)('épure $numero : un cercle de trop, juste mais trop longue', (epure) => {
		const solution = solutionDe(epure.source);
		const cercle = solution.find((o) => o.kind === 'cercle' || o.kind === 'report')!;
		const reponse = serializeConstructionAnswer([...solution, cercle]);
		const n = epure.budget + 1;
		expect(jugerEpure(epure, reponse)).toEqual({
			verdict: 'trop_longue',
			gestes: n,
			message: `Juste, mais en ${n} gestes : on peut en ${epure.budget}.`
		});
	});

	it.each(epures)('épure $numero : sans le dernier trait, fausse, avec un message', (epure) => {
		const reponse = serializeConstructionAnswer(solutionDe(epure.source).slice(0, -1));
		const jugement = jugerEpure(epure, reponse);
		expect(jugement?.verdict).toBe('fausse');
		expect(jugement?.message).toBeTruthy();
	});
});

describe('épure introuvable ou réponse vide', () => {
	it('modèle dépublié : ses épures manquent, les autres restent', async () => {
		const reste = await lireEpures(client(lignes.slice(1)));
		expect(reste.map((e) => e.numero)[0]).toBe(4);
		expect(reste).toHaveLength(17);
		expect(await lireEpure(client(lignes.slice(1)), 2)).toBeNull();
	});

	it('variation retirée : son épure manque', () => {
		const modele = toQuestionTemplate(lignes[0]);
		const court = { ...modele, variations: modele.variations.slice(0, 2) };
		expect(epureDuModele(court, 2)).not.toBeNull();
		expect(epureDuModele(court, 3)).toBeNull();
	});

	it('numéro hors campagne : null', async () => {
		expect(await lireEpure(client(lignes), 0)).toBeNull();
		expect(await lireEpure(client(lignes), 21)).toBeNull();
	});

	it('construction vide ou illisible : rien à juger', () => {
		expect(jugerEpure(epures[0], '')).toBeNull();
		expect(jugerEpure(epures[0], 'droite(1;2)')).toBeNull();
		expect(gestesTraces('n’importe quoi')).toBe(0);
	});

	it('figure pleine : dite avant que la figure ne refuse un trait', () => {
		const cercle: DrawnObject = { kind: 'cercle', cx: 1, cy: 1, x: 2, y: 1 };
		const traces = (n: number) => serializeConstructionAnswer(Array(n).fill(cercle));
		expect(figurePleine(traces(19))).toBe(false);
		expect(figurePleine(traces(20))).toBe(true);
		const report: DrawnObject = {
			kind: 'report',
			cx: 1 / 3,
			cy: 1 / 3,
			ax: 1 / 3,
			ay: 1 / 3,
			bx: 2 / 3,
			by: 2 / 3
		};
		expect(figurePleine(serializeConstructionAnswer(Array(16).fill(report)))).toBe(true);
		expect(
			epures.some((e) => figurePleine(serializeConstructionAnswer(solutionDe(e.source))))
		).toBe(false);
	});

	it('valeurs du bonus de la semaine', () => {
		expect([1, 6, 7, 12, 13, 14, 15, 20].map(valeurEpure)).toEqual([2, 2, 3, 3, 4, 4, 5, 5]);
	});
});
