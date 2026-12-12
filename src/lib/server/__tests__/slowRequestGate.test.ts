/**
 * Journal des requêtes lentes : au plus une écriture toutes les 10 s par serveur
 *
 * 2026-12-11, 16 h 51 à 16 h 54 : Supabase répondait en 1 à 23 s ; chaque requête lente
 * écrivait une ligne dans `error_logs` (58 écritures en 2 min 30, 2,8 s chacune) et
 * chargeait encore la base qui peinait. Décision de David (2026-12-12, chantier
 * base-lente) : une écriture au plus toutes les 10 s, les autres comptées dans la suivante.
 */
import { describe, it, expect } from 'vitest';
import { createSlowRequestGate, SLOW_REQUEST_LOG_INTERVAL_MS } from '../slowRequestGate';

describe('createSlowRequestGate', () => {
	it('la première requête lente est écrite', () => {
		const gate = createSlowRequestGate();
		expect(gate(1_000)).toEqual({ write: true, skippedBefore: 0 });
	});

	it('les requêtes lentes des 10 s suivantes ne sont pas écrites', () => {
		const gate = createSlowRequestGate();
		gate(0);
		expect(gate(1)).toEqual({ write: false });
		expect(gate(SLOW_REQUEST_LOG_INTERVAL_MS - 1)).toEqual({ write: false });
	});

	it('la ligne suivante compte les requêtes lentes non écrites', () => {
		const gate = createSlowRequestGate();
		gate(0);
		gate(2_000);
		gate(5_000);
		gate(9_000);
		expect(gate(SLOW_REQUEST_LOG_INTERVAL_MS)).toEqual({ write: true, skippedBefore: 3 });
		// Compteur remis à zéro après l'écriture
		expect(gate(2 * SLOW_REQUEST_LOG_INTERVAL_MS + 1)).toEqual({ write: true, skippedBefore: 0 });
	});

	it('deux portes ne se partagent rien', () => {
		const a = createSlowRequestGate();
		const b = createSlowRequestGate();
		a(0);
		expect(b(1)).toEqual({ write: true, skippedBefore: 0 });
	});
});
