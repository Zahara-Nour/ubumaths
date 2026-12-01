/**
 * Série d'automatismes : étiquettes à ranger (outil 24, PR 2, `docs/wip/outil-corrige-pdf-progress.md`)
 * ===================================================================================================
 *
 * Phase 0 validée le 2026-12-01 : démonstration à remettre en ordre (`signe: aucun`) → à
 * l'énoncé, les étapes mélangées repérées par une lettre et « Ordre : …… → …… » ; au
 * corrigé, « Ordre : B → A → C » puis la démonstration dans l'ordre, chaque étape avec sa
 * lettre. Rangement croissant ou décroissant : le bloc sans `case:` à l'énoncé (le PDF
 * dessine étiquettes et places), la suite rangée au corrigé. Une case par étiquette.
 */
import { describe, it, expect } from 'vitest';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '../serie-automatismes';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';

function modele(id: string, statement: string, blanks?: unknown[]): QuestionTemplate {
	return {
		id,
		title: 't',
		grades: ['1_SPE'],
		level: 1,
		status: 'draft',
		variations: [{ statement, ...(blanks ? { blanks } : {}) }]
	} as unknown as QuestionTemplate;
}

const ETAPES = ['première étape', 'deuxième étape', 'troisième étape', 'quatrième étape'];

const demo = modele(
	'demo',
	[
		'Remets les étapes dans l’ordre.',
		'',
		'```ranger',
		'signe: aucun',
		...ETAPES.map((e) => `- ${e}`),
		'```'
	].join('\n')
);
const croissant = modele(
	'croissant',
	['Range dans l’ordre croissant.', '', '```ranger', '- $2$', '- $5$', '- $9$', '```'].join('\n')
);
const decroissant = modele(
	'decroissant',
	['Range.', '', '```ranger', 'signe: >', '- $9$', '- $5$', '- $2$', '```'].join('\n')
);
const avecCase = modele(
	'avec-case',
	['Calcule $1+1=?$.', '', '```ranger', 'signe: aucun', ...ETAPES.map((e) => `- ${e}`), '```'].join(
		'\n'
	),
	[{ expectedAnswer: '2' }]
);
const enRetrait = modele(
	'en-retrait',
	['> ```ranger', '> signe: aucun', ...ETAPES.map((e) => `> - ${e}`), '> ```'].join('\n')
);
// Bloc collé au texte, avant et après : le remplacement ne doit pas s'y souder
const colle = modele(
	'colle',
	[
		'Remets dans l’ordre.',
		'```ranger',
		'signe: aucun',
		...ETAPES.map((e) => `- ${e}`),
		'```',
		'Fin du texte.'
	].join('\n')
);
const modeles = new Map(
	[demo, croissant, decroissant, avecCase, enRetrait, colle].map((t) => [t.id, t])
);

/** Lettre de chaque étape à l'énoncé : « - **B.** deuxième étape » → { 'deuxième étape': 'B' } */
function lettresDe(enonce: string): Map<string, string> {
	const lettres = new Map<string, string>();
	for (const [, lettre, etape] of enonce.matchAll(/- \*\*([A-H])\.\*\* (.+)$/gm)) {
		lettres.set(etape.trim(), lettre);
	}
	return lettres;
}

