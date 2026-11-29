/**
 * Bloc ```solide : prisme et pyramide à base de 5 à 8 côtés, prisme debout ou
 * couché (`pose:`) — outil n° 100 d'`outils-manquants.md`, lot `solides-plus`,
 * phase 0 validée par David le 2026-11-29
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

const BASES = [
	['pentagone', 5],
	['hexagone', 6],
	['heptagone', 7],
	['octogone', 8]
] as const;

const distance = (p: Point3, q: Point3) => Math.hypot(p.x - q.x, p.y - q.y, p.z - q.z);

describe('```solide — prisme à base de 5 à 8 côtés', () => {
	it.each(BASES)('prisme %s : debout sans pose:, 2 dimensions', (base, n) => {
		const s = spec(`forme: prisme ${base} 2 5`);
		expect(s.form).toBe(`prisme-${base}`);
		expect(s.dims).toEqual([2, 5]);
		const topology = solideTopology(s.form);
		expect(topology.vertexCount).toBe(2 * n);
		expect(topology.faces).toHaveLength(n + 2);
		expect(topology.edges).toHaveLength(3 * n);
		expect(topology.indefinite).toBe('un prisme');
	});

	it.each(BASES)(
		'prisme %s debout : base régulière posée, arêtes latérales verticales',
		(base, n) => {
			const v = polyhedronVertices(spec(`forme: prisme ${base} 2 5`).form, [2, 5]);
			for (let i = 0; i < n; i++) {
				expect(v[i].y).toBeCloseTo(0);
				expect(distance(v[i], v[(i + 1) % n])).toBeCloseTo(2);
				expect(v[n + i].x).toBeCloseTo(v[i].x);
				expect(v[n + i].z).toBeCloseTo(v[i].z);
				expect(v[n + i].y).toBeCloseTo(5);
			}
			// Un côté devant, face à l'élève
			expect(v[0].z).toBeCloseTo(0);
			expect(v[1].z).toBeCloseTo(0);
			expect(Math.min(...v.map((p) => p.z))).toBeCloseTo(0);
		}
	);

	it.each(BASES)('prisme %s couché : base devant, posée sur une face rectangulaire', (base, n) => {
		const s = spec(`forme: prisme ${base} 2 5`, 'pose: couche');
		expect(s.form).toBe(`prisme-${base}-couche`);
		const v = polyhedronVertices(s.form, [2, 5]);
		for (let i = 0; i < n; i++) {
			expect(v[i].z).toBeCloseTo(0);
			expect(distance(v[i], v[(i + 1) % n])).toBeCloseTo(2);
			expect(v[n + i].z).toBeCloseTo(5);
		}
		// Posé sur le côté [0 1] : rien sous le sol
		expect(v[0].y).toBeCloseTo(0);
		expect(v[1].y).toBeCloseTo(0);
		expect(Math.min(...v.map((p) => p.y))).toBeCloseTo(0);
		expect(solideTopology(s.form).places.devant).toEqual([...Array(n).keys()]);
		expect(solideTopology(s.form).places.dessous).toEqual([0, 1, n + 1, n]);
	});

	it('faces nommées par leur place selon la pose', () => {
		const debout = spec('forme: prisme hexagone 2 5', 'marquer: face dessus');
		expect(debout.marks[0]).toMatchObject({ kind: 'face', vertices: [6, 7, 8, 9, 10, 11] });
		const couche = spec('forme: prisme hexagone 2 5', 'pose: couche', 'marquer: face devant');
		expect(couche.marks[0]).toMatchObject({ kind: 'face', vertices: [0, 1, 2, 3, 4, 5] });
	});

	it('sommets: attend un nom par sommet', () => {
		const names = 'A B C D E F G H I J K L';
		expect(spec('forme: prisme hexagone 2 5', `sommets: ${names}`).names).toHaveLength(12);
		expect(errors('forme: prisme hexagone 2 5', 'sommets: A B C D E F')[0]).toMatch(
			/un prisme a 12 sommets/
		);
	});

	it('cotes: le côté de la base et la longueur, dans la scène', () => {
		const s = buildSolideScene(spec('forme: prisme pentagone 2 5', 'cotes: cm'));
		expect(s.labels.map((l) => l.text).sort()).toEqual(['2 cm', '5 cm']);
		const c = buildSolideScene(spec('forme: prisme pentagone 2 5', 'pose: couche', 'cotes: cm'));
		expect(c.labels.map((l) => l.text).sort()).toEqual(['2 cm', '5 cm']);
	});
});

describe('```solide — prisme triangulaire debout', () => {
	it('sans pose: il reste couché, comme avant', () => {
		expect(spec('forme: prisme triangle 4 3 5').form).toBe('prisme-triangle');
		expect(spec('forme: prisme triangle 4 3 5', 'pose: couche').form).toBe('prisme-triangle');
	});

	it('pose: debout — le triangle posé au sol, l’axe vertical', () => {
		const s = spec('forme: prisme triangle 4 3 5', 'pose: debout');
		expect(s.form).toBe('prisme-triangle-debout');
		const v = polyhedronVertices(s.form, s.dims);
		expect(v.slice(0, 3).map((p) => p.y)).toEqual([0, 0, 0]);
		expect(v.slice(3).map((p) => p.y)).toEqual([5, 5, 5]);
		// base 4, hauteur du triangle 3
		expect(distance(v[0], v[2])).toBeCloseTo(4);
		expect(v[1].z).toBeCloseTo(0);
		expect(v[0].z).toBeCloseTo(3);
		expect(solideTopology(s.form).places.dessus).toEqual([3, 4, 5]);
		// B devant, AC au fond : aucune face de devant (la face ABED est de biais)
		expect(
			errors('forme: prisme triangle 4 3 5', 'pose: debout', 'marquer: face devant')
		).toHaveLength(1);
	});

	it('triangle rectangle debout aussi', () => {
		const s = spec('forme: prisme triangle-rectangle 4 3 5', 'pose: debout');
		expect(s.form).toBe('prisme-triangle-rectangle-debout');
		const v = polyhedronVertices(s.form, s.dims);
		expect(distance(v[0], v[1])).toBeCloseTo(4);
		expect(distance(v[0], v[2])).toBeCloseTo(3);
		expect(v[3].y).toBeCloseTo(5);
	});

	it('cotes du prisme triangulaire debout : ses trois dimensions', () => {
		const s = buildSolideScene(spec('forme: prisme triangle 4 3 5', 'pose: debout', 'cotes: oui'));
		expect(s.labels.map((l) => l.text).sort()).toEqual(['3', '4', '5']);
	});
});

describe('```solide — pyramide à base de 5 à 8 côtés', () => {
	it.each(BASES)('pyramide %s : sommet au-dessus du centre de la base', (base, n) => {
		const s = spec(`forme: pyramide ${base} 3 4`);
		expect(s.form).toBe(`pyramide-${base}`);
		const topology = solideTopology(s.form);
		expect(topology.vertexCount).toBe(n + 1);
		expect(topology.faces).toHaveLength(n + 1);
		expect(topology.edges).toHaveLength(2 * n);
		expect(topology.places.dessous).toEqual([...Array(n).keys()].map((i) => i + 1));
		const v = polyhedronVertices(s.form, s.dims);
		const base3 = v.slice(1);
		const cx = base3.reduce((t, p) => t + p.x, 0) / n;
		const cz = base3.reduce((t, p) => t + p.z, 0) / n;
		expect(v[0]).toMatchObject({ y: 4 });
		expect(v[0].x).toBeCloseTo(cx);
		expect(v[0].z).toBeCloseTo(cz);
		for (let i = 0; i < n; i++) {
			expect(base3[i].y).toBeCloseTo(0);
			expect(distance(base3[i], base3[(i + 1) % n])).toBeCloseTo(3);
		}
	});

	it('cotes : le côté de la base et la hauteur', () => {
		const s = buildSolideScene(spec('forme: pyramide hexagone 3 4', 'cotes: cm'));
		expect(s.labels.map((l) => l.text).sort()).toEqual(['3 cm', '4 cm']);
	});
});

describe('```solide — les polyèdres nouveaux sont fermés (Euler : S − A + F = 2)', () => {
	const forms = [
		...BASES.flatMap(([b]) => [`prisme-${b}`, `prisme-${b}-couche`, `pyramide-${b}`]),
		'prisme-triangle-debout',
		'prisme-triangle-rectangle-debout'
	] as SolideSpec['form'][];
	it.each(forms)('%s', (form) => {
		const { vertexCount, edges, faces } = solideTopology(form);
		expect(vertexCount - edges.length + faces.length).toBe(2);
		// Chaque arête borde exactement deux faces
		for (const [a, b] of edges) {
			const borders = faces.filter((f) =>
				f.some((v, i) => {
					const w = f[(i + 1) % f.length];
					return (v === a && w === b) || (v === b && w === a);
				})
			);
			expect(borders, `${form}, arête ${a}-${b}`).toHaveLength(2);
		}
	});
});

describe('```solide — erreurs', () => {
	it('base inconnue : la liste des bases possibles', () => {
		expect(errors('forme: prisme dodecagone 2 5')[0]).toMatch(
			/base inconnue \(bases possibles : triangle, triangle-rectangle, pentagone, hexagone, heptagone, octogone\)/
		);
		expect(errors('forme: pyramide dodecagone 2 5')[0]).toMatch(
			/bases possibles : carree, rectangle, triangle, pentagone, hexagone, heptagone, octogone/
		);
	});

	it('une dimension de trop ou de moins', () => {
		expect(errors('forme: pyramide hexagone 2')[0]).toMatch(
			/une pyramide a 2 dimensions \(forme: pyramide hexagone côté hauteur\)/
		);
		expect(errors('forme: prisme pentagone 2 3 4')[0]).toMatch(
			/un prisme a 2 dimensions \(forme: prisme pentagone côté longueur\)/
		);
	});

	it('pose: seulement pour un prisme, et debout ou couche', () => {
		expect(errors('forme: pyramide hexagone 2 3', 'pose: couche')[0]).toMatch(
			/Ligne 2 : pose : seulement pour un prisme/
		);
		expect(errors('forme: cube 2', 'pose: debout')[0]).toMatch(/seulement pour un prisme/);
		expect(errors('forme: prisme hexagone 2 3', 'pose: penche')[0]).toMatch(
			/pose « penche » : debout ou couche/
		);
		expect(spec('forme: prisme hexagone 2 3', 'pose: couché').form).toBe('prisme-hexagone-couche');
	});
});
