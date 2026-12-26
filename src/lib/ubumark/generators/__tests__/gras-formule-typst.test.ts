/**
 * Formule écrite dans du gras, au PDF (V401) : en gras elle aussi, signes compris.
 * Elle restait maigre, si bien que le résultat mis en valeur ressortait le moins.
 */
import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst, processTableCellContent } from '#lib/ubumark/generators/typst-generator.ts';

const gras = (formule: string) =>
	`#{ show math.equation: set text(weight: "bold"); math.bold($${formule}$) };`;
const typst = (markdown: string) => generateTypst(parseMarkdown(markdown));

describe('formule dans du gras (V401)', () => {
	it('au bout du texte gras', () => {
		expect(typst('**le volume est divisé par $27$**.')).toContain(
			`*le volume est divisé par *${gras('27')}.`
		);
	});

	it('conclusion faite d’une seule formule', () => {
		expect(typst('Donc **$P=G$**.')).toContain(`Donc ${gras('P=G')}.`);
	});

	it('écriture maison `~…~`', () => {
		expect(typst('Donc **~27~**.')).toContain(gras('27'));
	});

	it('cellule de tableau : gras autour d’un texte coloré qui contient une formule', () => {
		const regle = '#strong[#show math.equation: set text(weight: "bold");';
		expect(processTableCellContent('**[$x$]{.orange}**')).toContain(regle);
		expect(processTableCellContent('**[a]{.orange}** $x$')).not.toContain(regle);
	});

	it('hors du gras : rien ne change', () => {
		const sortie = typst('**Oui** : $P=G$ et *$27$*.');
		expect(sortie).toContain('$P=G$');
		expect(sortie).not.toContain('math.bold');
	});
});
