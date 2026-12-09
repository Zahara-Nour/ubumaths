/**
 * Les paramètres de la loi au curseur (chantier lois-post-bac, PR L1h ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6h, validée le 2026-12-07) :
 * `.normale Y m s` puis le curseur de `m` → le DESSIN de la ligne suit (Q-H-1),
 * la ligne tapée garde sa réponse ; la loi retenue est celle du moment (Q-H-2) ;
 * une approximation ne suit pas (Q-H-3). Le cadre s'élargit pendant le glissé
 * et ne rétrécit qu'au relâchement ; une loi lourde attend le relâchement.
 *
 * Valeurs de référence : Φ(1) = 0,8413447 ; Φ(0,5) = 0,6914625.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { CalcDesk } from '../desk.svelte';
import { LawFollower } from '../law-follow';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { followLaw, runInput, type FollowedLaw } from '#lib/conduite/line.ts';
import { lawChartFor } from '#lib/mathAST/cli/core/law-commands.ts';
import { keptHandleValues, type LawHandles } from '#lib/ubumark/utils/law-handles.ts';
import type { LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { type CalcSession } from '../calcul';
import { pouchOf } from '../pouch';
import { isValue } from '../types';

function session(...lines: string[]): CalcSession {
	const made: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	for (const line of lines) runInput(made, line);
	return made;
}

/** Glisser le curseur de `name` jusqu'à `value`, puis le relâcher */
function slide(made: CalcSession, name: string, value: number): void {
	const moved = made.atelier.slideTo(name, value);
	expect(moved.ok).toBe(true);
	made.atelier.endGesture();
}

function followed(made: CalcSession, line: string): Extract<FollowedLaw, { ok: true }> {
	const law = followLaw(made, line);
	if (law === null || !law.ok) throw new Error(`pas suivie : ${JSON.stringify(law)}`);
	return law;
}

describe('la ligne de loi refaite avec les valeurs du moment (followLaw)', () => {
	const LINE = '.normale Y m s P(Y ⩽ 6)';

	it('m glissé de 5 à 4 : la loi, sa probabilité, la phrase « Avec … »', () => {
		const made = session('m = 5', 's = 2', LINE);
		slide(made, 'm', 4);
		const law = followed(made, LINE);
		expect(law.head).toBe('Y ~ N(4 ; 4)');
		expect(law.sentence).toBe('Y suit N(4 ; 4)');
		expect(law.text).toBe('Avec m = 4, s = 2 : Y suit N(4 ; 4)');
		expect(law.cited).toEqual(['m', 's']);
		expect(law.chart.indicators).toContain('P(Y ⩽ 6) ≈ 0,841');
	});

	it('une valeur négative s’écrit avec le vrai signe moins, comme la loi', () => {
		const made = session('m = 5', 's = 2', LINE);
		slide(made, 'm', -5);
		expect(followed(made, LINE).text).toBe('Avec m = −5, s = 2 : Y suit N(−5 ; 4)');
	});

	it('ne change rien : la loi retenue reste celle de la ligne tapée', () => {
		const made = session('m = 5', 's = 2', LINE);
		slide(made, 'm', 4);
		followed(made, LINE);
		expect(made.atelier.lawOf('Y')).toBe('Y ~ N(5 ; 4)');
	});

	it('une loi aux nombres écrits ne suit rien', () => {
		const made = session('m = 5', '.normale Y 10 4');
		expect(followLaw(made, '.normale Y 10 4')).toBeNull();
	});

	it('une approximation ne suit pas (Q-H-3)', () => {
		const made = session('t = 10', '.binomiale X t 0,4', '.approcher X par N');
		expect(followLaw(made, '.approcher X par N')).toBeNull();
	});

	it('une valeur interdite : le refus de la ligne tapée, puis la loi revient', () => {
		const made = session('m = 5', 's = 2', LINE);
		slide(made, 's', 0);
		expect(followLaw(made, LINE)).toEqual({
			ok: false,
			message: 'σ est un nombre strictement positif',
			cited: ['m', 's']
		});
		slide(made, 's', 3);
		expect(followed(made, LINE).head).toBe('Y ~ N(5 ; 9)');
	});

	it('une valeur calculée suit la valeur qu’elle cite (s = 2a)', () => {
		const made = session('a = 2', 's = 2a', '.normale Y 0 s');
		slide(made, 'a', 3);
		const law = followed(made, '.normale Y 0 s');
		expect(law.head).toBe('Y ~ N(0 ; 36)');
		expect(law.text).toBe('Avec s = 6 : Y suit N(0 ; 36)');
	});

	it('loi discrète : t glissé de 10 à 12 redessine 13 bâtons ; 10,3 est refusé', () => {
		const made = session('t = 10', '.binomiale X t 0,5');
		made.atelier.setSlider('t', { max: 20 });
		slide(made, 't', 12);
		const law = followed(made, '.binomiale X t 0,5');
		expect(law.chart.chart?.bars).toHaveLength(13);
		slide(made, 't', 10.3);
		expect(followLaw(made, '.binomiale X t 0,5')).toMatchObject({
			ok: false,
			message: 'B(n ; p) : n est un entier de 1 à 1 000 000'
		});
	});
});

