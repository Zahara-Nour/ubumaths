/**
 * Lot 4 de la bibliothèque : zones coloriées (outil `zone(…)`, n° 120). Décisions
 * de David : rosace (6 pétales), trilobe (3 lobes), Reuleaux (1), ogive (1),
 * entrelacs (les pétales des 4 rosaces, pas les trous) ; couleur par défaut ;
 * toutes les zones à la fin, dans une étape dédiée « On colorie … », après le
 * dernier geste au compas.
 */
import { describe, expect, it } from 'vitest';
import { ConstructionExecutor } from '#lib/constructions-v2/core/executor.ts';
import { sampleZoneContour, type ZoneContour } from '#lib/geometry-core/graph/zone-contour.ts';
import { isArcByAngles, isArcByPoints, isZone } from '#lib/geometry-core/types/elements.ts';
import { LOT_4_CONSTRUCTIONS } from '../classiques-lot4.ts';

// ===== Types =====

interface ZonesPlayed {
	areas: number[];
	/** Consigne affichée au pas qui fait apparaître chaque zone. */
	instructions: (string | null)[];
	/** Un arc créé après la première zone (doit être faux). */
	arcAfterZone: boolean;
}

// ===== Constantes =====

const SQRT3 = Math.sqrt(3);

/**
 * Pétale d'une rosace de rayon r : deux segments circulaires de 60° (corde = r),
 * soit r²(π/3 − √3/2) ; les six pétales font r²(2π − 3√3).
 */
const petal = (r: number): number => r * r * (Math.PI / 3 - SQRT3 / 2);

const CASES: { title: string; count: number; area: number }[] = [
	{ title: 'Rosace à six pétales', count: 6, area: petal(3) },
	// Deux secteurs de 60° de rayon 6 moins le triangle équilatéral commun
	{ title: 'Ogive (arc brisé équilatéral)', count: 1, area: 12 * Math.PI - 9 * SQRT3 },
	// Lobe = disque de rayon AK = 1,8 hors du triangle : secteur de 300°
	{ title: 'Rosace trilobée', count: 3, area: (5 / 6) * Math.PI * 1.8 * 1.8 },
	{ title: 'Triangle de Reuleaux', count: 1, area: ((Math.PI - SQRT3) / 2) * 25 },
	// Quatre rosaces de rayon 1,5, six pétales chacune
	{ title: 'Entrelacs de rosaces hexagonales', count: 24, area: petal(1.5) }
];

// ===== Functions =====

function areaOf(contour: ZoneContour): number {
	const pts = sampleZoneContour(contour, Math.PI / 3600);
	let s = 0;
	for (let i = 0; i < pts.length; i++) {
		const p = pts[i];
		const q = pts[(i + 1) % pts.length];
		s += p.x * q.y - q.x * p.y;
	}
	return Math.abs(s) / 2;
}

/** Joue la construction pas à pas et relève ses zones. */
function playZones(title: string): ZonesPlayed {
	const c = LOT_4_CONSTRUCTIONS.find((x) => x.title === title);
	if (!c) throw new Error(`Construction absente : ${title}`);
	const exec = new ConstructionExecutor();
	exec.load(c.dsl);
	expect(exec.loadError).toBeNull();
	const instructionOf = new Map<string, string | null>();
	let zoneSeen = false;
	let arcAfterZone = false;
	const seen = new Set<string>();
	while (exec.step()) {
		for (const el of exec.figure.getAllElements()) {
			if (seen.has(el.id)) continue;
			seen.add(el.id);
			if (isZone(el)) {
				zoneSeen = true;
				instructionOf.set(el.id, exec.currentInstruction);
			} else if (zoneSeen && (isArcByAngles(el) || isArcByPoints(el))) {
				arcAfterZone = true;
			}
		}
	}
	expect(exec.loadError).toBeNull();
	const zones = exec.figure.getAllElements().filter(isZone);
	const areas = zones.map((z) => {
		expect(z.visible, `${title} : zone visible`).toBe(true);
		const contour = exec.figure.getZoneContour(z.id);
		expect(contour, `${title} : zone définie`).not.toBeNull();
		return contour ? areaOf(contour) : 0;
	});
	return {
		areas,
		instructions: zones.map((z) => instructionOf.get(z.id) ?? null),
		arcAfterZone
	};
}

// ===== Tests =====

describe('Lot 4 : zones coloriées', () => {
	it.each(CASES)('$title : $count zone(s) d’aire attendue', ({ title, count, area }) => {
		const played = playZones(title);
		expect(played.areas).toHaveLength(count);
		for (const a of played.areas) expect(a).toBeCloseTo(area, 3);
	});

	it.each(CASES)('$title : zones à la fin, dans l’étape « On colorie »', ({ title }) => {
		const played = playZones(title);
		expect(played.arcAfterZone).toBe(false);
		for (const text of played.instructions) expect(text ?? '').toMatch(/^\d+\. On colorie /);
		// Une seule étape : la même consigne pour toutes les zones
		expect(new Set(played.instructions).size).toBe(1);
	});

	it.each(CASES)('$title : couleur par défaut, aucun remplissage= dans le script', ({ title }) => {
		const c = LOT_4_CONSTRUCTIONS.find((x) => x.title === title);
		const zoneLines = (c?.dsl ?? '').split('\n').filter((l) => /\bzone\(/.test(l));
		expect(zoneLines.length).toBeGreaterThan(0);
		for (const l of zoneLines) expect(l).not.toMatch(/remplissage|opacite_fond|couleur/);
	});
});
