/**
 * Moteur et juge du bloc ```traverser (chantier `peages`, comportements validés par David le
 * 2026-12-26). La force brute de ce fichier est écrite sans le moteur : elle recalcule chaque
 * chemin à partir du texte des cases.
 */
import { describe, expect, it } from 'vitest';
import {
	calculDuChemin,
	ecrireCase,
	expectedTraverserAnswer,
	readExpectedTraverserAnswer,
	traverserAnswerVerdict,
	traverserSolutionAnswer
} from '../../utils/traverser-answer';
import { codeCase, lireCodeCase, tirerTraverser } from '../../utils/traverser-moteur';
import type { GrilleTraverser, ReglagesTraverser } from '../../types/traverser';

// ----------------------------------------------------------------------------
// Force brute indépendante : lit le code des cases (« +4 », « *-3 », « ^2 », « >3 »…)
// ----------------------------------------------------------------------------

type Pas = { valeur: number; passe: boolean };

function appliquer(code: string, x: number): Pas {
	const n = (debut: number) => Number(code.slice(debut));
	if (code === '^2') return { valeur: x ** 2, passe: true };
	if (code.startsWith('>=')) return { valeur: x, passe: x >= n(2) };
	if (code.startsWith('<=')) return { valeur: x, passe: x <= n(2) };
	if (code.startsWith('>')) return { valeur: x, passe: x > n(1) };
	if (code.startsWith('<')) return { valeur: x, passe: x < n(1) };
	if (code.startsWith('%')) return { valeur: x, passe: Math.abs(x) % n(1) === 0 };
	if (code.startsWith('*')) return { valeur: x * n(1), passe: true };
	if (code.startsWith('|')) {
		const [c, r] = code.slice(1).split('|').map(Number);
		return { valeur: x, passe: x > c - r && x < c + r };
	}
	return { valeur: x + Number(code), passe: true };
}

function tousLesChemins(w: number, h: number): number[][] {
	const trouves: number[][] = [];
	const aller = (chemin: number[]) => {
		const i = chemin[chemin.length - 1];
		if (i === w * h - 1) {
			trouves.push(chemin);
			return;
		}
		const voisins = [
			i % w > 0 ? i - 1 : -1,
			i % w < w - 1 ? i + 1 : -1,
			i - w,
			i + w < w * h ? i + w : -1
		];
		for (const v of voisins) if (v >= 0 && !chemin.includes(v)) aller([...chemin, v]);
	};
	aller([0]);
	return trouves;
}

function brute(g: GrilleTraverser) {
	const codes = g.cases.map(codeCase);
	return tousLesChemins(g.colonnes, g.lignes).map((chemin) => {
		let x = g.depart;
		let passe = true;
		let plusLoin = Math.abs(x);
		for (const i of chemin) {
			const pas = appliquer(codes[i], x);
			x = pas.valeur;
			passe &&= pas.passe;
			// Au-delà d'un contrôle qui bloque, l'élève ne calcule plus
			if (passe) plusLoin = Math.max(plusLoin, Math.abs(x));
		}
		return { chemin, x, passe, plusLoin };
	});
}

/** Le plus grand nombre rencontré, impasses comprises : on avance tant qu'aucun contrôle ne bloque */
function plusLoinPartout(g: GrilleTraverser): number {
	const codes = g.cases.map(codeCase);
	const w = g.colonnes;
	let max = Math.abs(g.depart);
	const aller = (i: number, x: number, vues: number[]) => {
		const pas = appliquer(codes[i], x);
		if (!pas.passe) return;
		max = Math.max(max, Math.abs(pas.valeur));
		if (i === codes.length - 1) return;
		const voisins = [i % w > 0 ? i - 1 : -1, i % w < w - 1 ? i + 1 : -1, i - w, i + w];
		for (const v of voisins) {
			if (v >= 0 && v < codes.length && !vues.includes(v)) aller(v, pas.valeur, [...vues, v]);
		}
	};
	aller(0, g.depart, [0]);
	return max;
}

const enTexte = (chemin: number[], w: number) =>
	chemin.map((i) => `${Math.floor(i / w) + 1},${(i % w) + 1}`).join(' ');

const BASE: ReglagesTraverser = {
	colonnes: 3,
	lignes: 3,
	operations: ['+', '-', '×'],
	controles: [],
	detour: false
};

