/**
 * Exercise slug generator
 * Format: titre-shortid (e.g., "connexions-stables-k8m2n4p7")
 */

import { slugify } from '#lib/utils/string.ts';

// URL-safe characters, excluding ambiguous ones (l, o, 0, 1, I, O)
const ALPHABET = 'abcdefghjkmnpqrstuvwxyz23456789';

/** Longueur du titre gardé dans l'adresse : coupé entre deux mots. */
const MAX_TITLE_LENGTH = 60;

/**
 * Generates a short random ID (URL-safe)
 */
function generateShortId(length = 8): string {
	let result = '';
	const randomValues = crypto.getRandomValues(new Uint8Array(length));
	for (let i = 0; i < length; i++) {
		result += ALPHABET[randomValues[i] % ALPHABET.length];
	}
	return result;
}

/** Titre en minuscules et tirets, coupé à `MAX_TITLE_LENGTH` sur une fin de mot. */
function titlePart(title: string): string {
	const full = slugify(title);
	if (full.length <= MAX_TITLE_LENGTH) return full;
	const cut = full.slice(0, MAX_TITLE_LENGTH + 1);
	const lastDash = cut.lastIndexOf('-');
	return lastDash > 0 ? cut.slice(0, lastDash) : full.slice(0, MAX_TITLE_LENGTH);
}

/**
 * Adresse unique d'un exercice, d'après son titre (ADR 0058, 2026-12-24)
 * @returns « titre-shortid », ou « shortid » sans titre
 *
 * @example
 * generateExerciseSlug("Connexions stables") // "connexions-stables-k8m2n4p7"
 * generateExerciseSlug() // "k8m2n4p7"
 */
export function generateExerciseSlug(title?: string | null): string {
	const shortId = generateShortId();
	const prefix = title ? titlePart(title) : '';
	return prefix ? `${prefix}-${shortId}` : shortId;
}

/**
 * Validates a slug format
 * @returns true if valid slug format
 */
export function isValidSlug(slug: string): boolean {
	// Must be lowercase alphanumeric with dashes, 3-100 chars
	return /^[a-z0-9][a-z0-9-]{1,98}[a-z0-9]$/.test(slug);
}
