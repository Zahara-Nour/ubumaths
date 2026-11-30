/**
 * Robot à exécuter (outil n° 104, chantier `docs/wip/outil-robot-executer-progress.md`)
 *
 * Phase 0 validée par David le 2026-11-30 : `executer:` donne le code, l'élève touche la case
 * où le robot s'arrête ; `couleurs:` colore des cases (une lettre dedans) ; le code qui sort
 * ou bute est une erreur d'auteur ; deux messages pour une case fausse.
 */

import { describe, it, expect } from 'vitest';
import { findRobotsToProduce, parseRobotContent } from '#lib/ubumark/parser/robot-parser.ts';
import {
	expectedRobotAnswer,
	readExpectedRobotAnswer,
	robotAnswerVerdict,
	robotExpectedText,
	ROBOT_NE_PASSE_PAS,
	ROBOT_PASSE_SANS_ARRET
} from '#lib/ubumark/utils/robot-answer.ts';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { ROBOT_FAIS_UNE_CROIX } from '#lib/ubumark/generators/robot-typst.ts';

const bloc = (...lignes: string[]) => lignes.join('\n');

/** Départ (1, 1) vers la droite ; avance de 3 → (4, 1) ; pivote à gauche, avance de 2 → (4, 3) */
const EXECUTER = bloc(
	'quadrillage: 6 x 5',
	'codage: avance-pivote',
	'départ: 1, 1, droite',
	'executer: avance de 3, pivote à gauche, avance de 2',
	'interdites: 2, 3'
);

const messages = (source: string) =>
	parseRobotContent(source)
		.errors.map((e) => e.message)
		.join(' ; ');

function attendue(source: string): string {
	const node = parseRobotContent(source);
	if (node.spec === null) throw new Error(messages(source));
	return expectedRobotAnswer(node.spec);
}

describe('parseur : executer:', () => {
	it('lit le code à exécuter, sans case verte', () => {
		const node = parseRobotContent(EXECUTER);
		expect(node.errors).toEqual([]);
		expect(node.spec?.arrivee).toBeNull();
		expect(node.spec?.produire).toBe(false);
		expect(node.spec?.executer).toEqual([
			{ kind: 'avance', pas: 3 },
			{ kind: 'pivote', cote: 'gauche' },
			{ kind: 'avance', pas: 2 }
		]);
	});

	it('« exécuter » avec accent, et en flèches', () => {
		const node = parseRobotContent(bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'exécuter: → → ↑'));
		expect(node.errors).toEqual([]);
		expect(node.spec?.executer).toHaveLength(3);
	});

	it('une question : le bloc est trouvé comme un robot à produire, case: permise', () => {
		expect(findRobotsToProduce(['```robot', EXECUTER, '```'].join('\n'))).toHaveLength(1);
		expect(parseRobotContent(bloc(EXECUTER, 'case: 0')).errors).toEqual([]);
	});

	it('refus : le robot sort du quadrillage', () => {
		expect(messages(bloc('quadrillage: 3 x 3', 'départ: 1, 1', 'executer: → → →'))).toMatch(
			/sort du quadrillage/
		);
	});

	it('refus : le robot bute sur une case grise', () => {
		expect(
			messages(bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'executer: → →', 'interdites: 2, 1'))
		).toMatch(/bute sur une case grise/);
	});

	it('refus : avec produire: ou arrivée:', () => {
		expect(messages(bloc(EXECUTER, 'produire: oui'))).toMatch(/executer: et produire:/);
		expect(messages(bloc(EXECUTER, 'arrivée: 4, 3'))).toMatch(/executer: sans arrivée:/);
	});

	it('refus : code vide, illisible ou trop long', () => {
		expect(messages(bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'executer:'))).toMatch(
			/executer: vide/
		);
		expect(messages(bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'executer: saute'))).toMatch(
			/Instruction inconnue/
		);
		const seize = Array.from({ length: 16 }, (_, k) => (k % 2 ? '←' : '→')).join(' ');
		expect(messages(bloc('quadrillage: 4 x 4', 'départ: 1, 1', `executer: ${seize}`))).toMatch(
			/15 instructions/
		);
	});
});

