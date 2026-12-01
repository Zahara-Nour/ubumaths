/**
 * L'affichage rangé dans la pochette (ADR 0049, étape A5) se comporte comme
 * l'affichage rangé sur l'objet : mêmes fichiers enregistrés, geste après geste.
 *
 * ⚠️ Ce test ne lit QUE `serialize()`, dont le format n'a pas changé : les
 * valeurs attendues ont été relevées sur le code d'avant A5 (`origin/main`,
 * 54df581643), puis rejouées telles quelles sur la pochette.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';

/** Ce qui se range de l'objet `name`, sans son nom ni son genre. */
function stored(atelier: Atelier, name: string): string {
	const found = atelier.serialize().objects.find((o) => o.name === name);
	if (found === undefined) return 'absent';
	const { name: _name, kind: _kind, ...rest } = found;
	return JSON.stringify(rest);
}

function triangle(atelier: Atelier): void {
	atelier.create({ kind: 'point', name: 'A', definition: '(0 ; 0)' }, 'text');
	atelier.create({ kind: 'point', name: 'M', definition: '(3 ; 4)' }, 'text');
}

describe('le curseur d’une valeur', () => {
	it('réglé, il survit à une nouvelle valeur et s’élargit pour la contenir', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'a', definition: '3' }, 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(`"{"definition":"3"}"`);
		atelier.setSlider('a', { min: 0, max: 5, step: 1 });
		atelier.setSliderShown('a', true);
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(
			`"{"definition":"3","slider":{"min":0,"max":5,"step":1},"sliderShown":true}"`
		);
		atelier.update('a', '25', 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(
			`"{"definition":"25","slider":{"min":0,"max":25,"step":1},"sliderShown":true}"`
		);
		atelier.update('a', '-40', 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(
			`"{"definition":"-40","slider":{"min":-40,"max":25,"step":1},"sliderShown":true}"`
		);
	});

	it('une valeur neuve hors des bornes naît avec un curseur élargi', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'a', definition: '25' }, 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(
			`"{"definition":"25","slider":{"min":-10,"max":25,"step":0.1}}"`
		);
	});

	it('redéfinie en mesure, la valeur le perd ; redevenue nombre, elle en a un neuf', () => {
		const atelier = new Atelier();
		triangle(atelier);
		atelier.create({ kind: 'value', name: 'a', definition: '3' }, 'text');
		atelier.setSlider('a', { min: 0, max: 5, step: 1 });
		atelier.setSliderShown('a', true);
		atelier.update('a', 'AM', 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(`"{"definition":"AM"}"`);
		expect(atelier.setSlider('a', { max: 8 })).toMatchInlineSnapshot(`
			{
			  "message": "« a » n'a pas de curseur.",
			  "ok": false,
			}
		`);
		atelier.update('a', '4', 'text');
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(`"{"definition":"4"}"`);
	});

	it('devenue mesure SANS être récrite (ses points arrivent), puis redevenue libre', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 's', definition: 'AM' }, 'text');
		atelier.setSlider('s', { min: 0, max: 5, step: 1 });
		atelier.setSliderShown('s', true);
		expect(stored(atelier, 's')).toMatchInlineSnapshot(
			`"{"definition":"AM","slider":{"min":0,"max":5,"step":1},"sliderShown":true}"`
		);
		triangle(atelier);
		expect(stored(atelier, 's')).toMatchInlineSnapshot(`"{"definition":"AM","sliderShown":true}"`);
		expect(atelier.setSliderShown('s', false)).toMatchInlineSnapshot(`
			{
			  "message": "« s » n'a pas de curseur.",
			  "ok": false,
			}
		`);
		atelier.remove('M');
		expect(stored(atelier, 's')).toMatchInlineSnapshot(`"{"definition":"AM","sliderShown":true}"`);
		expect(atelier.setSlider('s', { max: 8 })).toMatchInlineSnapshot(`
			{
			  "ok": true,
			}
		`);
		expect(stored(atelier, 's')).toMatchInlineSnapshot(
			`"{"definition":"AM","slider":{"min":-10,"max":8,"step":0.1},"sliderShown":true}"`
		);
	});

	it('une grandeur à unité n’en a pas, avant comme après une nouvelle définition', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'd', definition: '12[km]' }, 'text');
		expect(atelier.setSlider('d', { max: 8 })).toMatchInlineSnapshot(`
			{
			  "message": "« d » est une grandeur en km : un curseur n’aurait pas de sens ici.",
			  "ok": false,
			}
		`);
		atelier.update('d', '7', 'text');
		expect(atelier.setSlider('d', { max: 8 })).toMatchInlineSnapshot(`
			{
			  "ok": true,
			}
		`);
		expect(stored(atelier, 'd')).toMatchInlineSnapshot(
			`"{"definition":"7","slider":{"min":-10,"max":8,"step":0.1}}"`
		);
		atelier.update('d', '7[km]', 'text');
		expect(stored(atelier, 'd')).toMatchInlineSnapshot(`"{"definition":"7[km]"}"`);
	});

	it('Annuler rend le curseur d’avant', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'value', name: 'a', definition: '3' }, 'text');
		atelier.setSlider('a', { min: 0, max: 5, step: 1 });
		atelier.update('a', '25', 'text');
		atelier.undo();
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(
			`"{"definition":"3","slider":{"min":0,"max":5,"step":1}}"`
		);
		atelier.undo();
		expect(stored(atelier, 'a')).toMatchInlineSnapshot(`"{"definition":"3"}"`);
	});
});

