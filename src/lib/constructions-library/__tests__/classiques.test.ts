/**
 * Les 25 constructions classiques de la bibliothèque (chantier
 * constructions-bibliotheque, PR 2 du lot 1) : champs dans les bornes de l'API,
 * rangs dans l'ordre, chaque script joué jusqu'au bout sans erreur ni point
 * indéfini, et chaque chorégraphie annoncée réellement jouée.
 */
import { describe, expect, it } from 'vitest';
import { ConstructionExecutor } from '#lib/constructions-v2/core/executor.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import { CLASSIC_CONSTRUCTIONS } from '../classiques.ts';
import { LIBRARY_GRADES } from '../library.ts';

// ===== Types =====

/** Une chorégraphie attendue : builtin appelé, contrainte et voie jouée. */
interface ExpectedChoreography {
	builtin: string;
	constraint: 'euclide' | 'equerre' | 'mesure';
	method: string;
}

// ===== Constantes =====

/** `arc(C, rayon=r, debut=a, fin=b)` écrit en dur dans un script. */
const HARD_ARC = /arc\((\w+), rayon=([\d.]+), debut=(-?[\d.]+), fin=(-?[\d.]+)\)/g;

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

/** Chorégraphie que chaque construction annonce (composées comprises, quand elles en jouent une). */
const EXPECTED: Record<string, ExpectedChoreography[]> = {
	'4bba7f7d-4686-4621-b46c-3564a6c5b531': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'6d4d2b3d-22d1-4940-a05c-290a87d7825f': [],
	'ae175c26-e5e0-447e-965a-eef3e98f98db': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'6d07626f-67fa-4618-b8a2-f589a2084efd': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'256db0d4-7c34-4c69-99f7-2c2956ac8a21': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'c91893ae-6f23-454d-a945-c58da29aff3d': [
		{ builtin: 'parallele', constraint: 'equerre', method: 'pose_equerre' }
	],
	'06c45311-bf7f-4e58-9d36-b43fc11049c7': [
		{ builtin: 'parallele', constraint: 'equerre', method: 'double_perpendiculaire' }
	],
	'1a791b3d-a984-4bef-a4a9-e3f8e29abc5f': [
		{ builtin: 'mediatrice', constraint: 'mesure', method: 'regle_equerre' }
	],
	'db7ad6cc-83fa-448d-b87a-36f4d6d4133a': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'3c118b05-6ea1-442f-bb3f-dfc40a19324c': [
		{ builtin: 'bissectrice', constraint: 'mesure', method: 'rapporteur' }
	],
	'a57ebd52-501f-46b0-8c85-944cc3b3de22': [
		{ builtin: 'triangle_equilateral', constraint: 'euclide', method: 'deux_arcs' }
	],
	'260f44db-fc9f-4450-9d2b-ed6a8c0fc45f': [],
	'b31a7631-f7eb-4826-924d-7215e5670a33': [
		{ builtin: 'perpendiculaire', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'f483023a-61f2-44a1-a536-c0707da561e0': [
		{ builtin: 'perpendiculaire', constraint: 'euclide', method: 'rayon_libre' }
	],
	'a567c282-cc76-4e23-a164-a95bca99cb97': [
		{ builtin: 'parallele', constraint: 'euclide', method: 'double_perpendiculaire' }
	],
	'f48b6417-ae44-419e-9714-37f485106fe0': [
		{ builtin: 'parallele', constraint: 'euclide', method: 'parallelogramme' }
	],
	'e2c2f66c-695a-49a6-a8ae-55b27a018ef7': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'cercles_rayon_ab' }
	],
	'6296e855-aa7d-49bd-b8ee-413ccfbaaab0': [
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arcs_egaux' }
	],
	'4fb7ae5c-770c-4c1a-8e0d-bb6cca28328b': [
		{ builtin: 'bissectrice', constraint: 'euclide', method: 'arc_milieu' }
	],
	'5db9823c-b1cb-419c-a460-081974a98e65': [
		{ builtin: 'transporte', constraint: 'euclide', method: 'compas_report' }
	],
	'604633bf-8a22-4d1e-a03b-145e7018c6a4': [],
	'4472e248-9617-4e70-8c9b-cb6a2663f7d3': [
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' },
		{ builtin: 'perpendiculaire', constraint: 'equerre', method: 'pose_equerre' }
	],
	'2fb791a3-8b63-4dc3-ab30-9b53e90bfa10': [
		{ builtin: 'milieu', constraint: 'mesure', method: 'regle_graduee' }
	],
	'232afba3-a271-436b-a847-85d234163418': [
		{ builtin: 'cercle_circonscrit', constraint: 'euclide', method: 'mediatrices' }
	],
	'a7f5aad2-5d8c-417f-8791-53b738cdf08c': [
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' },
		{ builtin: 'mediatrice', constraint: 'euclide', method: 'arcs_egaux' }
	]
};

// ===== Functions =====

/** Joue le script jusqu'au bout ; rend l'exécuteur. */
function play(dsl: string): { exec: ConstructionExecutor; steps: number } {
	const exec = new ConstructionExecutor();
	exec.load(dsl);
	let steps = 0;
	while (exec.step()) steps++;
	return { exec, steps };
}

/** Chorégraphies jouées : (builtin, contrainte, voie) de chaque instruction décorée. */
function playedChoreographies(exec: ConstructionExecutor): ExpectedChoreography[] {
	const played: ExpectedChoreography[] = [];
	for (const entry of exec.plan) {
		if (!entry.isStatementBoundary || !entry.voie || !entry.decoratorTriple) continue;
		const st = entry.statement;
		if (st.kind !== 'assignment' || st.value.kind !== 'call') continue;
		const constraint = entry.decoratorTriple.contrainte;
		if (constraint === 'direct') continue;
		played.push({ builtin: st.value.name, constraint, method: entry.voie.id });
	}
	return played;
}