/** La salle 3 de la maquette, comptée à la main : 5 → 9 → 14 → 14 → 12 → 13 → 12 → 16 */
const MAQUETTE: GrilleTraverser = {
	colonnes: 3,
	lignes: 3,
	depart: 5,
	cible: 16,
	cases: ['+4', '-2', '+1', '+5', '%2', '-1', '*3', '%2', '+4'].map((c) => lireCodeCase(c)!),
	chemin: [
		[1, 1],
		[2, 1],
		[2, 2],
		[1, 2],
		[1, 3],
		[2, 3],
		[3, 3]
	].map(([ligne, col]) => ({ ligne, col }))
};
const ATTENDU = expectedTraverserAnswer(MAQUETTE);

// ----------------------------------------------------------------------------

describe('cases : code et texte', () => {
	it.each([
		['+4', '+ 4'],
		['-7', '− 7'],
		['*3', '× 3'],
		['*-3', '× (−3)'],
		['^2', 'au carré'],
		['>3', 'passe si > 3'],
		['<-4', 'passe si < −4'],
		['>=0', 'passe si ⩾ 0'],
		['<=7', 'passe si ⩽ 7'],
		['|2|5', 'passe si |x − 2| < 5'],
		['|-2|5', 'passe si |x + 2| < 5'],
		['|0|5', 'passe si |x| < 5'],
		['%2', 'passe si pair'],
		['%3', 'passe si multiple de 3']
	])('%s s’écrit « %s »', (code, texte) => {
		const c = lireCodeCase(code);
		expect(c).not.toBeNull();
		expect(ecrireCase(c!)).toBe(texte);
		expect(codeCase(c!)).toBe(code);
	});

	it.each(['', '4', '+', '+4x', '*', '^3', '%0', '|2', '|2|-5', '>', 'constructor'])(
		'code « %s » illisible',
		(code) => expect(lireCodeCase(code)).toBeNull()
	);
});

describe('juge', () => {
	const juge = (reponse: string) => traverserAnswerVerdict(reponse, ATTENDU);

	it('le bon chemin est juste', () => {
		expect(juge('1,1 2,1 2,2 1,2 1,3 2,3 3,3')).toEqual({ juste: true });
		expect(traverserSolutionAnswer(readExpectedTraverserAnswer(ATTENDU)!)).toBe(
			'1,1 2,1 2,2 1,2 1,3 2,3 3,3'
		);
	});

	it('mauvaise sortie : la valeur obtenue et la valeur demandée', () => {
		// 5 + 4 − 2 + 1 − 1 + 4 = 11
		expect(juge('1,1 1,2 1,3 2,3 3,3')).toEqual({
			juste: false,
			message: 'Tu sors avec 11, il fallait 16.',
			rang: 4
		});
	});

	it('contrôle non passé : la case et la valeur, même si le chemin s’arrête là', () => {
		// 5 + 4 − 2 = 7, impair
		const attendu = {
			juste: false,
			message: 'La case « passe si pair » bloque ton nombre : il vaut 7.',
			rang: 2
		};
		expect(juge('1,1 1,2 2,2 2,3 3,3')).toEqual(attendu);
		expect(juge('1,1 1,2 2,2')).toEqual(attendu);
	});

	it('chemin qui n’arrive pas à la sortie', () => {
		expect(juge('1,1 2,1')).toMatchObject({
			juste: false,
			message: 'Ton chemin n’arrive pas à la sortie.'
		});
	});

	it.each([
		['case sautée', '1,1 1,3 2,3 3,3'],
		['case prise deux fois', '1,1 1,2 1,1 2,1 3,1 3,2 3,3'],
		['ne part pas de l’entrée', '2,1 2,2 2,3 3,3'],
		['hors de la grille', '1,1 1,2 1,3 1,4'],
		['case 0', '0,1 1,1'],
		['illisible', 'bonjour'],
		['vide', ''],
		['continue après la sortie', '1,1 1,2 1,3 2,3 3,3 3,2']
	])('%s : faux, jamais une panne', (_, reponse) => {
		expect(juge(reponse).juste).toBe(false);
	});

	it.each([
		'',
		'{}',
		'null',
		'[]',
		'{"colonnes":3}',
		ATTENDU.replace('+4', '+z'),
		ATTENDU.slice(1)
	])('réponse attendue illisible : jamais juste (%#)', (attendu) => {
		expect(readExpectedTraverserAnswer(attendu)).toBeNull();
		expect(traverserAnswerVerdict('1,1 2,1 2,2 1,2 1,3 2,3 3,3', attendu).juste).toBe(false);
	});

	it('corrigé : la valeur après chaque case', () => {
		expect(calculDuChemin(MAQUETTE).map((p) => p.valeur)).toEqual([9, 14, 14, 12, 13, 12, 16]);
	});

	it('juge = force brute, sur tous les chemins de 60 grilles', () => {
		for (let graine = 1; graine <= 60; graine++) {
			const g = tirerTraverser(
				{ ...BASE, operations: ['+', '-', '×', 'carré'], controles: ['comparaison', 'multiple'] },
				graine
			)!;
			const attendu = expectedTraverserAnswer(g);
			for (const c of brute(g)) {
				const verdict = traverserAnswerVerdict(enTexte(c.chemin, g.colonnes), attendu);
				expect(verdict.juste).toBe(c.passe && c.x === g.cible);
			}
		}
	});
});