describe('l’historique (Q-H-1, Q-H-2)', () => {
	function desk(...lines: string[]): CalcDesk {
		const made = new CalcDesk(new Atelier());
		for (const line of lines) made.submit(line);
		return made;
	}

	it('la ligne tapée garde sa réponse, son dessin suit', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s P(Y ⩽ 6)');
		const line = made.entries.at(-1)!;
		made.atelier.slideTo('m', 4);
		made.atelier.endGesture();
		expect(made.entries.at(-1)!.text).toBe('Y suit N(5 ; 4)');
		expect(made.followedLaw(line)).toMatchObject({
			ok: true,
			text: 'Avec m = 4, s = 2 : Y suit N(4 ; 4)'
		});
	});

	it('P(Y ⩽ 6) tapé après le glissé lit la loi du moment (Q-H-2)', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s');
		made.atelier.slideTo('m', 4);
		made.atelier.endGesture();
		expect(made.currentLawOf('Y')).toBe('Y ~ N(4 ; 4)');
		made.submit('P(Y ⩽ 6)');
		expect(made.entries.at(-1)!.text).toBe('P(Y ⩽ 6) ≈ 0,841');
		expect(made.atelier.lawOf('Y')).toBe('Y ~ N(4 ; 4)');
	});

	it('une loi retapée aux nombres écrits ne suit plus le curseur', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s', '.normale Y 0 1');
		made.atelier.slideTo('m', 3);
		made.atelier.endGesture();
		made.submit('P(Y ⩽ 1)');
		expect(made.entries.at(-1)!.text).toBe('P(Y ⩽ 1) ≈ 0,841');
	});

	it('une valeur interdite laisse la dernière loi permise', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s');
		made.atelier.slideTo('s', 0);
		made.atelier.endGesture();
		made.submit('P(Y ⩽ 6)');
		expect(made.entries.at(-1)!.text).toBe('P(Y ⩽ 6) ≈ 0,691');
	});

	it('une ligne sans loi ne suit rien', () => {
		const made = desk('m = 5', 'm + 1');
		expect(made.followedLaw(made.entries.at(-1)!)).toBeNull();
	});

	it('la même loi retapée aux nombres écrits ne suit plus le curseur (même tête)', () => {
		// m = 5, s = 2 : `.normale Y 5 2` pose la même tête que `.normale Y m s`
		const made = desk('m = 5', 's = 2', '.normale Y m s', '.normale Y 5 2');
		made.atelier.slideTo('m', 3);
		made.atelier.endGesture();
		expect(made.currentLawOf('Y')).toBe('Y ~ N(5 ; 4)');
		made.submit('P(Y ⩽ 5)');
		expect(made.entries.at(-1)!.text).toBe('P(Y ⩽ 5) ≈ 0,500');
	});

	it('la loi du moment : refaite une fois par état de l’atelier', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s');
		made.atelier.slideTo('m', 4);
		expect(made.currentLawOf('Y')).toBe('Y ~ N(4 ; 4)');
		expect(made.currentLawOf('Y')).toBe('Y ~ N(4 ; 4)');
		made.atelier.slideTo('m', 3);
		expect(made.currentLawOf('Y')).toBe('Y ~ N(3 ; 4)');
		made.atelier.endGesture();
	});

	it('l’historique vidé : plus aucune loi suivie', () => {
		const made = desk('m = 5', 's = 2', '.normale Y m s');
		made.clear();
		made.atelier.slideTo('m', 3);
		made.atelier.endGesture();
		made.submit('P(Y ⩽ 5)');
		expect(made.entries.at(-1)!.text).toBe('P(Y ⩽ 5) ≈ 0,500');
	});
});

describe('le curseur d’office (décision de David du 2026-12-07)', () => {
	function shown(made: CalcDesk, name: string): boolean {
		const object = made.atelier.get(name);
		return object !== undefined && isValue(object) && pouchOf(object).sliderShown === true;
	}

	it('une ligne de loi qui cite des valeurs montre leurs curseurs', () => {
		const made = new CalcDesk(new Atelier());
		for (const line of ['m = 5', 's = 2']) made.submit(line);
		expect(shown(made, 'm')).toBe(false);
		made.submit('.normale Y m s');
		expect(shown(made, 'm')).toBe(true);
		expect(shown(made, 's')).toBe(true);
	});

	it('dans l’étape de la ligne : Annuler les retire avec elle', () => {
		const made = new CalcDesk(new Atelier());
		for (const line of ['m = 5', 's = 2', '.normale Y m s']) made.submit(line);
		made.undo();
		expect(shown(made, 'm')).toBe(false);
		expect(shown(made, 's')).toBe(false);
	});

	it('une ligne refusée, une loi aux nombres écrits : aucun curseur', () => {
		const made = new CalcDesk(new Atelier());
		for (const line of ['m = 5', 's = 0', '.normale Y m s', '.normale Z 5 2']) {
			made.submit(line);
		}
		expect(shown(made, 'm')).toBe(false);
		expect(shown(made, 's')).toBe(false);
	});
});

