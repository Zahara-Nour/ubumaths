/**
 * Catalogue des pastilles `[[point:` — chantier `cahier-de-texte`, PR 3 (2026-12-08)
 *
 * N1 : chapitres cités d'abord, puis le niveau, puis les automatismes ; L1 : un
 * point déjà apporté par une ressource est marqué ; L2 : un archivé n'est pas
 * proposé ; N2 : intitulé coupé à 40 caractères.
 */
import { describe, it, expect } from 'vitest';
import {
	pointLabelParts,
	pointSuggestions,
	shortPointLabel,
	type PointCatalog
} from '../point-catalog';

const P_TANGENTE = '11111111-1111-4111-8111-111111111111';
const P_DERIVEE = '22222222-2222-4222-8222-222222222222';
const P_ARCHIVE = '33333333-3333-4333-8333-333333333333';
const P_CALCUL = '44444444-4444-4444-8444-444444444444';
const CHAPITRE = '55555555-5555-4555-8555-555555555555';

const CATALOG: PointCatalog = {
	points: [
		{
			id: P_DERIVEE,
			name: 'Nombre dérivé',
			archived: false,
			group: 'niveau',
			notion: 'Dérivation'
		},
		{
			id: P_TANGENTE,
			name: 'Équation de la tangente',
			archived: false,
			group: 'niveau',
			notion: 'Dérivation'
		},
		{ id: P_ARCHIVE, name: 'Tangente ancienne', archived: true, group: 'niveau', notion: 'X' },
		{ id: P_CALCUL, name: 'Calcul littéral', archived: false, group: 'automatismes', notion: 'Y' },
		// Même point aux deux endroits : proposé une fois
		{ id: P_DERIVEE, name: 'Nombre dérivé', archived: false, group: 'automatismes', notion: 'Y' }
	],
	chapterPoints: { [CHAPITRE]: [P_TANGENTE] },
	autoPointIds: [P_DERIVEE]
};

describe('pointSuggestions', () => {
	it('chapitres cités d’abord, puis programme, puis automatismes, sans doublon ni archivé', () => {
		const items = pointSuggestions(CATALOG, '', [CHAPITRE]);
		expect(items.map((i) => [i.group, i.label])).toEqual([
			['Chapitres cités', 'Équation de la tangente'],
			['Programme', 'Nombre dérivé'],
			['Automatismes', 'Calcul littéral']
		]);
	});

	it('sans chapitre cité : programme puis automatismes', () => {
		expect(pointSuggestions(CATALOG, '', []).map((i) => i.group)).toEqual([
			'Programme',
			'Programme',
			'Automatismes'
		]);
	});

	it('filtre sur l’intitulé, accents et casse ignorés', () => {
		expect(pointSuggestions(CATALOG, 'EQUA', []).map((i) => i.label)).toEqual([
			'Équation de la tangente'
		]);
	});

	it('un point déjà apporté par une ressource est marqué (L1)', () => {
		const derivee = pointSuggestions(CATALOG, 'dérivé', []).find(
			(i) => i.label === 'Nombre dérivé'
		);
		expect(derivee?.description).toBe('Déjà vu par une ressource citée');
	});

	it('insère la pastille complète : identifiant et repère sans `]` ni `|`', () => {
		const catalog: PointCatalog = {
			...CATALOG,
			points: [{ id: P_CALCUL, name: 'f|g [x]', archived: false, group: 'niveau', notion: '' }]
		};
		expect(pointSuggestions(catalog, '', [])[0].id).toBe(`[[point:${P_CALCUL}|f g x]]`);
	});
});

describe('shortPointLabel', () => {
	it('court : inchangé', () => {
		expect(shortPointLabel('Nombre dérivé')).toBe('Nombre dérivé');
	});

	it('long : 40 caractères au plus, le début et la fin de l’intitulé (D52)', () => {
		const label = shortPointLabel('Déterminer une équation réduite de la tangente à une courbe');
		expect(label.length).toBeLessThanOrEqual(40);
		expect(label.startsWith('Déterminer une équation')).toBe(true);
		expect(label).toContain('…');
		expect(label.endsWith('à une courbe')).toBe(true);
	});

	it('D52 : deux intitulés au même début donnent deux pastilles différentes', () => {
		const debut = 'Succession de deux épreuves indépendantes : représentation par ';
		const arbre = shortPointLabel(`${debut}un arbre`);
		const tableau = shortPointLabel(`${debut}un tableau`);
		expect(arbre).not.toBe(tableau);
		expect(arbre.endsWith('par un arbre')).toBe(true);
		expect(tableau.endsWith('par un tableau')).toBe(true);
	});

	it('D52 : la fin gardée commence à un mot entier', () => {
		const label = shortPointLabel('Déterminer une équation réduite de la tangente à une courbe');
		const fin = label.slice(label.indexOf('…') + 1).trim();
		expect('Déterminer une équation réduite de la tangente à une courbe'.split(' ')).toContain(
			fin.split(' ')[0]
		);
	});
});

describe('pointLabelParts — formules de l’intitulé (V277)', () => {
	it('sépare le texte et les formules, sans les dollars', () => {
		const parts = pointLabelParts('Notations : $u(n)$, $u_n$, $(u(n))$, $(u_n)$');
		expect(parts.filter((p) => p.kind === 'math').map((p) => p.latex)).toEqual([
			'u(n)',
			'u_n',
			'(u(n))',
			'(u_n)'
		]);
		expect(parts.some((p) => p.kind === 'text' && p.text.includes('$'))).toBe(false);
	});

	it('une formule compte pour ce qu’elle montre : l’intitulé court n’est pas coupé', () => {
		const parts = pointLabelParts('Notations : $u(n)$, $u_n$, $(u(n))$, $(u_n)$');
		expect(parts.some((p) => p.kind === 'text' && p.text.includes('…'))).toBe(false);
	});

	it('ne coupe jamais au milieu d’une formule', () => {
		const formules = ['\\dfrac{a}{b}', 'x \\mapsto f(x)', '\\lim_{x \\to +\\infty} f(x)'];
		const nom = `Calculer $${formules[0]}$ puis étudier la fonction $${formules[1]}$ et sa limite $${formules[2]}$ en détail`;
		for (const part of pointLabelParts(nom)) {
			if (part.kind === 'math') expect(formules).toContain(part.latex);
		}
		expect(pointLabelParts(nom).some((p) => p.kind === 'text' && p.text.includes('…'))).toBe(true);
	});

	it('un dollar seul reste du texte', () => {
		expect(pointLabelParts('Prix en $')).toEqual([{ kind: 'text', text: 'Prix en $' }]);
	});

	it('des dollars entourés d’espaces restent du texte', () => {
		expect(pointLabelParts('Prix 5 $ et 6 $ par élève')).toEqual([
			{ kind: 'text', text: 'Prix 5 $ et 6 $ par élève' }
		]);
	});

	const LONGUE = '\\dfrac{a_1+a_2+a_3+a_4+a_5+a_6}{b_1+b_2+b_3+b_4+b_5+b_6+b_7+b_8}';

	it('une première formule trop longue est gardée entière, jamais perdue', () => {
		const parts = pointLabelParts(`$${LONGUE}$ et encore du texte pour dépasser la limite`);
		expect(parts[0]).toEqual({ kind: 'math', latex: LONGUE });
	});

	it('un intitulé fait d’une seule longue formule : la formule, sans « … »', () => {
		expect(pointLabelParts(`$${LONGUE}$`)).toEqual([{ kind: 'math', latex: LONGUE }]);
	});
});
