/**
 * Série d'automatismes : gestes d'école et de collège (outil 112, lot `serie-gestes-ecole`)
 * ========================================================================================
 *
 * Phase 0 validée par David le 2026-12-01 (`docs/wip/outil-serie-gestes-ecole-progress.md`) :
 * à l'énoncé le dessin sans la réponse, au corrigé la réponse dessinée.
 * - Opération posée (```operation) : carreaux du résultat vides ; corrigé `cases: aucune`
 *   (l'opération toute écrite). Une case, deux pour une division euclidienne.
 * - Partage à colorier (```partage, `colorier:`) : figure vide ; corrigé `gris: N` (les
 *   bonnes parts coloriées).
 * - Collection, monnaie à construire (`construire:`) : réserve et cadre vide ; corrigé
 *   « Une réponse possible : » et la réponse au moins d'objets, dessinée.
 * - Patron, cubes à geste : à compléter ; corrigé `solution: oui` (résolu).
 * Refusé, message à l'appui : bloc en retrait ou cité.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '../serie-automatismes';
import { parseOperationContent } from '#lib/ubumark/parser/operation-parser.ts';
import { parsePartageContent } from '#lib/ubumark/parser/partage-parser.ts';
import { parseCollectionContent } from '#lib/ubumark/parser/collection-parser.ts';
import { parseMonnaieContent } from '#lib/ubumark/parser/monnaie-parser.ts';
import { parseEspaceContent } from '#lib/ubumark/parser/espace-parser.ts';
import { toCents } from '#lib/ubumark/utils/monnaie-valeurs.ts';

/** Un modèle d'une variation, énoncé donné */
function modele(id: string, statement: string) {
	return {
		id,
		title: 't',
		grades: ['CM1'],
		level: 1,
		status: 'draft',
		variations: [{ statement, variables: [{ name: 'a', expression: '3' }] }]
	} as unknown as QuestionTemplate;
}

const bloc = (type: string, ...lignes: string[]) => ['```' + type, ...lignes, '```'].join('\n');
const cite = (texte: string) => `> ${texte.split('\n').join('\n> ')}`;

const modeles = new Map(
	[
		modele('addition', `Pose et calcule.\n\n${bloc('operation', 'calcul: 347 + 85')}`),
		modele(
			'addition-a-placer',
			`Place les nombres, puis calcule.\n\n${bloc('operation', 'calcul: 1245 + 87', 'placer: oui')}`
		),
		modele('division', `Pose et calcule.\n\n${bloc('operation', 'calcul: 87 ÷ 4')}`),
		modele(
			'partage',
			`Colorie les trois quarts.\n\n${bloc('partage', 'forme: bande 8', 'colorier: 3/4')}`
		),
		modele('collection', `Construis 34.\n\n${bloc('collection', 'construire: 34')}`),
		modele('collection-grande', `Construis 1 205.\n\n${bloc('collection', 'construire: 1205')}`),
		modele('monnaie', `Pose 3,45 €.\n\n${bloc('monnaie', 'construire: 3,45')}`),
		modele(
			'monnaie-reserve',
			`Pose 60 c.\n\n${bloc('monnaie', 'construire: 60c', 'réserve: 1 50c 20c')}`
		),
		modele(
			'cubes',
			`Dessine la vue de face.\n\n${bloc('cubes', 'hauteurs: 2 1 1 / 1 0 1', 'dessiner: face')}`
		),
		modele('patron', `Complète le patron.\n\n${bloc('patron', 'solide: cube', 'completer: 5')}`),
		modele(
			'exemple-resolu',
			`Exemple :\n\n${bloc('operation', 'calcul: 12 + 5', 'cases: aucune')}\n\nÀ toi :\n\n${bloc('operation', 'calcul: 347 + 85')}`
		),
		modele('operation-citee', `Pose.\n\n${cite(bloc('operation', 'calcul: 12 + 5'))}`),
		modele('collection-citee', `Construis.\n\n${cite(bloc('collection', 'construire: 34'))}`)
	].map((t) => [t.id, t])
);

/** Corps du premier bloc ```<type> d'un texte (retrait de la liste numérotée retiré) */
function corps(texte: string, type: string): string {
	const m = new RegExp('```' + type + '\\n([\\s\\S]*?)\\n\\s*```').exec(texte);
	if (!m) throw new Error(`pas de bloc ${type}`);
	return m[1]
		.split('\n')
		.map((l) => l.replace(/^ {3}/, ''))
		.join('\n');
}

const serie = (templateId: string) => buildSerie(modeles, [{ templateId, seed: 1 }]);

