/**
 * `/nouvelle-calculatrice` (adresse PROVISOIRE : `/calculatrice` est la page NumWorks
 * des élèves et profs connectés, à remplacer ou non sur décision de David) : MASQUÉE en production jusqu'à ce que David l'ouvre après
 * l'avoir essayée (Q2 du chantier calculatrice, 2026-12-02) — ni lien, ni
 * Google. En développement (`pnpm dev`, lien du tailnet), elle s'ouvre.
 */

import { dev } from '$app/env';
import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export const load: PageServerLoad = () => {
	if (!dev) error(404, 'Page introuvable');
	return {};
};
