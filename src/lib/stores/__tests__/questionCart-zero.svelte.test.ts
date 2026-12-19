/**
 * Panier : une ligne à 0 répétition reste (demande de David, 2026-12-09).
 * Seule la corbeille la retire ; elle n'entre ni dans un test, ni dans un
 * lien, ni dans une série enregistrée (`activeItems`).
 */
import { describe, it, expect, beforeEach } from 'vitest';
import { questionCart, QuestionCartStore } from '../questionCart.svelte';

const TEMPLATE = '11111111-1111-4111-8111-111111111111';
const OTHER = '22222222-2222-4222-8222-222222222222';

describe('questionCart — ligne à 0 répétition', () => {
	beforeEach(() => {
		questionCart.clearCart();
	});

	it('« − » sur la dernière répétition : la ligne reste, à 0', () => {
		questionCart.addToCart(TEMPLATE, 1, 30);
		questionCart.decrementQuantity(TEMPLATE);
		expect(questionCart.allItems).toEqual([{ templateId: TEMPLATE, quantity: 0, delay: 30 }]);
	});

	it('« − » à 0 ne descend pas plus bas', () => {
		questionCart.addToCart(TEMPLATE, 1);
		questionCart.decrementQuantity(TEMPLATE);
		questionCart.decrementQuantity(TEMPLATE);
		expect(questionCart.getItem(TEMPLATE)?.quantity).toBe(0);
	});

	it('quantité saisie à 0 (ou moins) : la ligne reste, à 0', () => {
		questionCart.addToCart(TEMPLATE, 4);
		questionCart.updateQuantity(TEMPLATE, 0);
		expect(questionCart.getItem(TEMPLATE)?.quantity).toBe(0);
		questionCart.updateQuantity(TEMPLATE, -3);
		expect(questionCart.getItem(TEMPLATE)?.quantity).toBe(0);
	});

	it('« + » sur une ligne à 0 la remet en jeu', () => {
		questionCart.addToCart(TEMPLATE, 1);
		questionCart.decrementQuantity(TEMPLATE);
		questionCart.incrementQuantity(TEMPLATE);
		expect(questionCart.getItem(TEMPLATE)?.quantity).toBe(1);
	});

	it('la corbeille retire la ligne à 0', () => {
		questionCart.addToCart(TEMPLATE, 1);
		questionCart.decrementQuantity(TEMPLATE);
		questionCart.removeFromCart(TEMPLATE);
		expect(questionCart.allItems).toEqual([]);
	});

	it('activeItems et totalInstances ignorent les lignes à 0', () => {
		questionCart.addToCart(TEMPLATE, 1);
		questionCart.addToCart(OTHER, 3);
		questionCart.decrementQuantity(TEMPLATE);
		expect(questionCart.activeItems.map((i) => i.templateId)).toEqual([OTHER]);
		expect(questionCart.totalInstances).toBe(3);
		expect(questionCart.totalItems).toBe(2);
	});

	it('une ligne à 0 est relue du localStorage (rechargement de la page)', () => {
		questionCart.addToCart(TEMPLATE, 1, 25);
		questionCart.decrementQuantity(TEMPLATE);
		const reloaded = new QuestionCartStore();
		expect(reloaded.allItems).toEqual([{ templateId: TEMPLATE, quantity: 0, delay: 25 }]);
	});
});
