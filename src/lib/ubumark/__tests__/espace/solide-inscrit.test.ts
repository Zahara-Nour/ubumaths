/**
 * Bloc ```solide — un solide dans une boule (`dedans:`, outil n° 128)
 * Comportements validés : docs/wip/outil-128-progress.md
 */
import { describe, expect, it } from 'vitest';
import { generateEspaceTypst } from '#lib/ubumark/generators/espace-typst.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import type { SolideSpec } from '#lib/ubumark/types/espace.ts';
import {
	SOLIDE_SIZE,
	buildSolideScene,
	labelBox,
	solideLabel,
	type SolideLine,
	type SolideScene
} from '#lib/ubumark/utils/espace-solides.ts';

const parse = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'solide');
const specOf = (...lines: string[]): SolideSpec => {
	const node = parse(...lines);
	expect(node.errors).toEqual([]);
	return node.spec as SolideSpec;
};
const sceneOf = (...lines: string[]) => buildSolideScene(specOf(...lines));
const errorOf = (...lines: string[]) => {
	const node = parse(...lines);
	expect(node.spec).toBeNull();
	expect(node.errors).toHaveLength(1);
	return node.errors[0];
};

/** Rayon de la boule dessinée, en cm */
const R = SOLIDE_SIZE / 2;
const contour = (scene: SolideScene) => scene.lines.find((l) => l.tone === undefined) as SolideLine;
const centre = (scene: SolideScene) => {
	const xs = contour(scene).points.map((p) => p.x);
	const ys = contour(scene).points.map((p) => p.y);
	return {
		x: (Math.min(...xs) + Math.max(...xs)) / 2,
		y: (Math.min(...ys) + Math.max(...ys)) / 2
	};
};
const inner = (scene: SolideScene) => scene.lines.filter((l) => l.tone === 'dedans');
/** Le plus loin que va un trait du solide, depuis le centre de la boule */
const reach = (scene: SolideScene) => {
	const o = centre(scene);
	return Math.max(
		...inner(scene).flatMap((l) => l.points.map((p) => Math.hypot(p.x - o.x, p.y - o.y)))
	);
};

const CYLINDRE = ['forme: boule 6', 'dedans: cylindre 9', 'sommets: O H A'];
const CONE = ['forme: boule 6', 'dedans: cone 8', 'sommets: S O H A'];
const CUBE = ['forme: boule 6', 'dedans: cube', 'sommets: A B C D E F G H O'];

describe('lecture de dedans:', () => {
	it('cylindre et cône par leur hauteur, cube sans nombre', () => {
		expect(specOf(...CYLINDRE).inside).toEqual({ solid: 'cylindre', height: 9 });
		expect(specOf('forme: boule 6', 'dedans: cône 8,5').inside).toEqual({
			solid: 'cone',
			height: 8.5
		});
		expect(specOf('forme: boule 6', 'dedans: cube').inside).toEqual({ solid: 'cube' });
	});

	it('une boule seule ne change pas', () => {
		expect(specOf('forme: boule 6', 'sommets: O')).not.toHaveProperty('inside');
	});

	it('cube : le centre de la boule est facultatif', () => {
		expect(specOf('forme: boule 6', 'dedans: cube', 'sommets: A B C D E F G H').names).toHaveLength(
			8
		);
		expect(specOf(...CUBE).names).toHaveLength(9);
	});

	it('marquer: triangle, dans n’importe quel ordre', () => {
		expect(specOf(...CYLINDRE, 'marquer: triangle AOH').inside?.triangle).toBe('AOH');
		expect(specOf(...CONE, 'marquer: triangle OHA').inside?.triangle).toBe('OHA');
	});

	it('cotes: non et tourner: non ne gênent pas', () => {
		specOf(...CYLINDRE, 'cotes: non', 'tourner: non');
	});
});