describe('tirage', () => {
	const REGLAGES: [string, ReglagesTraverser][] = [
		['3 x 3 sans contrôle', BASE],
		['2 x 2 sans contrôle', { ...BASE, colonnes: 2, lignes: 2 }],
		['3 x 3, comparaison', { ...BASE, controles: ['comparaison'] }],
		[
			'3 x 3, distance, carré',
			{ ...BASE, operations: ['+', '-', '×', 'carré'], controles: ['distance'] }
		],
		['4 x 3, multiple, détour', { ...BASE, colonnes: 4, controles: ['multiple'], detour: true }],
		[
			'4 x 3, distance, carré (2de)',
			{
				...BASE,
				colonnes: 4,
				operations: ['+', '-', '×', 'carré'],
				controles: ['distance']
			}
		],
		// Le réglage où le moins de tirages conviennent
		[
			'3 x 3, + × carré, distance, détour',
			{ ...BASE, operations: ['+', '×', 'carré'], controles: ['distance'], detour: true }
		],
		[
			'4 x 4, tout',
			{
				colonnes: 4,
				lignes: 4,
				operations: ['+', '-', '×', 'carré'],
				controles: ['comparaison', 'distance', 'multiple'],
				detour: true
			}
		]
	];

	it.each(REGLAGES)('%s : règles tenues sur 60 graines (force brute)', (_, r) => {
		for (let graine = 1; graine <= 60; graine++) {
			const g = tirerTraverser(r, graine);
			expect(g).not.toBeNull();
			const chemins = brute(g!);
			const justes = chemins.filter((c) => c.passe && c.x === g!.cible);
			// Une seule solution, celle de la grille
			expect(justes).toHaveLength(1);
			expect(enTexte(justes[0].chemin, r.colonnes)).toBe(
				g!.chemin.map((c) => `${c.ligne},${c.col}`).join(' ')
			);
			expect(justes[0].plusLoin).toBeLessThanOrEqual(100);
			// Ailleurs aussi, impasses comprises, on calcule de tête (David, 2026-12-26)
			expect(plusLoinPartout(g!)).toBeLessThanOrEqual(200);
			expect(g!.cible).not.toBe(g!.depart);
			expect(g!.depart).not.toBe(0);
			const codes = g!.cases.map(codeCase);
			// Jamais une case qui ne fait rien, deux carrés au plus
			for (const code of codes) expect(['+0', '-0', '*0', '*1']).not.toContain(code);
			expect(codes.filter((c) => c === '^2').length).toBeLessThanOrEqual(2);
			const controles = codes.filter((c) => /^[<>|%]/.test(c));
			if (r.controles.length === 0) expect(controles).toHaveLength(0);
			else {
				// Un contrôle sert : sans eux, un autre chemin donnerait aussi la valeur demandée
				expect(chemins.some((c) => !c.passe && c.x === g!.cible)).toBe(true);
				// Le bon chemin en traverse un (David, 2026-12-26)
				expect(justes[0].chemin.some((i) => /^[<>|%]/.test(codes[i]))).toBe(true);
				// Jamais dès l'entrée
				expect(codes[0]).not.toMatch(/^[<>|%]/);
			}
			if (r.detour) {
				expect(g!.chemin.length).toBeGreaterThan(r.colonnes + r.lignes - 1);
			}
		}
	});

	it('n’emploie que les opérations et les contrôles choisis', () => {
		for (let graine = 1; graine <= 40; graine++) {
			const plus = tirerTraverser({ ...BASE, operations: ['+'] }, graine)!;
			for (const c of plus.cases) expect(codeCase(c)).toMatch(/^\+\d+$/);
			const dist = tirerTraverser({ ...BASE, controles: ['distance'] }, graine)!;
			for (const c of dist.cases) expect(codeCase(c)).not.toMatch(/^[<>%^]/);
		}
	});

	it('même graine, même grille ; graines différentes, grilles différentes', () => {
		expect(tirerTraverser(BASE, 7)).toEqual(tirerTraverser(BASE, 7));
		const textes = new Set(
			Array.from({ length: 30 }, (_, i) => JSON.stringify(tirerTraverser(BASE, i + 1)))
		);
		expect(textes.size).toBeGreaterThan(28);
	});
});
