// GHSA-wp8c-jm64-5g84 : parse5 < 8.1.1 lève une RangeError sur deux substituts bas à la suite.
// Classée « pas exploitable » parce que DOMPurify absorbe l'exception (le texte est alors vidé) :
// ce test le garde vrai. Tri : docs/pratiques/failles-de-dependances.md.
import { describe, expect, it } from 'vitest';
import { sanitizeHtml } from '#lib/utils/sanitize.ts';
import { sanitizeNotificationHtml as sanitizeNotificationClient } from '#lib/utils/sanitize-notification.ts';
import { sanitizeNotificationHtml as sanitizeNotificationServer } from '#lib/server/sanitization.ts';

describe('deux substituts bas à la suite (parse5)', () => {
	it.each([
		['sanitizeHtml', sanitizeHtml],
		['sanitizeNotificationHtml (client)', sanitizeNotificationClient],
		['sanitizeNotificationHtml (serveur)', sanitizeNotificationServer]
	])('%s ne lève rien, et nettoie encore le texte suivant', (_nom, sanitize) => {
		expect(() => sanitize('<p>avant\uDC00\uDC00après</p>')).not.toThrow();
		expect(sanitize('<p>ok</p>')).toBe('<p>ok</p>');
	});
});
