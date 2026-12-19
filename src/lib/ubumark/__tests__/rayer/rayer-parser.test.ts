/**
 * Bloc ```rayer : parseur, graine posée par le générateur, juge (chantier `comptes-mere-ubu`)
 */

import { describe, it, expect } from 'vitest';
import {
	avecGrainesRayer,
	findGrillesARayer,
	hasGrilleARayer,
	parseRayerContent
} from '#lib/ubumark/parser/rayer-parser.ts';
import {
	calculDeLigne,
	ecrireRayees,
	expectedRayerAnswer,
	lireRayees,
	rayerAnswerVerdict,
	rayerSolutionAnswer,
	readExpectedRayerAnswer
} from '#lib/ubumark/utils/rayer-answer.ts';
import type { Case, RayerSpec } from '#lib/ubumark/types/rayer.ts';
import { createRandomSource } from '#lib/utils/random.ts';

const bloc = (...lignes: string[]) => lignes.join('\n');

const QUESTION = bloc('grille: 4 x 4', 'nombres: relatifs de -9 à 9', 'rayer: oui', 'graine: 7');

function messages(source: string): string {
	return parseRayerContent(source)
		.errors.map((e) => e.message)
		.join(' ; ');
}

/** Les cases rayées d'une grille tirée */
function solution(spec: RayerSpec): Case[] {
	return spec.rayees.flatMap((ligne, l) =>
		ligne.flatMap((r, c) => (r ? [{ ligne: l + 1, col: c + 1 }] : []))
	);
}

describe('parseRayerContent', () => {
	it('question : grille, nombres et cases à rayer tirés de la graine', () => {
		const node = parseRayerContent(QUESTION);
		expect(node.errors).toEqual([]);
		expect(node.spec).toMatchObject({
			colonnes: 4,
			lignes: 4,
			nombres: { kind: 'relatifs', min: -9, max: 9, echelle: 1 },
			rayer: true,
			solution: false
		});
		expect(node.spec?.valeurs).toHaveLength(4);
		expect(node.spec?.totauxLignes).toHaveLength(4);
		expect(node.spec?.totauxColonnes).toHaveLength(4);
		// Même texte, même grille (écran, corrigé et juge voient la même)
		expect(parseRayerContent(QUESTION).spec).toEqual(node.spec);
	});

	it('sans `nombres:` : entiers de 1 à 9 ; sans graine : tirée du texte, toujours la même', () => {
		const source = bloc('grille: 3 x 5');
		const node = parseRayerContent(source);
		expect(node.errors).toEqual([]);
		expect(node.spec).toMatchObject({
			colonnes: 3,
			lignes: 5,
			nombres: { kind: 'entiers', min: 1, max: 9, echelle: 1 },
			rayer: false
		});
		expect(parseRayerContent(source).spec).toEqual(node.spec);
	});

	it('`solution: oui` : la grille déjà rayée, sans case', () => {
		const node = parseRayerContent(bloc('grille: 4 x 3', 'solution: oui'));
		expect(node.errors).toEqual([]);
		expect(node.spec?.solution).toBe(true);
	});

	it('`case:` lue avec `rayer: oui`', () => {
		expect(parseRayerContent(bloc(QUESTION, 'case: 2')).caseIndex).toBe(2);
	});

	it('erreurs d’auteur', () => {
		expect(messages(bloc('nombres: entiers'))).toMatch(/il manque la ligne grille:/);
		expect(messages(bloc('grille: 7 x 3'))).toMatch(/de 3 à 6 colonnes et de 3 à 6 lignes/);
		expect(messages(bloc('grille: 4 x 2'))).toMatch(/de 3 à 6 colonnes/);
		expect(messages(bloc('grille: 4 sur 3'))).toMatch(/colonnes x lignes/);
		expect(messages(bloc('grille: 4 x 3', 'nombres: fractions'))).toMatch(
			/nombres « fractions » inconnus/
		);
		expect(messages(bloc('grille: 4 x 3', 'nombres: entiers de 9 à 1'))).toMatch(/à l’envers/);
		expect(messages(bloc('grille: 4 x 3', 'couleur: rouge'))).toMatch(/clé « couleur » inconnue/);
		expect(messages(bloc('grille: 4 x 3', 'grille: 3 x 3'))).toMatch(
			/« grille » déjà donnée ligne 1/
		);
		expect(messages(bloc('grille: 4 x 3', 'case: 0'))).toMatch(/case: seulement avec rayer: oui/);
		expect(messages(bloc(QUESTION, 'solution: oui'))).toMatch(
			/solution: oui ne va pas avec rayer: oui/
		);
		expect(messages(bloc('grille: 4 x 3', 'rayer: peut-être'))).toMatch(/choisis oui ou non/);
		expect(messages(bloc('grille: 4 x 3', 'graine: abc'))).toMatch(/graine « abc »/);
		expect(parseRayerContent(bloc('grille: 4 x 3', 'nombres: fractions')).spec).toBeNull();
	});

	it('grille trop large pour un téléphone : refusée, avec le nombre de colonnes possible', () => {
		// 6 colonnes de décimaux : totaux jusqu'à 59,4
		expect(messages(bloc('grille: 6 x 3', 'nombres: décimaux', 'rayer: oui'))).toMatch(
			/trop large pour un téléphone : au plus \d colonnes avec des nombres comme 59,4/
		);
		// Grille déjà refusée pour ses bornes : un seul message
		expect(parseRayerContent(bloc('grille: 9 x 3', 'nombres: décimaux')).errors).toHaveLength(1);
	});

	it('grilles qui tiennent : acceptées', () => {
		const accepte = (grille: string, nombres: string) =>
			parseRayerContent(bloc(`grille: ${grille}`, `nombres: ${nombres}`, 'rayer: oui')).errors;
		expect(accepte('6 x 6', 'entiers')).toEqual([]);
		expect(accepte('6 x 6', 'relatifs de -9 à 9')).toEqual([]);
		expect(accepte('4 x 4', 'décimaux')).toEqual([]);
	});
});

