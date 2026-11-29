/**
 * Bloc ```solide : assemblage de solides empilés (`forme: assemblage <base> <côté>`
 * + `etages:`) — outil n° 107 d'`outils-manquants.md`, lot `solides-plus`,
 * phase 0 validée par David le 2026-11-29 (« je te suis » : Q1 à Q4 comme proposées)
 */
import { describe, expect, it } from 'vitest';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import type { SolideSpec } from '#lib/ubumark/types/espace.ts';
import {
	buildSolideScene,
	polyhedronVertices,
	solideTopology,
	type Point3
} from '#lib/ubumark/utils/espace-solides.ts';

const read = (...lines: string[]) => parseEspaceContent(lines.join('\n'), 'solide');
const spec = (...lines: string[]) => {
	const node = read(...lines);
	expect(node.errors).toEqual([]);
	return node.spec as SolideSpec;
};
const errors = (...lines: string[]) => read(...lines).errors;

const distance = (p: Point3, q: Point3) => Math.hypot(p.x - q.x, p.y - q.y, p.z - q.z);

const BASES = [
	['triangle', 3],
	['carre', 4],
	['pentagone', 5],
	['hexagone', 6],
	['heptagone', 7],
	['octogone', 8]
] as const;

/** Les sept assemblages de leur 6G0-9 : étages, faces et arêtes en fonction de n */
const ASSEMBLAGES = [
	['prisme surmonté d’une pyramide', 'prisme 3, pyramide 2', (n: number) => [2 * n + 1, 4 * n]],
	['pyramide sous un prisme', 'pyramide 2, prisme 3', (n: number) => [2 * n + 1, 4 * n]],
	[
		'prisme entre deux pyramides',
		'pyramide 2, prisme 3, pyramide 2',
		(n: number) => [3 * n, 5 * n]
	],
	['deux pyramides accolées', 'pyramide 2, pyramide 2', (n: number) => [2 * n, 3 * n]],
	[
		'deux troncs accolés par leur grande base',
		'tronc 1 3, tronc 1 1',
		(n: number) => [2 * n + 2, 5 * n]
	],
	['pyramide sous un tronc', 'pyramide 2, tronc 2 1', (n: number) => [2 * n + 1, 4 * n]],
	['tronc surmonté d’une pyramide', 'tronc 2 1, pyramide 1', (n: number) => [2 * n + 1, 4 * n]]
] as const;

describe('```solide — assemblage : lecture', () => {
	it('forme: assemblage hexagone 2 + etages: → forme et profil (côté, puis hauteur et côté de chaque étage)', () => {
		const s = spec('forme: assemblage hexagone 2', 'etages: pyramide 2, prisme 3, pyramide 2');
		expect(s.form).toBe('assemblage-hexagone');
		// Côté de chaque niveau, du bas vers le haut (0 : une pointe), séparé par la hauteur de l'étage
		expect(s.dims).toEqual([0, 2, 2, 3, 2, 2, 0]);
	});

	it('tronc h c : le côté passe à c ; le côté de forme: est celui du bas', () => {
		expect(spec('forme: assemblage carre 1', 'etages: tronc 1 3, tronc 1 1').dims).toEqual([
			1, 1, 3, 1, 1
		]);
		// Un tronc seul : un tronc de pyramide
		expect(spec('forme: assemblage carre 3', 'etages: tronc 2 1').dims).toEqual([3, 2, 1]);
	});

	it('nombres à virgule, accents et majuscules tolérés', () => {
		expect(spec('forme: Assemblage carré 2,5', 'Étages: Prisme 3, Pyramide 1,5').dims).toEqual([
			2.5, 3, 2.5, 1.5, 0
		]);
	});
});

describe('```solide — assemblage : faces et arêtes (leur 6G0-9)', () => {
	for (const [title, etages, count] of ASSEMBLAGES) {
		it.each(BASES)(`${title}, base %s`, (base, n) => {
			const s = spec(`forme: assemblage ${base} 2`, `etages: ${etages}`);
			const topology = solideTopology(s.form, s.dims);
			const [faces, edges] = count(n);
			expect(topology.faces).toHaveLength(faces);
			expect(topology.edges).toHaveLength(edges);
			expect(topology.indefinite).toBe('un assemblage');
			// Fermé : Euler, et chaque arête borde exactement deux faces
			expect(topology.vertexCount - topology.edges.length + topology.faces.length).toBe(2);
			for (const [a, b] of topology.edges) {
				const borders = topology.faces.filter((f) =>
					f.some((v, i) => {
						const w = f[(i + 1) % f.length];
						return (v === a && w === b) || (v === b && w === a);
					})
				);
				expect(borders, `arête ${a}-${b}`).toHaveLength(2);
			}
		});
	}
});

