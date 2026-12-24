/**
 * Chapeau des angles (écart V362) : garde de `patches/mathlive-0.111.4.patch`.
 *
 * MathLive poussait un accent étirable (`\widehat`, `\widetilde`, `\overarc`) d'une demi-largeur
 * vers la droite. Même correction que arnog/mathlive#3184. Rouge = le patch n'est plus appliqué :
 * le refaire, ou le retirer si la version installée contient la correction.
 */
import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { convertLatexToMarkup } from 'mathlive';

const MARGE_DU_CHAPEAU = /class="ML__center" style="[^"]*margin-left:/;

describe('accents étirables de MathLive', () => {
	it.each(['\\widehat', '\\widetilde', '\\overarc'])('%s couvre toute sa base', (commande) => {
		const markup = convertLatexToMarkup(`${commande}{ABC}`);
		expect(markup).toContain('<svg width="100%"');
		expect(markup).not.toMatch(MARGE_DU_CHAPEAU);
	});

	it('un accent simple reste centré', () => {
		expect(convertLatexToMarkup('\\hat{A}')).toMatch(MARGE_DU_CHAPEAU);
	});

	// Le test ci-dessus ne lit que le fichier du rendu serveur ; le navigateur charge les deux autres
	it.each(['mathlive.mjs', 'mathlive.min.mjs', 'mathlive-ssr.min.mjs'])(
		'%s porte la correction',
		(fichier) => {
			const code = readFileSync(`node_modules/mathlive/${fichier}`, 'utf-8');
			expect(code).toMatch(/\(this\.svgAccent \? 0 : \(|\(this\.svgAccent\?0:\(/);
		}
	);
});
