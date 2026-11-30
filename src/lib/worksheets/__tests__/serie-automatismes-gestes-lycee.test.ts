/**
 * Série d'automatismes : gestes du lycée (outil 24, lot `corrige-pdf`)
 * ====================================================================
 *
 * Phase 0 validée par David le 2026-11-30 (`docs/wip/outil-corrige-pdf-progress.md`) :
 * - Intervalle à représenter (```line à `representer:`) : à l'énoncé, la droite graduée
 *   seule ; au corrigé, l'intervalle en vert avec ses crochets (`segments: … vert`).
 * - Point à placer sur le cercle trigonométrique (```trig à `placer:`) : à l'énoncé, le
 *   cercle et ses crans, sans point ; au corrigé, `solution: oui` (les points justes en vert).
 * - Vecteur à tracer dans un solide (```solide à `tracer:`) : à l'énoncé, le solide seul ;
 *   au corrigé, `solution: oui` (la flèche juste).
 * Une case par intervalle, par point du cercle, par vecteur. Refusé, message à l'appui :
 * bloc en retrait ou cité.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '../serie-automatismes';
import { parseNumberLineContent } from '#lib/ubumark/parser/number-line-parser.ts';
import { parseTrigCircleContent } from '#lib/ubumark/parser/trig-circle-parser.ts';
import { parseSolideContent } from '#lib/ubumark/parser/solide-parser.ts';
import type { NumberLineNode } from '#lib/ubumark/types/number-line.ts';

/** Un modèle d'une variation, énoncé donné */
function modele(id: string, statement: string, blanks?: { expectedAnswer: string }[]) {
	return {
		id,
		title: 't',
		grades: ['2'],
		level: 1,
		status: 'draft',
		variations: [
			{ statement, variables: [{ name: 'a', expression: '3' }], ...(blanks && { blanks }) }
		]
	} as unknown as QuestionTemplate;
}

const droite = (...lignes: string[]) =>
	['```line', 'start: -4', 'end: 5', 'step: 1', ...lignes, '```'].join('\n');
const cercle = (...lignes: string[]) =>
	['```trig', 'preset: quarters', ...lignes, '```'].join('\n');
const solide = (...lignes: string[]) =>
	[
		'```solide',
		'forme: pave 6 6 7',
		'sommets: A B C D E F G H',
		'points: I centre ABCD',
		'vecteurs: u = AB, v = AD',
		...lignes,
		'```'
	].join('\n');

const intervalleBorne = modele(
	'intervalle-borne',
	`Représente $[-1 ; {{a}}[$.\n\n${droite('representer: [-1, {{a}}[')}`
);
const demiDroite = modele(
	'demi-droite',
	`Représente $]-\\infty ; 1]$.\n\n${droite('arrows: true', 'representer: ]-inf, 1]')}`
);
const intervalleEnRetrait = modele(
	'intervalle-en-retrait',
	`Représente.\n\n> ${droite('representer: [-1, 3[').split('\n').join('\n> ')}`
);
const cerclePoint = modele(
	'cercle-point',
	`Place $M$ associé à $\\frac{13\\pi}{6}$.\n\n${cercle('points: I = 0', 'placer: M = 26*pi/12')}`
);
const cercleDeuxPoints = modele(
	'cercle-deux-points',
	`Place $M$ et $N$.\n\n${cercle('placer: M = 2*pi/3 ; N = -pi/4')}`
);
const cercleEnRetrait = modele(
	'cercle-en-retrait',
	`Place $M$.\n\n> ${cercle('placer: M = pi/3').split('\n').join('\n> ')}`
);
const solideVecteur = modele(
	'solide-vecteur',
	`Représente $\\frac{1}{2}\\vec{u}+\\frac{1}{2}\\vec{v}$ depuis $A$.\n\n${solide('tracer: vecteur 1/2 u + 1/2 v depuis A')}`
);
const solideEnRetrait = modele(
	'solide-en-retrait',
	`Représente $\\vec{u}$.\n\n> ${solide('tracer: vecteur u depuis A').split('\n').join('\n> ')}`
);

const modeles = new Map(
	[
		intervalleBorne,
		demiDroite,
		intervalleEnRetrait,
		cerclePoint,
		cercleDeuxPoints,
		cercleEnRetrait,
		solideVecteur,
		solideEnRetrait
	].map((t) => [t.id, t])
);

/** Corps du premier bloc ```<type> d'un texte (retrait de la liste numérotée retiré) */
function corps(texte: string, type: 'line' | 'trig' | 'solide'): string {
	const m = new RegExp('```' + type + '\\n([\\s\\S]*?)\\n\\s*```').exec(texte);
	if (!m) throw new Error(`pas de bloc ${type}`);
	return m[1]
		.split('\n')
		.map((l) => l.replace(/^ {3}/, ''))
		.join('\n');
}