describe('un point glissé compte comme un curseur glissé (décision de David du 2026-12-07)', () => {
	it('sliding vrai pendant le glissé du point, faux au relâchement', () => {
		const made = new CalcDesk(new Atelier());
		made.submit('A = (1 ; 2)');
		expect(made.atelier.get('A')?.kind).toBe('point');
		expect(made.atelier.sliding).toBe(false);
		expect(made.atelier.dragPoint('A', 3, 2).ok).toBe(true);
		expect(made.atelier.sliding).toBe(true);
		made.atelier.endGesture();
		expect(made.atelier.sliding).toBe(false);
	});
});

describe('le cadre du dessin (LawFollower)', () => {
	const LINE = '.normale Y m 2';

	function density(law: FollowedLaw | null): { xMin: number; xMax: number } {
		if (law === null || !law.ok || law.chart.densityChart === undefined) {
			throw new Error('pas de courbe');
		}
		return { xMin: law.chart.densityChart.xMin, xMax: law.chart.densityChart.xMax };
	}

	it('s’élargit pendant le glissé, rétrécit au relâchement', () => {
		const made = session('m = 5', LINE);
		const follower = new LawFollower();
		let revision = 0;
		const follow = (sliding: boolean) =>
			follower.follow(1, LINE, made, { revision: ++revision, sliding });
		// N(5 ; 4) : de 5 − 8 à 5 + 8
		expect(density(follow(false))).toEqual({ xMin: -3, xMax: 13 });
		made.atelier.slideTo('m', 2);
		expect(made.atelier.sliding).toBe(true);
		expect(density(follow(true))).toEqual({ xMin: -6, xMax: 13 });
		made.atelier.slideTo('m', 4);
		expect(density(follow(true))).toEqual({ xMin: -6, xMax: 13 });
		made.atelier.endGesture();
		expect(made.atelier.sliding).toBe(false);
		expect(density(follow(false))).toEqual({ xMin: -4, xMax: 12 });
	});

	it('bâtons : le haut de l’axe ne descend pas pendant le glissé', () => {
		const made = session('q = 0,1', '.binomiale X 10 q');
		const follower = new LawFollower();
		const at = (revision: number, sliding: boolean) => {
			const law = follower.follow(1, '.binomiale X 10 q', made, { revision, sliding });
			return law?.ok === true ? law.chart.chart?.yMax : undefined;
		};
		const start = at(1, false);
		made.atelier.slideTo('q', 0.5);
		const during = at(2, true);
		made.atelier.endGesture();
		const after = at(3, false);
		expect(start).toBeDefined();
		expect(during).toBe(start);
		expect(after).toBeLessThan(start!);
	});

	it('une loi lourde attend le relâchement', () => {
		const made = session('m = 5', LINE);
		let clock = 0;
		// Chaque lecture de l'horloge avance de 100 ms : chaque calcul est « lourd »
		const follower = new LawFollower(() => (clock += 100));
		const first = follower.follow(1, LINE, made, { revision: 1, sliding: false });
		made.atelier.slideTo('m', 2);
		expect(follower.follow(1, LINE, made, { revision: 2, sliding: true })).toBe(first);
		made.atelier.endGesture();
		expect(follower.follow(1, LINE, made, { revision: 3, sliding: false })).toMatchObject({
			ok: true,
			head: 'Y ~ N(2 ; 4)'
		});
	});

	it('une valeur supprimée : le dessin reste sur sa dernière loi', () => {
		const made = session('m = 5', LINE);
		const follower = new LawFollower();
		const before = follower.follow(1, LINE, made, { revision: 1, sliding: false });
		made.atelier.remove('m');
		expect(follower.follow(1, LINE, made, { revision: 2, sliding: false })).toBe(before);
	});

	it('le cadre imposé ne change pas la hauteur d’une loi uniforme', () => {
		const chart = lawChartFor(['X ~ U([0 ; 2])', 'diagramme: oui'], {
			xMin: -1,
			xMax: 4,
			yMax: 1
		});
		const curve = (chart as LawScene).densityChart!;
		expect(curve.xMin).toBe(-1);
		expect(curve.xMax).toBe(4);
		expect(Math.max(...curve.points.map((point) => point.y))).toBe(0.5);
	});
});

describe('les poignées gardent leur place (keptHandleValues)', () => {
	const handles: LawHandles = {
		head: 'Y ~ N(0 ; 1)',
		variable: 'Y',
		event: { kind: 'between', lowOp: '⩽', highOp: '⩽' },
		start: [1, 2],
		movable: [true, true],
		stops: { kind: 'grid', step: 0.01, min: -4, max: 4, magnet: 0.032 }
	};

	it('dans le dessin : gardées', () => {
		expect(keptHandleValues(handles, [1.25, 2])).toEqual([1.25, 2]);
	});

	it('hors du dessin : celle de l’événement écrit', () => {
		expect(keptHandleValues(handles, [-9, 2])).toEqual([1, 2]);
	});
});
