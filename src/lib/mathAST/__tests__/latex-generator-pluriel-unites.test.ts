/**
 * Pluriel des unités écrites en toutes lettres à l'affichage (outil 110, David, 2026-12-01).
 *
 * - « s » aux noms écrits en entier dès 2 (semaine, an ; jour, heure, minute, seconde
 *   écrits en entier par l'auteur), jamais aux symboles (j, h, min, s) ; « mois » invariable ;
 * - 1 et 1,5 au singulier, 2 et 2,5 au pluriel, −3 au pluriel ;
 * - valeur qui n'est pas un nombre (`x[an]`) : l'écriture de l'auteur, telle quelle ;
 * - pluriel écrit par l'auteur devant 1 : remis au singulier ;
 * - l'écriture affichée se relit (même grandeur).
 */
import { describe, expect, it } from 'vitest';
import { parseCustom, parseLatex, toLatex } from '#lib/mathAST/index.ts';
import { longDurationKeys } from '#lib/questions/units/composite-duration.ts';

describe('pluriel des unités écrites en toutes lettres', () => {
	it.each([
		['6[semaine]', '6~\\unit{semaines}'],
		['3[an]', '3~\\unit{ans}'],
		['2[jour]', '2~\\unit{jours}'],
		['4[heure]', '4~\\unit{heures}'],
		['10[minute]', '10~\\unit{minutes}'],
		['30[seconde]', '30~\\unit{secondes}'],
		['2.5[an]', '2.5~\\unit{ans}'],
		['{6[semaine]}{3[j]}', '6~\\unit{semaines}~3~\\unit{j}'],
		['{3[an]}{5[mois]}', '3~\\unit{ans}~5~\\unit{mois}']
	])('%s → %s', (source, latex) => {
		expect(toLatex(parseCustom(source))).toBe(latex);
	});

	it.each([
		['1[semaine]', '1~\\unit{semaine}'],
		['1[an]', '1~\\unit{an}'],
		['1.5[an]', '1.5~\\unit{an}'],
		['1[semaines]', '1~\\unit{semaine}'],
		['1[ans]', '1~\\unit{an}'],
		['5[mois]', '5~\\unit{mois}'],
		['3[j]', '3~\\unit{j}'],
		['2[h]', '2~\\unit{h}'],
		['15[min]', '15~\\unit{min}'],
		['20[s]', '20~\\unit{s}'],
		['x[an]', 'x~\\unit{an}'],
		['3[km]', '3~\\unit{km}']
	])('%s → %s (inchangé ou singulier)', (source, latex) => {
		expect(toLatex(parseCustom(source))).toBe(latex);
	});

	it.each([
		['-3[an]', '-3~\\unit{ans}'],
		['+3[an]', '+3~\\unit{ans}']
	])('signe : %s → %s', (source, latex) => {
		expect(toLatex(parseCustom(source))).toBe(latex);
	});

	it('pluriel accordé : les touches des unités longues restent proposées', () => {
		expect(longDurationKeys(toLatex(parseCustom('{6[semaine]}{3[j]}')))).toEqual(['j', 'semaine']);
		expect(longDurationKeys(toLatex(parseCustom('3[an]')))).toEqual(['mois', 'an']);
	});

	it.each(['6[semaine]', '10[minute]', '30[seconde]', '{3[an]}{5[mois]}'])(
		"l'écriture affichée de %s se relit",
		(source) => {
			const latex = toLatex(parseCustom(source));
			expect(toLatex(parseLatex(latex))).toBe(latex);
		}
	);
});