describe('```solide — assemblage : sommets en 3D', () => {
	it('niveaux du bas vers le haut, bases régulières centrées sur un même axe vertical', () => {
		const s = spec('forme: assemblage hexagone 2', 'etages: pyramide 2, prisme 3, pyramide 2');
		const v = polyhedronVertices(s.form, s.dims);
		expect(v).toHaveLength(14);
		// Pointe du bas, base du bas (y = 2), base du haut (y = 5), pointe du haut (y = 7)
		expect(v[0].y).toBeCloseTo(0);
		for (let i = 1; i <= 6; i++) expect(v[i].y).toBeCloseTo(2);
		for (let i = 7; i <= 12; i++) expect(v[i].y).toBeCloseTo(5);
		expect(v[13].y).toBeCloseTo(7);
		for (let i = 0; i < 6; i++) {
			expect(distance(v[1 + i], v[1 + ((i + 1) % 6)])).toBeCloseTo(2);
			// Les deux bases du prisme l'une au-dessus de l'autre
			expect(v[7 + i].x).toBeCloseTo(v[1 + i].x);
			expect(v[7 + i].z).toBeCloseTo(v[1 + i].z);
		}
		const cx = v.slice(1, 7).reduce((t, p) => t + p.x, 0) / 6;
		const cz = v.slice(1, 7).reduce((t, p) => t + p.z, 0) / 6;
		for (const apex of [v[0], v[13]]) {
			expect(apex.x).toBeCloseTo(cx);
			expect(apex.z).toBeCloseTo(cz);
		}
	});

	it('tronc : ses deux bases régulières, de côtés différents, sur le même axe', () => {
		const s = spec('forme: assemblage carre 3', 'etages: tronc 2 1');
		const v = polyhedronVertices(s.form, s.dims);
		expect(v).toHaveLength(8);
		expect(distance(v[0], v[1])).toBeCloseTo(3);
		expect(distance(v[4], v[5])).toBeCloseTo(1);
		const center = (pts: Point3[]) => ({
			x: pts.reduce((t, p) => t + p.x, 0) / pts.length,
			z: pts.reduce((t, p) => t + p.z, 0) / pts.length
		});
		expect(center(v.slice(4)).x).toBeCloseTo(center(v.slice(0, 4)).x);
		expect(center(v.slice(4)).z).toBeCloseTo(center(v.slice(0, 4)).z);
	});
});

describe('```solide — assemblage : avec les autres clés', () => {
	it('sommets: un nom par sommet, étage par étage', () => {
		const lines = ['forme: assemblage carre 2', 'etages: pyramide 2, pyramide 2'];
		expect(spec(...lines, 'sommets: S A B C D T').names).toHaveLength(6);
		expect(errors(...lines, 'sommets: A B C D')[0]).toMatch(/un assemblage a 6 sommets/);
	});

	it('marquer: face dessous, face dessus, arête nommée', () => {
		const s = spec(
			'forme: assemblage carre 2',
			'etages: prisme 3, pyramide 2',
			'sommets: A B C D E F G H S',
			'marquer: face dessous, arete ES'
		);
		expect(s.marks[0]).toMatchObject({ kind: 'face', vertices: [0, 1, 2, 3] });
		expect(s.marks[1]).toMatchObject({ kind: 'arete', vertices: [4, 8] });
		const tronc = spec('forme: assemblage carre 3', 'etages: tronc 2 1', 'marquer: face dessus');
		expect(tronc.marks[0]).toMatchObject({ kind: 'face', vertices: [4, 5, 6, 7] });
	});

	it('dessiné : une arête par arête, des tirets pour les cachées', () => {
		const s = spec('forme: assemblage hexagone 2', 'etages: pyramide 2, prisme 3, pyramide 2');
		const scene = buildSolideScene(s);
		expect(scene.lines.length).toBeGreaterThanOrEqual(30);
		expect(scene.lines.some((line) => line.dashed)).toBe(true);
		expect(buildSolideScene({ ...s, rotate: true }).lines.length).toBeGreaterThanOrEqual(30);
	});
});

