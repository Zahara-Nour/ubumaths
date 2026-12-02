/**
 * La valeur approchée de la calculatrice (décisions 14 et 23) : 7 chiffres
 * significatifs, lus sur la pleine précision du registre (`fullDecimal`, K0),
 * notation scientifique à partir de 10¹⁰ et sous 10⁻⁴.
 */

import { describe, expect, it } from 'vitest';
import { significant } from '../significant';

describe('significant — 7 chiffres', () => {
	it('arrondi au plus proche, zéros gardés pour un arrondi', () => {
		expect(significant('5{,}83095189484530', false)).toEqual({
			latex: '5{,}830952',
			exact: false
		});
		expect(significant('53{,}1301023541560', false)).toEqual({ latex: '53{,}13010', exact: false });
		expect(significant('0{,}916666666666667', false)).toEqual({
			latex: '0{,}9166667',
			exact: false
		});
	});

	it('une valeur exacte courte reste exacte, sans zéros inutiles', () => {
		expect(significant('0{,}5', true)).toEqual({ latex: '0{,}5', exact: true });
		expect(significant('-4', true)).toEqual({ latex: '-4', exact: true });
		expect(significant('1500', true)).toEqual({ latex: '1500', exact: true });
	});

	it('une valeur exacte trop longue devient un arrondi', () => {
		expect(significant('3{,}14159265', true)).toEqual({ latex: '3{,}141593', exact: false });
	});

	it('la retenue remonte : 9,99999999 → 10', () => {
		expect(significant('9{,}99999999', false)).toEqual({ latex: '10{,}00000', exact: false });
	});

	it('notation scientifique à partir de 10¹⁰', () => {
		expect(significant('1099511627776', true)).toEqual({
			latex: '1{,}099512 \\times 10^{12}',
			exact: false
		});
		expect(significant('9999999999', true)).toEqual({
			latex: '1{,}000000 \\times 10^{10}',
			exact: false
		});
		expect(significant('1000000000000', true)).toEqual({ latex: '1 \\times 10^{12}', exact: true });
	});

	it('notation scientifique sous 10⁻⁴', () => {
		expect(significant('0{,}000025', true)).toEqual({
			latex: '2{,}5 \\times 10^{-5}',
			exact: true
		});
		expect(significant('0{,}0001', true)).toEqual({ latex: '0{,}0001', exact: true });
		expect(significant('1{,}84467440737096 \\times 10^{19}', false)).toEqual({
			latex: '1{,}844674 \\times 10^{19}',
			exact: false
		});
		expect(significant('1{,}42857142857143 \\times 10^{-7}', false)).toEqual({
			latex: '1{,}428571 \\times 10^{-7}',
			exact: false
		});
	});

	it('une notation scientifique du registre dans les bornes repasse en écriture décimale', () => {
		expect(significant('1{,}5 \\times 10^{3}', true)).toEqual({ latex: '1500', exact: true });
	});

	it('zéro', () => {
		expect(significant('0', true)).toEqual({ latex: '0', exact: true });
	});

	it('une grandeur garde son unité', () => {
		expect(significant('3{,}33333333333333~\\unit{km}', false)).toEqual({
			latex: '3{,}333333~\\unit{km}',
			exact: false
		});
	});

	it('une écriture inattendue : null', () => {
		expect(significant('x+1', false)).toBeNull();
	});
});