describe('parseur : couleurs:', () => {
	it('cases colorées, aussi sans executer:', () => {
		const node = parseRobotContent(
			bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'couleurs: rouge 2, 3 ; bleu 4, 4 ; Jaune 1, 2')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.couleurs).toEqual([
			{ col: 2, ligne: 3, couleur: 'rouge' },
			{ col: 4, ligne: 4, couleur: 'bleu' },
			{ col: 1, ligne: 2, couleur: 'jaune' }
		]);
	});

	it('refus : couleur inconnue (le vert est la case d’arrivée), case grise, hors du quadrillage, deux fois', () => {
		const base = ['quadrillage: 4 x 4', 'départ: 1, 1', 'interdites: 3, 3'];
		expect(messages(bloc(...base, 'couleurs: vert 2, 2'))).toMatch(/couleur « vert » inconnue/);
		expect(messages(bloc(...base, 'couleurs: rouge 3, 3'))).toMatch(/case grise/);
		expect(messages(bloc(...base, 'couleurs: rouge 5, 1'))).toMatch(/hors du quadrillage/);
		expect(messages(bloc(...base, 'couleurs: rouge 2, 2 ; bleu 2, 2'))).toMatch(/deux fois/);
		expect(messages(bloc(...base, 'couleurs: rouge'))).toMatch(/couleur colonne, ligne/);
	});
});

describe('réponse attendue et juge', () => {
	it('la réponse attendue dit la case d’arrivée ; relue telle quelle', () => {
		const expected = attendue(EXECUTER);
		const lu = readExpectedRobotAnswer(expected);
		expect(lu?.mode).toBe('executer');
		expect(lu?.scene.arrivee).toEqual({ col: 4, ligne: 3 });
		expect(lu?.solution).toBe('avance de 3, pivote à gauche, avance de 2');
		expect(robotExpectedText(expected)).toBe('colonne 4, ligne 3');
	});

	it('juste : la case où le robot s’arrête', () => {
		expect(robotAnswerVerdict('4,3', attendue(EXECUTER))).toEqual({ juste: true });
		expect(robotAnswerVerdict(' 4 , 3 ', attendue(EXECUTER)).juste).toBe(true);
	});

	it('faux : une case où le robot passe sans s’arrêter', () => {
		expect(robotAnswerVerdict('4,1', attendue(EXECUTER))).toEqual({
			juste: false,
			message: ROBOT_PASSE_SANS_ARRET
		});
		// Le départ aussi : il le quitte
		expect(robotAnswerVerdict('1,1', attendue(EXECUTER)).message).toBe(ROBOT_PASSE_SANS_ARRET);
	});

	it('faux : une case hors du trajet', () => {
		expect(robotAnswerVerdict('6,5', attendue(EXECUTER))).toEqual({
			juste: false,
			message: ROBOT_NE_PASSE_PAS
		});
	});

	it('limite : le code ramène le robot au départ, toucher le départ est juste', () => {
		const retour = attendue(bloc('quadrillage: 4 x 4', 'départ: 2, 2', 'executer: → ↑ ← ↓'));
		expect(robotAnswerVerdict('2,2', retour).juste).toBe(true);
	});

	it('vide ou illisible : faux, sans message', () => {
		expect(robotAnswerVerdict('', attendue(EXECUTER))).toEqual({ juste: false });
		expect(robotAnswerVerdict('avance de 3', attendue(EXECUTER))).toEqual({ juste: false });
	});

	it('un robot à produire garde sa réponse attendue et son juge', () => {
		const produire = bloc('quadrillage: 8 x 5', 'départ: 2, 1', 'arrivée: 6, 4', 'produire: oui');
		const expected = attendue(produire);
		expect(readExpectedRobotAnswer(expected)?.mode).toBe('produire');
		expect(robotAnswerVerdict('→ → → → ↑ ↑ ↑', expected).juste).toBe(true);
		expect(robotExpectedText(expected)).toBe(readExpectedRobotAnswer(expected)?.solution);
		expect(robotExpectedText(expected)).not.toContain('|');
	});
});

describe('PDF', () => {
	const typst = (source: string) =>
		generateTypst(parseMarkdown(['```robot', source, '```'].join('\n')));

	it('le code en texte au-dessus du quadrillage, la consigne dessous, jamais la réponse', () => {
		const source = typst(EXECUTER);
		expect(source).toContain('avance de 3, pivote à gauche, avance de 2');
		expect(source).toContain(ROBOT_FAIS_UNE_CROIX);
		expect(source.indexOf('avance de 3')).toBeLessThan(source.indexOf('#place('));
		expect(source.indexOf(ROBOT_FAIS_UNE_CROIX)).toBeGreaterThan(source.lastIndexOf('#place('));
		expect(source).not.toContain('rgb("#2e7d32")');
	});

	it('cases colorées : leur couleur et leur lettre', () => {
		const source = typst(
			bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'couleurs: rouge 2, 3 ; bleu 4, 4')
		);
		expect(source).toMatch(/\[R\]/);
		// Teinte gardée même sur la case verte d'un corrigé (son bord épais la dit)
		const corrige = typst(
			bloc('quadrillage: 4 x 4', 'départ: 1, 1', 'arrivée: 2, 3', 'couleurs: rouge 2, 3')
		);
		expect(corrige).toContain('rgb("#f4a6a6")');
		expect(corrige).toContain('rgb("#2e7d32")');
		expect(source).toMatch(/\[B\]/);
	});
});