describe('```solide — assemblage : erreurs', () => {
	it('base inconnue', () => {
		expect(errors('forme: assemblage dodecagone 2', 'etages: prisme 3')[0]).toMatch(
			/assemblage « dodecagone » : base inconnue \(bases possibles : triangle, carre, pentagone, hexagone, heptagone, octogone\)/
		);
	});

	it('un seul nombre sur forme: (le côté de la base)', () => {
		expect(errors('forme: assemblage hexagone 2 3', 'etages: prisme 3')[0]).toMatch(
			/un assemblage a 1 dimension \(forme: assemblage hexagone côté\)/
		);
	});

	it('etages: obligatoire pour un assemblage, refusé ailleurs', () => {
		expect(errors('forme: assemblage hexagone 2')[0]).toMatch(
			/Ligne 1 : un assemblage se décrit par ses étages \(ex\. etages: prisme 3, pyramide 2\)/
		);
		expect(errors('forme: cube 2', 'etages: prisme 3')[0]).toMatch(
			/Ligne 2 : etages : seulement pour un assemblage/
		);
	});

	it('étage mal écrit : sorte inconnue, nombres manquants ou faux', () => {
		expect(errors('forme: assemblage carre 2', 'etages: cube 3')[0]).toMatch(
			/étage « cube 3 » : prisme h, pyramide h ou tronc h c/
		);
		expect(errors('forme: assemblage carre 2', 'etages: tronc 3')[0]).toMatch(
			/étage « tronc 3 » : prisme h, pyramide h ou tronc h c/
		);
		expect(errors('forme: assemblage carre 2', 'etages: prisme 0')[0]).toMatch(
			/« 0 » : une dimension est un nombre positif/
		);
		expect(errors('forme: assemblage carre 2', 'etages: prisme 50')[0]).toMatch(
			/dimensions trop différentes/
		);
	});

	it('1 à 3 étages', () => {
		expect(errors('forme: assemblage carre 2', 'etages: ')[0]).toMatch(/de 1 à 3 étages/);
		expect(
			errors('forme: assemblage carre 2', 'etages: pyramide 1, prisme 1, tronc 1 1, pyramide 1')[0]
		).toMatch(/de 1 à 3 étages/);
	});

	it('une pyramide ferme le solide : en premier ou en dernier seulement', () => {
		expect(
			errors('forme: assemblage carre 2', 'etages: prisme 1, pyramide 1, prisme 1')[0]
		).toMatch(/une pyramide ferme le solide : seulement en premier ou en dernier étage/);
	});

	it('un étage seul qui est déjà un solide du bloc : le dire', () => {
		expect(errors('forme: assemblage hexagone 2', 'etages: prisme 3')[0]).toMatch(
			/un seul prisme : forme: prisme hexagone 2 3/
		);
		expect(errors('forme: assemblage hexagone 2', 'etages: pyramide 3')[0]).toMatch(
			/une seule pyramide : forme: pyramide hexagone 2 3/
		);
	});

	it('deux étages qui n’en font qu’un (même pente)', () => {
		expect(errors('forme: assemblage carre 2', 'etages: prisme 1, prisme 2')[0]).toMatch(
			/étages 1 et 2 : ils forment un seul prisme/
		);
		// Tronc de 4 à 2 sur 1, puis pyramide de 2 à 0 sur 1 : même pente, une seule pyramide
		expect(errors('forme: assemblage carre 4', 'etages: tronc 1 2, pyramide 1')[0]).toMatch(
			/étages 1 et 2 : ils forment une seule pyramide/
		);
		expect(errors('forme: assemblage carre 4', 'etages: tronc 1 3, tronc 1 2')[0]).toMatch(
			/étages 1 et 2 : ils forment un seul tronc/
		);
	});

	it('tronc aux deux bases égales : c’est un prisme', () => {
		expect(errors('forme: assemblage carre 2', 'etages: pyramide 1, tronc 2 2')[0]).toMatch(
			/étage 2 : un tronc aux deux bases égales est un prisme/
		);
	});

	it('solide creux : refusé (les arêtes cachées seraient fausses)', () => {
		expect(errors('forme: assemblage carre 2', 'etages: tronc 2 1, tronc 2 3')[0]).toMatch(
			/étages 1 et 2 : le solide rentre puis ressort \(creux\)/
		);
		expect(errors('forme: assemblage carre 2', 'etages: prisme 2, tronc 1 3')[0]).toMatch(
			/étages 1 et 2 : le solide rentre puis ressort \(creux\)/
		);
	});

	it('pose:, cotes:, section: refusés', () => {
		const lines = ['forme: assemblage carre 2', 'etages: prisme 3, pyramide 2'];
		expect(errors(...lines, 'pose: debout')[0]).toMatch(/pose : seulement pour un prisme/);
		expect(errors(...lines, 'cotes: cm')[0]).toMatch(
			/cotes : pas sur un assemblage \(on y compte faces et arêtes\)/
		);
		expect(errors(...lines, 'section: parallele dessus 1')).toHaveLength(1);
		// Valeur inconnue : le message des valeurs possibles, pas celui de l'assemblage
		expect(errors(...lines, 'cotes: abc')[0]).toMatch(/cotes « abc » : valeurs possibles/);
		// cotes: non reste permis (aucune cote)
		expect(spec(...lines, 'cotes: non').cotes).toBeNull();
	});
});