// ===== Tests =====

describe('CLASSIC_CONSTRUCTIONS — champs', () => {
	it('compte 25 constructions', () => {
		expect(CLASSIC_CONSTRUCTIONS).toHaveLength(25);
	});

	it('ids uniques, au format UUID', () => {
		const ids = CLASSIC_CONSTRUCTIONS.map((c) => c.id);
		expect(new Set(ids).size).toBe(ids.length);
		for (const id of ids) expect(id).toMatch(UUID);
	});

	it('rangs entiers, uniques et croissants dans l’ordre du tableau', () => {
		const ranks = CLASSIC_CONSTRUCTIONS.map((c) => c.rank);
		for (const r of ranks) expect(Number.isInteger(r)).toBe(true);
		for (let i = 1; i < ranks.length; i++) expect(ranks[i]).toBeGreaterThan(ranks[i - 1]);
	});

	it('titres uniques et dans les bornes, descriptions et scripts aussi', () => {
		const titles = CLASSIC_CONSTRUCTIONS.map((c) => c.title);
		expect(new Set(titles).size).toBe(titles.length);
		for (const c of CLASSIC_CONSTRUCTIONS) {
			expect(c.title.length, c.title).toBeGreaterThan(0);
			expect(c.title.length, c.title).toBeLessThanOrEqual(200);
			expect(c.description.length, c.title).toBeGreaterThan(0);
			expect(c.description.length, c.title).toBeLessThanOrEqual(2000);
			expect(c.dsl.length, c.title).toBeLessThanOrEqual(50_000);
			expect(LIBRARY_GRADES).toContain(c.grade);
		}
	});

	it('chaque construction a sa chorégraphie attendue déclarée', () => {
		expect(Object.keys(EXPECTED).sort()).toEqual(CLASSIC_CONSTRUCTIONS.map((c) => c.id).sort());
	});
});

describe('CLASSIC_CONSTRUCTIONS — scripts', () => {
	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : se joue jusqu’au bout, tous les points définis',
		(_title, c) => {
			const { exec, steps } = play(c.dsl);
			expect(exec.loadError?.message ?? null).toBeNull();
			expect(steps).toBeGreaterThan(5);

			for (const el of exec.figure.getAllElements()) {
				const p = exec.figure.getPosition(el.id);
				if (!p) continue;
				expect(Number.isFinite(geoToNumber(p.x)), el.label ?? el.id).toBe(true);
				expect(Number.isFinite(geoToNumber(p.y)), el.label ?? el.id).toBe(true);
			}
		}
	);

	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : commence par une consigne et numérote ses étapes',
		(_title, c) => {
			const firstLine = c.dsl.split('\n').find((l) => l.trim() !== '' && !l.trim().startsWith('#'));
			expect(firstLine).toMatch(/^@instruction\("/);
			expect(c.dsl).toMatch(/@instruction\("1\. /);
		}
	);

	it.each(CLASSIC_CONSTRUCTIONS.map((c) => [c.title, c] as const))(
		'%s : joue la chorégraphie annoncée',
		(_title, c) => {
			const expected = EXPECTED[c.id];
			for (const e of expected) {
				// Le décorateur de contrainte est écrit dans le script…
				expect(c.dsl).toMatch(new RegExp(`\\b${e.builtin}\\([^)]*\\) @${e.constraint}\\b`));
			}
			// …et la voie est bien celle que le moteur joue.
			const { exec } = play(c.dsl);
			expect(exec.loadError).toBeNull();
			const played = playedChoreographies(exec);
			// Liste ENTIÈRE, dans l'ordre : une seconde chorégraphie qui change de voie fait rougir.
			expect(played).toEqual(expected);
		}
	);

	it.each(
		CLASSIC_CONSTRUCTIONS.filter((c) => c.dsl.match(HARD_ARC)).map((c) => [c.title, c] as const)
	)('%s : chaque arc écrit en dur passe par un point de la figure', (_title, c) => {
		const arcs = [...c.dsl.matchAll(HARD_ARC)];
		expect(arcs.length).toBeGreaterThan(0);
		const { exec } = play(c.dsl);
		const points = exec.figure
			.getAllElements()
			.map((el) => ({ label: el.label, pos: exec.figure.getPosition(el.id) }))
			.filter((p) => p.label && p.pos)
			.map((p) => ({
				label: p.label as string,
				x: geoToNumber(p.pos?.x ?? 0),
				y: geoToNumber(p.pos?.y ?? 0)
			}));
		for (const [text, centreLabel, r, start, end] of arcs) {
			const centre = points.find((p) => p.label === centreLabel);
			expect(centre, text).toBeDefined();
			if (!centre) continue;
			// Le point visé (mesure prise, ou report) est sur l'arc : à la distance r du
			// centre, dans le secteur [debut, fin] (degrés, à un demi-degré près).
			const onArc = points.some((p) => {
				if (p.label === centreLabel) return false;
				const d = Math.hypot(p.x - centre.x, p.y - centre.y);
				if (Math.abs(d - Number(r)) > 0.01) return false;
				const angle = (Math.atan2(p.y - centre.y, p.x - centre.x) * 180) / Math.PI;
				return [angle - 360, angle, angle + 360].some(
					(a) => a >= Number(start) - 0.5 && a <= Number(end) + 0.5
				);
			});
			expect(onArc, `${text} ne passe par aucun point de la figure`).toBe(true);
		}
	});
});
