/**
 * Diagramme semi-circulaire : ```circulaire avec `forme: demi-disque`
 * (outil 88, chantier outil-demi-circulaire, phase 0 validée le 2026-11-30 ; 5-111, 5-113).
 *
 * Demi-disque, diamètre en bas, secteurs de gauche à droite par-dessus ; chaque
 * secteur fait sa part de 180°.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { generateStatChartTypst } from '../../generators/stat-chart-typst';
import { buildStatChartScene, type PieScene } from '../../utils/stat-chart-scene';

// =============================================================================
// Helpers
// =============================================================================

const TRANSPORT = 'Bus = 14\nVélo = 6\nMarche = 10';
const HALF = `forme: demi-disque\n${TRANSPORT}`;

function pie(source: string): PieScene {
	const node = parseStatChartContent('circulaire', source);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return buildStatChartScene(node.spec) as PieScene;
}

const sweep = (s: { startAngle: number; endAngle: number }) => s.endAngle - s.startAngle;

// =============================================================================
// Tests
// =============================================================================

describe('forme: demi-disque — lecture', () => {
	it('lit forme: demi-disque, sans tenir compte de la casse', () => {
		expect(parseStatChartContent('circulaire', HALF).spec?.pieShape).toBe('demi-disque');
		expect(
			parseStatChartContent('circulaire', `forme: Demi-Disque\n${TRANSPORT}`).spec?.pieShape
		).toBe('demi-disque');
	});

	it('sans forme:, ou forme: disque, le disque entier ne change pas', () => {
		// Même nombre de lignes avant les données : les numéros de ligne se comparent
		const plain = parseStatChartContent('circulaire', `titre: T\n${TRANSPORT}`).spec;
		const disk = parseStatChartContent('circulaire', `forme: disque\n${TRANSPORT}`).spec;

		expect(plain?.pieShape).toBeUndefined();
		expect({ ...disk, title: 'T' }).toEqual(plain);
	});

	it('sans forme: : pas de clé pieShape', () => {
		const plain = parseStatChartContent('circulaire', TRANSPORT).spec;

		expect(plain && 'pieShape' in plain).toBe(false);
	});

	it('forme inconnue : refusée, avec les formes permises', () => {
		const { errors, spec } = parseStatChartContent('circulaire', `forme: triangle\n${TRANSPORT}`);

		expect(spec).toBeNull();
		expect(errors[0].message).toMatch(/triangle/);
		expect(errors[0].message).toMatch(/demi-disque/);
	});

	it('forme: sur un autre bloc : refusée', () => {
		const { errors } = parseStatChartContent('barres', `forme: demi-disque\n${TRANSPORT}`);

		expect(errors[0].message).toMatch(/circulaire/);
	});
});

describe('forme: demi-disque — scène', () => {
	it('chaque secteur fait sa part de 180°, dans l’ordre écrit', () => {
		const scene = pie(HALF);

		expect(scene.sectors.map((s) => s.label)).toEqual(['Bus', 'Vélo', 'Marche']);
		// 14 / 30 × 180 = 84 ; 6 / 30 × 180 = 36 ; 10 / 30 × 180 = 60
		expect(scene.sectors.map(sweep).map((a) => Math.round(a * 1e9) / 1e9)).toEqual([84, 36, 60]);
		scene.sectors.slice(1).forEach((s, i) => expect(s.startAngle).toBe(scene.sectors[i].endAngle));
	});

	it('de gauche à droite par le haut, diamètre en bas', () => {
		const scene = pie(HALF);
		const first = scene.sectors[0].polygon;
		const last = scene.sectors.at(-1)!.polygon;

		// Centre, puis l'arc : il part de la gauche…
		expect(first[0]).toEqual({ x: 0, y: 0 });
		expect(first[1].x).toBeCloseTo(-1, 9);
		expect(first[1].y).toBeCloseTo(0, 9);
		// … et finit à droite
		expect(last.at(-1)!.x).toBeCloseTo(1, 9);
		expect(last.at(-1)!.y).toBeCloseTo(0, 9);
		// Rien sous le diamètre
		for (const sector of scene.sectors) {
			for (const p of sector.polygon) expect(p.y).toBeGreaterThan(-1e-9);
		}
	});

	it('un seul secteur : tout le demi-disque, avec son diamètre', () => {
		const scene = pie('forme: demi-disque\nTout = 5\nRien = 0');

		expect(scene.sectors).toHaveLength(1);
		expect(sweep(scene.sectors[0])).toBeCloseTo(180, 9);
		expect(scene.sectors[0].polygon[0]).toEqual({ x: 0, y: 0 });
	});

	it('pourcentages : acceptés comme pour le disque', () => {
		const scene = pie('forme: demi-disque\nA = 25 %\nB = 75 %');

		expect(scene.sectors.map(sweep).map((a) => Math.round(a))).toEqual([45, 135]);
	});

	it('légende en angles : la part de 180°', () => {
		const scene = pie(`étiquettes: angles\n${HALF}`);

		expect(scene.legend.map((l) => l.text)).toEqual(['Bus — 84°', 'Vélo — 36°', 'Marche — 60°']);
	});

	it('pourcentages de la légende : inchangés (la part reste la même)', () => {
		expect(pie(HALF).legend[0].text).toBe('Bus — 46,7 %');
	});

	it('nom accessible : diagramme semi-circulaire', () => {
		const scene = pie(HALF);

		expect(scene.accessibleTitle).toBe('Diagramme semi-circulaire');
		expect(scene.description).toMatch(/^Diagramme semi-circulaire/);
	});

	it('moins haut que large', () => {
		const scene = pie(HALF);

		expect(scene.pixelSize.height).toBeLessThan(scene.pixelSize.width);
	});

	it('repères des petits secteurs : jamais sous le diamètre, jamais l’un sur l’autre', () => {
		// Petits secteurs aux deux bouts : leurs repères sortent du demi-disque
		const scene = pie('forme: demi-disque\nA = 1\nB = 1\nC = 1\nD = 60\nE = 1\nF = 1\nG = 1');
		const markers = scene.sectors.map((s) => s.markerPosition);

		for (const m of markers) expect(m.y).toBeGreaterThan(-1e-9);
		for (let i = 0; i < markers.length; i++) {
			for (let j = i + 1; j < markers.length; j++) {
				const d = Math.hypot(markers[i].x - markers[j].x, markers[i].y - markers[j].y);
				expect(d).toBeGreaterThan(0.2);
			}
		}
	});
});

describe('forme: demi-disque — PDF', () => {
	it('mêmes secteurs que la scène, sans rien sous le diamètre', () => {
		const typst = generateStatChartTypst(parseStatChartContent('circulaire', HALF), {});

		expect(typst.split('// secteur').length - 1).toBe(3);
		// Toutes les ordonnées des secteurs sont ≥ 0 (pas de « , -0,5) »)
		const sectorLines = typst.split('\n').filter((l) => l.includes('close: true'));
		for (const line of sectorLines) expect(line).not.toMatch(/, -\d/);
	});
});