describe('erreurs de dedans:', () => {
	it.each(['cylindre 12', 'cylindre 15', 'cone 12'])('hauteur impossible : %s', (inside) => {
		expect(errorOf('forme: boule 6', `dedans: ${inside}`)).toBe(
			'Ligne 2 : la hauteur doit être plus petite que le diamètre de la boule (12)'
		);
	});

	it.each([
		['cylindre 1', 'trop plat'],
		['cylindre 11,9', 'trop fin'],
		['cone 2', 'trop plat'],
		['cone 11,9', 'trop fin']
	])('illisible : %s, %s', (inside, message) => {
		expect(errorOf('forme: boule 6', `dedans: ${inside}`)).toContain(message);
	});

	it.each([
		['pave 2 3 4', 'cylindre 9, cone 8 ou cube'],
		['', 'cylindre 9, cone 8 ou cube'],
		['cube 3', 'le côté du cube se calcule'],
		['cylindre', 'donne sa hauteur'],
		['cylindre 3 9', 'donne sa hauteur'],
		['cylindre -3', 'nombre positif']
	])('mal écrit : « %s »', (inside, message) => {
		expect(errorOf('forme: boule 6', `dedans: ${inside}`)).toContain(message);
	});

	it('sans boule', () => {
		expect(errorOf('forme: cube 6', 'dedans: cylindre 3')).toContain('forme: boule');
	});

	it.each([
		'cotes: cm',
		'section: 1',
		'tourner: oui',
		'points: I milieu OH',
		'tracer: vecteur OH',
		'pose: debout'
	])('refusé avec dedans: : %s', (line) => {
		expect(errorOf(...CYLINDRE, line)).toContain('ne va pas avec dedans:');
	});

	it('noms : le compte et ce que chacun nomme', () => {
		expect(errorOf('forme: boule 6', 'dedans: cylindre 9', 'sommets: O H')).toContain('3 noms');
		expect(errorOf('forme: boule 6', 'dedans: cone 8', 'sommets: O H A')).toContain('4 noms');
		expect(errorOf('forme: boule 6', 'dedans: cube', 'sommets: A B')).toContain('8 noms');
	});

	it('triangle : seulement les trois points nommés, pas dans un cube', () => {
		expect(errorOf(...CONE, 'marquer: triangle SOH')).toContain('triangle OHA');
		expect(errorOf(...CYLINDRE, 'marquer: sommet O')).toContain('triangle OHA');
		expect(errorOf(...CUBE, 'marquer: triangle ABC')).toContain('cylindre ou un cône');
		expect(errorOf('forme: boule 6', 'dedans: cylindre 9', 'marquer: triangle OHA')).toContain(
			'nomme'
		);
	});

	it('cône dont la base passe par le centre : O et H au même endroit', () => {
		expect(errorOf('forme: boule 6', 'dedans: cone 6', 'sommets: S O H A')).toContain('confondus');
		specOf('forme: boule 6', 'dedans: cone 6', 'sommets: S O - A');
	});
});

describe('dessin', () => {
	it('la boule fait 4 cm : contour, équateur gris dont la moitié arrière en tirets', () => {
		const scene = sceneOf(...CYLINDRE);
		expect(scene.drawingWidth).toBeCloseTo(4);
		const equator = scene.lines.filter((l) => l.tone === 'equateur');
		expect(equator.map((l) => l.dashed).sort()).toEqual([false, true]);
	});

	it.each([
		['cylindre haut', ['forme: boule 6', 'dedans: cylindre 11']],
		['cylindre 9', CYLINDRE],
		['cylindre bas', ['forme: boule 6', 'dedans: cylindre 2']],
		['cône haut', ['forme: boule 6', 'dedans: cone 11']],
		['cône 8', CONE],
		['cône bas', ['forme: boule 6', 'dedans: cone 3']],
		['cube', CUBE]
	])('%s : ne sort jamais de la boule, et en approche le bord', (_, lines) => {
		const far = reach(sceneOf(...lines));
		expect(far).toBeLessThanOrEqual(R + 1e-9);
		expect(far).toBeGreaterThan(0.9 * R);
	});

	it('cylindre : H au-dessus de O, A au bout du rayon r = √(R² − (h/2)²)', () => {
		const scene = sceneOf(...CYLINDRE);
		const [o, h, a] = scene.vertices;
		const unit = R / 6;
		expect(h.x).toBeCloseTo(o.x);
		expect(o.y - h.y).toBeCloseTo(4.5 * Math.sqrt(1 - 0.09) * unit);
		expect(a.x - h.x).toBeCloseTo(Math.sqrt(36 - 4.5 ** 2) * unit);
		expect(a.y).toBeCloseTo(h.y);
		expect(o).toEqual({ x: expect.closeTo(centre(scene).x), y: expect.closeTo(centre(scene).y) });
	});

	it('cône : S sur la sphère en haut, base sous le centre, r = √(h(2R − h))', () => {
		const [s, o, h, a] = sceneOf(...CONE).vertices;
		const unit = R / 6;
		const cos = Math.sqrt(1 - 0.09);
		expect(o.y - s.y).toBeCloseTo(6 * cos * unit);
		expect(h.y - o.y).toBeCloseTo(2 * cos * unit);
		expect(a.x - h.x).toBeCloseTo(Math.sqrt(8 * 4) * unit);
	});

	it('cube : trois arêtes cachées sur douze, celles du sommet D', () => {
		const scene = sceneOf(...CUBE);
		const d = scene.vertices[3];
		const hidden = inner(scene).filter((l) => l.dashed);
		expect(inner(scene)).toHaveLength(12);
		expect(hidden).toHaveLength(3);
		for (const line of hidden) {
			expect(Math.min(...line.points.map((p) => Math.hypot(p.x - d.x, p.y - d.y)))).toBeCloseTo(0);
		}
	});

	it('cachees: non : aucun tiret', () => {
		for (const lines of [CYLINDRE, CONE, CUBE]) {
			expect(sceneOf(...lines, 'cachees: non').lines.some((l) => l.dashed)).toBe(false);
		}
	});

	it('triangle OHA : teinté, ses trois côtés tracés', () => {
		const scene = sceneOf(...CYLINDRE, 'marquer: triangle OHA');
		expect(scene.section).toEqual(scene.vertices);
		expect(scene.lines.filter((l) => l.tone === 'triangle')).toHaveLength(1);
		expect(sceneOf(...CYLINDRE).section).toBeNull();
	});

	it('un point sous O, H, A et le centre du cube, pas sous S ni les sommets du cube', () => {
		expect(sceneOf(...CYLINDRE).dots).toHaveLength(3);
		expect(sceneOf(...CONE).dots).toHaveLength(3);
		expect(sceneOf(...CUBE).dots).toHaveLength(1);
		expect(sceneOf('forme: boule 6', 'dedans: cylindre 9').dots).toHaveLength(0);
	});

	it.each([
		['cylindre', CYLINDRE],
		['cône', CONE],
		['cube', CUBE]
	])('%s : chaque nom est écrit, aucun n’en touche un autre, tous dans le cadre', (_, lines) => {
		const scene = sceneOf(...lines);
		const boxes = scene.labels.map(labelBox);
		expect(scene.labels.map((l) => l.text)).toEqual(lines[2].replace('sommets: ', '').split(' '));
		boxes.forEach(([lo, hi], i) => {
			expect(lo.x).toBeGreaterThanOrEqual(-1e-9);
			expect(lo.y).toBeGreaterThanOrEqual(-1e-9);
			expect(hi.x).toBeLessThanOrEqual(scene.width + 1e-9);
			expect(hi.y).toBeLessThanOrEqual(scene.height + 1e-9);
			for (const [lo2, hi2] of boxes.slice(i + 1)) {
				expect(lo.x < hi2.x && lo2.x < hi.x && lo.y < hi2.y && lo2.y < hi.y).toBe(false);
			}
		});
	});
});