describe('findGrillesARayer, avecGrainesRayer', () => {
	const enonce = (corps: string) => `Raye des nombres.\n\n\`\`\`rayer\n${corps}\n\`\`\`\n`;

	it('trouve les blocs à rayer seulement', () => {
		expect(hasGrilleARayer(enonce('grille: 4 x 4\nrayer: oui'))).toBe(true);
		expect(hasGrilleARayer(enonce('grille: 4 x 4'))).toBe(false);
		const cite = `> \`\`\`rayer\n> grille: 4 x 4\n> rayer: oui\n> \`\`\``;
		expect(findGrillesARayer(cite)[0].nested).toBe(true);
	});

	it('pose une graine dans chaque bloc à rayer qui n’en a pas, une seule fois', () => {
		const texte = enonce('grille: 4 x 4\nrayer: oui');
		const avec = avecGrainesRayer(texte, createRandomSource(1));
		expect(avec).toMatch(/```rayer\ngraine: \d+\ngrille: 4 x 4/);
		expect(avecGrainesRayer(avec, createRandomSource(2))).toBe(avec);
		expect(avecGrainesRayer(texte, createRandomSource(3))).not.toBe(avec);
		const affichage = enonce('grille: 4 x 4');
		expect(avecGrainesRayer(affichage, createRandomSource(1))).toBe(affichage);
	});
});

describe('juge de la grille rayée', () => {
	const spec = parseRayerContent(QUESTION).spec!;
	const attendue = expectedRayerAnswer(spec);
	const bonnes = solution(spec);

	it('réponse attendue lisible : les nombres, les totaux et la solution', () => {
		expect(readExpectedRayerAnswer(attendue)).toEqual({
			echelle: 1,
			valeurs: spec.valeurs,
			lignes: spec.totauxLignes,
			colonnes: spec.totauxColonnes,
			rayees: bonnes
		});
		expect(readExpectedRayerAnswer('n’importe quoi')).toBeNull();
		expect(readExpectedRayerAnswer('{"echelle":1}')).toBeNull();
	});

	it('cases rayées en texte, aller-retour', () => {
		expect(lireRayees('2,1 3,4')).toEqual([
			{ ligne: 2, col: 1 },
			{ ligne: 3, col: 4 }
		]);
		expect(lireRayees('')).toEqual([]);
		expect(lireRayees(ecrireRayees(bonnes))).toEqual(bonnes);
		expect(lireRayees('2;1')).toBeNull();
		// Toujours dans l'ordre de lecture, sans doublon
		expect(
			ecrireRayees([
				{ ligne: 3, col: 1 },
				{ ligne: 1, col: 2 }
			])
		).toBe('1,2 3,1');
	});

	it('la solution est juste, dans n’importe quel ordre', () => {
		expect(rayerAnswerVerdict(ecrireRayees(bonnes), attendue)).toMatchObject({ juste: true });
		const desordre = [...bonnes]
			.reverse()
			.map((c) => `${c.ligne},${c.col}`)
			.join(' ');
		expect(rayerAnswerVerdict(desordre, attendue).juste).toBe(true);
		expect(rayerSolutionAnswer(readExpectedRayerAnswer(attendue)!)).toBe(ecrireRayees(bonnes));
	});

	it('jugée sur les totaux : une autre façon de rayer qui tombe juste serait juste', () => {
		// Grille à deux solutions (jamais tirée, mais le juge suit les totaux)
		const deux = JSON.stringify({
			echelle: 1,
			valeurs: [
				[1, 1, 5],
				[1, 1, 5],
				[5, 5, 5]
			],
			lignes: [6, 6, 15],
			colonnes: [6, 6, 15],
			rayees: '1,2 2,1'
		});
		expect(rayerAnswerVerdict('1,2 2,1', deux).juste).toBe(true);
		expect(rayerAnswerVerdict('1,1 2,2', deux).juste).toBe(true);
	});

	it('faux : les lignes et colonnes qui ne tombent pas juste, et le message', () => {
		// Rien de rayé : faux, sans message
		expect(rayerAnswerVerdict('', attendue)).toEqual({
			juste: false,
			lignesFausses: [],
			colonnesFausses: []
		});
		// Une case de trop, rayée dans la 1re ligne et la 1re colonne gardées
		const deTrop = bonnes.some((c) => c.ligne === 1 && c.col === 1)
			? bonnes.filter((c) => !(c.ligne === 1 && c.col === 1))
			: [...bonnes, { ligne: 1, col: 1 }];
		const verdict = rayerAnswerVerdict(ecrireRayees(deTrop), attendue);
		expect(verdict.juste).toBe(false);
		expect(verdict.lignesFausses).toEqual([0]);
		expect(verdict.colonnesFausses).toEqual([0]);
		expect(verdict.message).toBe('La 1re ligne et la 1re colonne ne donnent pas leur total.');
	});

	it('case hors de la grille ou réponse illisible : faux ; attendue illisible : jamais juste', () => {
		expect(rayerAnswerVerdict('9,9', attendue).juste).toBe(false);
		expect(rayerAnswerVerdict('abc', attendue).juste).toBe(false);
		expect(rayerAnswerVerdict(ecrireRayees(bonnes), 'abc').juste).toBe(false);
	});

	it('calcul d’une ligne pour le corrigé : nombres gardés, parenthèses des négatifs', () => {
		const attendu = {
			echelle: 1 as const,
			valeurs: [[-3, 7, 5, 4]],
			lignes: [6],
			colonnes: [-3, 0, 5, 4],
			rayees: [{ ligne: 1, col: 2 }]
		};
		expect(calculDeLigne(attendu, 0)).toBe('−3 + 5 + 4 = 6');
		const negatifs = {
			...attendu,
			valeurs: [[4, -5, 7, -2]],
			lignes: [-3],
			rayees: [{ ligne: 1, col: 3 }]
		};
		expect(calculDeLigne(negatifs, 0)).toBe('4 + (−5) + (−2) = −3');
		const decimaux = {
			echelle: 10 as const,
			valeurs: [[15, 25, 32]],
			lignes: [47],
			colonnes: [15, 0, 32],
			rayees: [{ ligne: 1, col: 2 }]
		};
		expect(calculDeLigne(decimaux, 0)).toBe('1,5 + 3,2 = 4,7');
	});
});
