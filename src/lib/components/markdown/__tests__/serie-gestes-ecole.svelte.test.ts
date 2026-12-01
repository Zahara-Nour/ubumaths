/**
 * Série d'automatismes à l'écran : gestes d'école et de collège (outil 112)
 * =========================================================================
 *
 * L'énoncé et le corrigé figés (`buildSerie`) passent par le rendu de l'écran : chaque
 * bloc se dessine sans erreur ; au corrigé, l'assemblage et le patron (`solution: oui`)
 * montrent la réponse (cases coloriées, faces posées), absente de l'énoncé.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import MarkdownRenderer from '../MarkdownRenderer.svelte';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { buildSerie } from '#lib/worksheets/serie-automatismes.ts';

const bloc = (type: string, ...lignes: string[]) => ['```' + type, ...lignes, '```'].join('\n');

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

const MODELES = [
	modele('addition', `Pose et calcule.\n\n${bloc('operation', 'calcul: 347 + 85')}`),
	modele('partage', `Colorie.\n\n${bloc('partage', 'forme: bande 8', 'colorier: 3/4')}`),
	modele('collection', `Construis 34.\n\n${bloc('collection', 'construire: 34')}`),
	modele('monnaie', `Pose 3,45 €.\n\n${bloc('monnaie', 'construire: 3,45')}`),
	modele('cubes', `Vue de face.\n\n${bloc('cubes', 'hauteurs: 2 1 1 / 1 0 1', 'dessiner: face')}`),
	modele('patron', `Complète.\n\n${bloc('patron', 'solide: cube', 'completer: 5')}`)
];

const serie = buildSerie(
	new Map(MODELES.map((t) => [t.id, t])),
	MODELES.map((t) => ({ templateId: t.id, seed: 1 }))
);

async function rendu(content: string): Promise<HTMLElement> {
	const screen = await render(MarkdownRenderer, { props: { content } });
	const el = screen.container as HTMLElement;
	await expect.poll(() => el.querySelectorAll('svg').length).toBeGreaterThan(5);
	return el;
}

/** Le texte d'erreur d'un bloc illisible (« Ligne 1 : … », « indisponible ») */
const ERREUR = /Ligne \d+ :|indisponible/i;

describe('série d’automatismes — gestes d’école à l’écran', () => {
	it('énoncé : chaque bloc dessiné, sans erreur ni réponse', async () => {
		const el = await rendu(serie.statement);
		expect(el.textContent).not.toMatch(ERREUR);
		expect(el.textContent).not.toContain('Une réponse possible');
		// Opération : le résultat n'est pas écrit
		expect(el.textContent).not.toContain('432');
	});

	it('corrigé : la réponse dessinée, sans erreur', async () => {
		const el = await rendu(serie.solution);
		expect(el.textContent).not.toMatch(ERREUR);
		expect(el.textContent?.match(/Une réponse possible/g)).toHaveLength(2);
		// Opération toute écrite : 347 + 85 = 432
		expect(el.textContent?.replace(/\s/g, '')).toContain('432');
	});

	it('assemblage et patron : le corrigé diffère de l’énoncé (la réponse est montrée)', async () => {
		const espaces = async (content: string) => {
			const el = await rendu(content);
			const geste = (selecteur: string) => el.querySelector(selecteur)?.innerHTML ?? null;
			return [geste('.cubes-geste'), geste('.patron-geste')];
		};
		const enonce = await espaces(serie.statement);
		const corrige = await espaces(serie.solution);
		// Les deux gestes sont bien rendus, et chacun change au corrigé
		for (const k of [0, 1]) {
			expect(enonce[k]).not.toBeNull();
			expect(corrige[k]).not.toBeNull();
			expect(corrige[k]).not.toBe(enonce[k]);
		}
	});
});