describe('buildSerie — opération posée', () => {
	it('énoncé : carreaux vides, sans case ; corrigé : cases: aucune', () => {
		const s = serie('addition');
		expect(s.statement).not.toMatch(/case:|cases:/);
		const enonce = parseOperationContent(corps(s.statement, 'operation'));
		expect(enonce.errors).toEqual([]);
		expect(enonce.spec?.cells).toBe('résultat');

		expect(s.solution).not.toMatch(/case:/);
		const corrige = parseOperationContent(corps(s.solution, 'operation'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.cells).toBe('aucune');
	});

	it('nombres à placer (outil 119) : énoncé à placer ; corrigé bien posé, sans placer:', () => {
		const s = serie('addition-a-placer');
		expect(parseOperationContent(corps(s.statement, 'operation')).spec?.placer).toBe(true);
		const corrige = parseOperationContent(corps(s.solution, 'operation'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.cells).toBe('aucune');
		expect(corrige.spec?.placer).toBeUndefined();
	});

	it('division euclidienne : deux cases (quotient et reste), un seul bloc', () => {
		const s = serie('division');
		expect(parseOperationContent(corps(s.solution, 'operation')).spec?.cells).toBe('aucune');
	});

	it('exemple déjà résolu (cases: aucune) : gardé tel quel, sans case', () => {
		const s = serie('exemple-resolu');
		expect(s.statement).toContain('calcul: 12 + 5\n   cases: aucune');
		expect(s.solution.match(/cases: aucune/g)).toHaveLength(2);
	});

	it('opération en retrait ou citée : refusée, message à l’appui', () => {
		expect(() => serie('operation-citee')).toThrow(/en retrait ou cit|génération en échec/);
	});
});

describe('buildSerie — partage à colorier', () => {
	it('énoncé : la figure à colorier, sans case ; corrigé : les bonnes parts en gris', () => {
		const s = serie('partage');
		expect(s.statement).not.toMatch(/case:|gris:/);
		const enonce = parsePartageContent(corps(s.statement, 'partage'));
		expect(enonce.errors).toEqual([]);
		expect(enonce.spec?.colorier).toBeDefined();

		expect(s.solution).not.toMatch(/case:|colorier:/);
		const corrige = parsePartageContent(corps(s.solution, 'partage'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.gray).toEqual([1, 2, 3, 4, 5, 6]);
	});
});

describe('buildSerie — collection à construire', () => {
	it('énoncé : le plan vide ; corrigé : « Une réponse possible » et 3 barres, 4 cubes', () => {
		const s = serie('collection');
		expect(s.statement).not.toMatch(/case:|Une réponse possible/);
		expect(parseCollectionContent(corps(s.statement, 'collection')).spec?.build).toBe(34);

		expect(s.solution).toContain('Une réponse possible');
		expect(s.solution).not.toMatch(/case:|construire:/);
		const corrige = parseCollectionContent(corps(s.solution, 'collection'));
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.build).toBeUndefined();
		expect(corrige.spec?.sets).toEqual([{ thousands: 0, hundreds: 0, tens: 3, units: 4 }]);
	});

	it('grand nombre : gros cubes, plaques, barres et cubes', () => {
		const corrige = parseCollectionContent(
			corps(serie('collection-grande').solution, 'collection')
		);
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.sets).toEqual([{ thousands: 1, hundreds: 2, tens: 0, units: 5 }]);
	});

	it('collection en retrait ou citée : refusée, message à l’appui', () => {
		expect(() => serie('collection-citee')).toThrow(/en retrait ou cit|génération en échec/);
	});
});

describe('buildSerie — monnaie à construire', () => {
	/** Total d'un ensemble, en centimes */
	const total = (texte: string) => {
		const node = parseMonnaieContent(corps(texte, 'monnaie'));
		expect(node.errors).toEqual([]);
		const [set] = node.spec?.sets ?? [];
		return [...set.notes, ...set.coins].reduce((s, v) => s + toCents(v), 0);
	};

	it('énoncé : le plan vide ; corrigé : 2 € + 1 € + 20 c + 20 c + 5 c', () => {
		const s = serie('monnaie');
		expect(s.statement).not.toMatch(/case:|Une réponse possible/);
		expect(s.solution).toContain('Une réponse possible');
		expect(s.solution).not.toMatch(/case:|construire:|réserve:/);
		expect(total(s.solution)).toBe(345);
		const [set] = parseMonnaieContent(corps(s.solution, 'monnaie')).spec?.sets ?? [];
		expect(set.notes).toEqual([]);
		expect(set.coins).toEqual([2, 1, 0.2, 0.2, 0.05]);
	});

	it('réserve imposée : la réponse n’emploie que ses coupures (60 c sans pièce de 10 c)', () => {
		const s = serie('monnaie-reserve');
		expect(total(s.solution)).toBe(60);
		const [set] = parseMonnaieContent(corps(s.solution, 'monnaie')).spec?.sets ?? [];
		expect(set.coins).toEqual([0.2, 0.2, 0.2]);
	});
});

describe('buildSerie — patron et cubes à geste', () => {
	it('cubes : énoncé sans case ; corrigé solution: oui', () => {
		const s = serie('cubes');
		expect(s.statement).not.toMatch(/case:|solution:/);
		const corrige = parseEspaceContent(corps(s.solution, 'cubes'), 'cubes');
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.kind === 'cubes' && corrige.spec.solution).toBe(true);
	});

	it('patron : énoncé sans case ; corrigé solution: oui', () => {
		const s = serie('patron');
		expect(s.statement).not.toMatch(/case:|solution:/);
		const corrige = parseEspaceContent(corps(s.solution, 'patron'), 'patron');
		expect(corrige.errors).toEqual([]);
		expect(corrige.spec?.kind === 'patron' && corrige.spec.solution).toBe(true);
	});
});