function ligne(texte: string): NumberLineNode {
	const r = parseNumberLineContent(corps(texte, 'line').split('\n'));
	expect(r.errors).toEqual([]);
	if (!r.node) throw new Error('droite illisible');
	return r.node;
}

describe('buildSerie — intervalle à représenter sur la droite graduée', () => {
	it('énoncé : la droite seule ; corrigé : l’intervalle en vert, avec ses crochets', () => {
		const serie = buildSerie(modeles, [{ templateId: 'intervalle-borne', seed: 1 }]);

		expect(serie.statement).not.toMatch(/representer:|case:|segments:/);
		const enonce = ligne(serie.statement);
		expect(enonce.representer).toBeUndefined();
		expect(enonce.segments ?? []).toEqual([]);

		expect(serie.solution).not.toMatch(/representer:|case:/);
		const corrige = ligne(serie.solution);
		expect(corrige.representer).toBeUndefined();
		expect(corrige.segments).toHaveLength(1);
		const [s] = corrige.segments ?? [];
		expect(s.color).toBe('vert');
		expect(s.startOpen).toBe(false);
		expect(s.endOpen).toBe(true);
	});

	it('demi-droite : l’infini garde son côté ouvert', () => {
		const serie = buildSerie(modeles, [{ templateId: 'demi-droite', seed: 1 }]);
		const [s] = ligne(serie.solution).segments ?? [];
		expect(s.color).toBe('vert');
		expect(s.endOpen).toBe(false);
		expect(serie.solution).toMatch(/segments: \]-inf, 1\] vert/);
	});

	it('droite en retrait ou citée : refusée, message à l’appui', () => {
		expect(() => buildSerie(modeles, [{ templateId: 'intervalle-en-retrait', seed: 1 }])).toThrow(
			/en retrait ou cité|premier niveau/
		);
	});
});

describe('buildSerie — point à placer sur le cercle trigonométrique', () => {
	it('énoncé : le cercle à crans, sans case ; corrigé : solution: oui', () => {
		const serie = buildSerie(modeles, [{ templateId: 'cercle-point', seed: 1 }]);

		expect(serie.statement).not.toMatch(/case:|solution:/);
		const enonce = parseTrigCircleContent(corps(serie.statement, 'trig'));
		expect(enonce.errors).toEqual([]);
		expect(enonce.node?.placer?.map((p) => p.name)).toEqual(['M']);
		expect(enonce.node?.solved).toBeUndefined();

		expect(serie.solution).not.toMatch(/case:/);
		const corrige = parseTrigCircleContent(corps(serie.solution, 'trig'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.node?.solved).toBe(true);
		expect(corrige.node?.points?.map((p) => p.name)).toEqual(['I']);
	});

	it('deux points : deux cases', () => {
		const serie = buildSerie(modeles, [{ templateId: 'cercle-deux-points', seed: 1 }]);
		const corrige = parseTrigCircleContent(corps(serie.solution, 'trig'));
		expect(corrige.node?.placer?.map((p) => p.name)).toEqual(['M', 'N']);
		expect(corrige.node?.solved).toBe(true);
	});

	it('cercle en retrait ou cité : refusé, message à l’appui', () => {
		expect(() => buildSerie(modeles, [{ templateId: 'cercle-en-retrait', seed: 1 }])).toThrow(
			/en retrait ou cité|premier niveau/
		);
	});
});

describe('buildSerie — vecteur à tracer dans un solide', () => {
	it('énoncé : le solide, sans case ; corrigé : solution: oui (la flèche juste)', () => {
		const serie = buildSerie(modeles, [{ templateId: 'solide-vecteur', seed: 1 }]);

		expect(serie.statement).not.toMatch(/case:|solution:/);
		const enonce = parseSolideContent(corps(serie.statement, 'solide'));
		expect(enonce.errors).toEqual([]);
		expect(enonce.spec?.task).toBeDefined();
		expect(enonce.spec?.solution).toBeUndefined();

		expect(serie.solution).not.toMatch(/case:/);
		const corrige = parseSolideContent(corps(serie.solution, 'solide'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.solution).toBe(true);
	});

	it('solide en retrait ou cité : refusé, message à l’appui', () => {
		expect(() => buildSerie(modeles, [{ templateId: 'solide-en-retrait', seed: 1 }])).toThrow(
			/en retrait ou cité|premier niveau/
		);
	});
});