/** Un trait de la scène, échantillonné tous les 0,01 cm environ, passe-t-il dans la boîte ? */
const touched = (scene: SolideScene, [lo, hi]: { x: number; y: number }[]) =>
	scene.lines.some((l) =>
		l.points.slice(1).some((q, i) => {
			const p = l.points[i];
			const steps = Math.ceil(Math.hypot(q.x - p.x, q.y - p.y) / 0.01) + 1;
			return Array.from({ length: steps + 1 }, (_, k) => k / steps).some((t) => {
				const x = p.x + (q.x - p.x) * t;
				const y = p.y + (q.y - p.y) * t;
				return x > lo.x && x < hi.x && y > lo.y && y < hi.y;
			});
		})
	);

describe('noms hors des traits', () => {
	it.each([
		['cylindre 9', CYLINDRE],
		// Plus haut, l'ovale du dessus est plus petit que la lettre H : il la touche forcément
		['cylindre 10', ['forme: boule 6', 'dedans: cylindre 10', 'sommets: O H A']],
		['cône 8', CONE],
		['cône 11', ['forme: boule 6', 'dedans: cone 11', 'sommets: S O H A']],
		['cube', CUBE]
	])('%s', (_, lines) => {
		const scene = sceneOf(...lines);
		const crossed = scene.labels.filter((l) => touched(scene, labelBox(l))).map((l) => l.text);
		expect(crossed).toEqual([]);
	});
});

it('cube : aucun nom ne colle à une arête (0,08 cm au moins)', () => {
	const scene = sceneOf(...CUBE);
	for (const label of scene.labels.slice(0, 8)) {
		const [lo, hi] = labelBox(label);
		const wide = [
			{ x: lo.x - 0.08, y: lo.y },
			{ x: hi.x + 0.08, y: hi.y }
		];
		expect(touched(scene, wide), label.text).toBe(false);
	}
});

describe('nom accessible et PDF', () => {
	it('dit la boule et le triangle, jamais le nom du solide', () => {
		const label = solideLabel(specOf(...CYLINDRE, 'marquer: triangle OHA'));
		expect(label).toBe('Solide dans une boule, en perspective, triangle OHA colorié');
	});

	it('PDF : un trait par ligne de la scène, solide en bleu, équateur en gris', () => {
		const node = parse(...CYLINDRE, 'marquer: triangle OHA');
		const out = generateEspaceTypst(node);
		const scene = buildSolideScene(node.spec as SolideSpec);
		expect(out.split('curve(').length - 1).toBe(scene.lines.length);
		expect(out.split('paint: rgb(37, 99, 235)').length - 1).toBe(inner(scene).length);
		expect(out.split('paint: luma(').length - 1).toBe(2);
		expect(out.split('polygon(').length - 1).toBe(1);
	});
});