describe('le tracé et les réglages', () => {
	it('survivent à une nouvelle définition, à un renommage, à Annuler', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2' }, 'text');
		atelier.setPlotted('f', true);
		atelier.setDisplay('f', { lineStyle: 'dashed', tangentAt: 1 });
		atelier.setInFigure('f', true);
		const before = stored(atelier, 'f');
		expect(before).toMatchInlineSnapshot(
			`"{"definition":"x^2","plotted":true,"inFigure":true,"display":{"color":"curve-1","lineStyle":"dashed","tangentAt":1}}"`
		);
		atelier.update('f', 'x^3', 'text');
		expect(stored(atelier, 'f')).toMatchInlineSnapshot(
			`"{"definition":"x^3","plotted":true,"inFigure":true,"display":{"color":"curve-1","lineStyle":"dashed","tangentAt":1}}"`
		);
		atelier.rename('f', 'g');
		expect(stored(atelier, 'g')).toMatchInlineSnapshot(
			`"{"definition":"x^3","plotted":true,"inFigure":true,"display":{"color":"curve-1","lineStyle":"dashed","tangentAt":1}}"`
		);
		atelier.setPlotted('g', false);
		expect(stored(atelier, 'g')).toMatchInlineSnapshot(
			`"{"definition":"x^3","inFigure":true,"display":{"color":"curve-1","lineStyle":"dashed","tangentAt":1}}"`
		);
		atelier.undo();
		atelier.undo();
		atelier.undo();
		expect(stored(atelier, 'f')).toBe(before);
	});

	it('une liste tracée avec une autre garde son choix quand ses nombres changent', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'list', name: 'L', definition: '1 ; 2 ; 3' }, 'text');
		atelier.create({ kind: 'list', name: 'N', definition: '4 ; 5 ; 6' }, 'text');
		atelier.create({ kind: 'list', name: 'P', definition: '7 ; 8 ; 9' }, 'text');
		atelier.setPlotted('L', true, 'P');
		expect(stored(atelier, 'L')).toMatchInlineSnapshot(
			`"{"definition":"1 ; 2 ; 3","plotted":true,"column":"A"}"`
		);
		atelier.update('L', '1 ; 2 ; 4', 'text');
		expect(stored(atelier, 'L')).toMatchInlineSnapshot(
			`"{"definition":"1 ; 2 ; 4","plotted":true,"column":"A"}"`
		);
		const relu = new Atelier();
		relu.restore(atelier.serialize());
		expect(stored(relu, 'L')).toBe(stored(atelier, 'L'));
	});

	it('se relisent à l’identique', () => {
		const atelier = new Atelier();
		triangle(atelier);
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2' }, 'text');
		atelier.create({ kind: 'value', name: 'a', definition: '3' }, 'text');
		atelier.create({ kind: 'sequence', name: 'u', definition: '2n + 1' }, 'text');
		atelier.setPlotted('f', true);
		atelier.setPlotted('u', true);
		atelier.setSlider('a', { min: 0, max: 5, step: 1 });
		atelier.setSliderShown('a', true);
		atelier.setFigureDisplay('A', { color: 'curve-3' });
		const relu = new Atelier();
		relu.restore(atelier.serialize());
		expect(relu.serialize()).toEqual(atelier.serialize());
		expect(JSON.stringify(atelier.serialize().objects)).toMatchInlineSnapshot(
			`"[{"name":"A","kind":"point","definition":"(0 ; 0)","figureDisplay":{"color":"curve-3","size":"medium","showLabel":true}},{"name":"M","kind":"point","definition":"(3 ; 4)"},{"name":"f","kind":"function","definition":"x^2","plotted":true,"display":{"color":"curve-1","lineStyle":"solid"}},{"name":"a","kind":"value","definition":"3","slider":{"min":0,"max":5,"step":1},"sliderShown":true},{"name":"u","kind":"sequence","definition":"2n + 1","plotted":true,"sequenceDisplay":{"color":"curve-2","lineStyle":"solid","lineWidth":2,"representation":"ranks","cobwebSteps":10},"mode":"explicit"}]"`
		);
	});
});
