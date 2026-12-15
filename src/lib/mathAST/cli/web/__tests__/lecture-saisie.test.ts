/**
 * Le registre lit une ligne comme l'Atelier : degrés, `π`, refus de `pi`
 * (chantier `registre-reference`, lot 2, PR 3). Les réponses justes sont tenues
 * par le corpus (`registre-corpus/`) ; ici, les refus et les limites.
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from './console-session';
import { ANGLE_POWER_MESSAGE, PI_IN_LETTERS_MESSAGE, readTypedLine } from '../../core/typed-line';
import { STRAY_DEGREE_MESSAGE } from '../../core/degrees';

// =============================================================================
// Fonctions
// =============================================================================

/** Les lignes enchaînées sur la mémoire des objets (PR C9b) ; la réponse de la dernière. */
function run(...lines: string[]) {
	return consoleSession(...lines.slice(0, -1)).run(lines[lines.length - 1]);
}

// =============================================================================
// Tests
// =============================================================================

describe('readTypedLine', () => {
	it('porte les degrés en unité, en texte comme en LaTeX', () => {
		expect(readTypedLine('cos(60°)')).toEqual({ ok: true, text: 'cos(60[°])' });
		expect(readTypedLine('\\cos(60^{\\circ})')).toEqual({ ok: true, text: '\\cos(60\\unit{°})' });
	});

	it('écrit π tapé comme la constante', () => {
		expect(readTypedLine('5π/6')).toEqual({ ok: true, text: '5\\pi /6' });
	});

	it('relit une ligne déjà lue sans la changer (l’Atelier lit avant le registre)', () => {
		for (const line of ['cos(60[°])', '5\\pi /6', '\\cos(60\\unit{°})']) {
			expect(readTypedLine(line)).toEqual({ ok: true, text: line });
		}
	});

	it('garde une température et les mots qui contiennent « pi »', () => {
		expect(readTypedLine('20 °C')).toEqual({ ok: true, text: '20 °C' });
		expect(readTypedLine('p*i')).toEqual({ ok: true, text: 'p*i' });
	});
});

describe('Le registre refuse comme l’Atelier', () => {
	it('`pi` en lettres', () => {
		const result = run('2pi');
		expect(result.success).toBe(false);
		expect(result.error?.message).toBe(PI_IN_LETTERS_MESSAGE);
	});

	it('`pi` en lettres dans une commande', () => {
		expect(run('.simplify cos(pi/3)').error?.message).toBe(PI_IN_LETTERS_MESSAGE);
	});

	it('un ° qui ne suit rien', () => {
		expect(run('° + 1').error?.message).toBe(STRAY_DEGREE_MESSAGE);
	});

	it('une puissance d’un angle', () => {
		expect(run('60°^2').error?.message).toBe(ANGLE_POWER_MESSAGE);
	});
});

describe('Les commandes et les degrés', () => {
	it('`.simplify` donne la valeur remarquable d’un angle en degrés', () => {
		expect(run('.simplify cos(420°)').answer).toBe('\\dfrac{1}{2}');
	});

	it('`.simplify` garde en degrés un angle hors table', () => {
		expect(run('.simplify cos(20°)x').answer).toBe('\\cos\\left( 20~\\unit{°} \\right) x');
	});

	it('une commande d’écriture montre l’angle tel que tapé', () => {
		expect(run('.latex cos(60°)').output).toContain('°');
	});

	it('`.simplify` descend dans un sin, cos, tan imbriqué', () => {
		expect(run('.simplify sin(cos(60°))').answer).toBe('\\sin\\left( \\dfrac{1}{2} \\right)');
	});

	it('une égalité tapée seule lit la valeur remarquable', () => {
		expect(run('cos(60°)=1/2').output).toBe('true');
	});

	it('`.equiv` lit la valeur remarquable', () => {
		expect(run('.equiv cos(60°) === 1/2').output).toContain('true');
	});

	it('`.help pi` n’est pas un calcul', () => {
		expect(run('.help pi').error?.message).not.toBe(PI_IN_LETTERS_MESSAGE);
	});

	it('`.convert °` : le ° est l’unité cible, pas un angle', () => {
		expect(run('1[rad]', '.convert °').success).toBe(true);
	});
});