describe('buildSerie — démonstration à remettre en ordre', () => {
	it('énoncé : étapes mélangées repérées par une lettre, ligne « Ordre » à remplir', () => {
		const serie = buildSerie(modeles, [{ templateId: 'demo', seed: 1 }]);
		// Aucune clôture laissée : le PDF imprimerait des guillemets
		expect(serie.statement).not.toContain('```');
		expect(serie.statement).not.toMatch(/case:/);
		const lettres = lettresDe(serie.statement);
		expect([...lettres.keys()].sort()).toEqual([...ETAPES].sort());
		expect([...lettres.values()].sort()).toEqual(['A', 'B', 'C', 'D']);
		// Jamais déjà rangées : l'étape A n'est pas la première
		expect(lettres.get(ETAPES[0]) === 'A' && lettres.get(ETAPES[1]) === 'B').toBe(false);
		expect(serie.statement).toContain('Ordre : …… → …… → …… → ……');
	});

	it.each([1, 2, 3, 4, 5, 6, 7, 8])(
		'corrigé (graine %i) : l’ordre des lettres, puis la démonstration dans l’ordre',
		(seed) => {
			const serie = buildSerie(modeles, [{ templateId: 'demo', seed }]);
			const lettres = lettresDe(serie.statement);
			const ordre = ETAPES.map((e) => lettres.get(e));
			expect(serie.solution).toContain(`Ordre : ${ordre.join(' → ')}`);
			ETAPES.forEach((e, k) => {
				expect(serie.solution).toMatch(new RegExp(`${k + 1}\\. \\*\\*${ordre[k]}\\.\\*\\* ${e}`));
			});
		}
	);

	it('bloc collé au texte : lignes vides autour du remplacement', () => {
		const serie = buildSerie(modeles, [{ templateId: 'colle', seed: 1 }]);
		// L'item de liste de la série met 3 espaces de retrait : une ligne vide = rien que des espaces
		expect(serie.statement).toMatch(/ordre\.\n\s*\n\s*- \*\*A\./);
		expect(serie.statement).toMatch(/Ordre : [^\n]*\n\s*\n\s*Fin du texte\./);
		expect(serie.solution).toMatch(/ordre\.\n\s*\n\s*Ordre : /);
		expect(serie.solution).toMatch(/\*\* [^\n]*\n\s*\n\s*Fin du texte\./);
	});

	it('corrigé : aucune clôture de bloc laissée', () => {
		const serie = buildSerie(modeles, [{ templateId: 'demo', seed: 1 }]);
		expect(serie.solution).not.toContain('```');
	});

	it('le PDF de l’énoncé écrit les étapes et la ligne « Ordre », sans bloc ranger', () => {
		const serie = buildSerie(modeles, [{ templateId: 'demo', seed: 1 }]);
		const typst = generateTypst(parseMarkdown(serie.statement));
		expect(typst).toContain('deuxième étape');
		expect(typst).toContain('Ordre');
		expect(typst).not.toContain('ranger-etape');
	});

	it('avec une autre case : les cases comptent ensemble', () => {
		const serie = buildSerie(modeles, [{ templateId: 'avec-case', seed: 1 }]);
		// La case de calcul garde sa réponse à sa place, les étiquettes prennent les suivantes
		expect(serie.solution).toContain('1 + 1 = \\mathbf{2}');
		expect(serie.solution).toMatch(/Ordre : [A-D] → [A-D] → [A-D] → [A-D]/);
	});

	it('bloc en retrait ou cité → série refusée, message à l’appui', () => {
		expect(() => buildSerie(modeles, [{ templateId: 'en-retrait', seed: 1 }])).toThrow(
			/en-retrait/
		);
	});
});

describe('buildSerie — étiquettes à ranger dans l’ordre', () => {
	it('croissant : le bloc sans case à l’énoncé, la suite rangée au corrigé', () => {
		const serie = buildSerie(modeles, [{ templateId: 'croissant', seed: 1 }]);
		expect(serie.statement).toContain('```ranger');
		expect(serie.statement).not.toMatch(/case:/);
		expect(serie.solution).not.toContain('```');
		expect(serie.solution).toContain('$2$ < $5$ < $9$');
		// Le PDF dessine les étiquettes et les places
		expect(generateTypst(parseMarkdown(serie.statement))).toContain('ranger-place');
	});

	it('décroissant : la suite rangée avec >', () => {
		const serie = buildSerie(modeles, [{ templateId: 'decroissant', seed: 1 }]);
		expect(serie.solution).toContain('$9$ > $5$ > $2$');
	});
});
