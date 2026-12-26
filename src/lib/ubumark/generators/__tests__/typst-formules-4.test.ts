/**
 * Formules justes à l'écran, fausses au PDF (lot « typst-formules-4 », écarts V412 et V414).
 * Comportements validés par David le 2026-12-26. La compilation réelle est vérifiée par
 * `typst-formules-3-compilation.test.ts`.
 */
import { describe, expect, it } from 'vitest';
import { convertLatexToTypstMath } from '#lib/ubumark/generators/typst-generator.ts';

describe('V414 : `\\!`, espace négative', () => {
	it.each([
		['P\\!\\left(A\\right)', 'P #h(-1em/6) (A)'],
		['a\\!b', 'a #h(-1em/6) b'],
		['\\int\\!f(x)\\,dx', 'integral #h(-1em/6) f(x) thin dif x']
	])('%s → %s', (latex, attendu) => {
		expect(convertLatexToTypstMath(latex).replace(/ +/g, ' ')).toBe(attendu);
	});
});

describe('V412 : un d en exposant ou en indice est une lettre, pas une différentielle', () => {
	it.each([
		['\\int_c^d f(x)\\,dx', 'integral_c^d f(x) thin dif x'],
		['\\int_c^d f(x)\\,\\mathrm{d}x', 'integral_c^d f(x) thin dif x'],
		['\\int_c^d x\\,dx', 'integral_c^d x thin dif x'],
		['\\int_c^ d x\\,dx', 'integral_c^ d x thin dif x'],
		['\\int_d^e x\\,dx', 'integral_d^e x thin dif x'],
		['u_d x', 'u_d x'],
		// Avec accolades : déjà juste, ne change pas
		['\\int_{c}^{d} f(x)\\,dx', 'integral_(c)^(d) f(x) thin dif x'],
		// Le d de la différentielle reste droit, y compris juste après une borne
		['\\int_0^1 dx', 'integral_0^1 dif x']
	])('%s → %s', (latex, attendu) => {
		expect(convertLatexToTypstMath(latex).replace(/ +/g, ' ')).toBe(attendu);
	});
});
