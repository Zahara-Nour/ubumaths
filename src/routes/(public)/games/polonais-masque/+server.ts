/**
 * Ancienne adresse du jeu, avant qu'il s'appelle Cache-cache (D36) : redirection permanente.
 */
import { redirect } from '@sveltejs/kit';
import { GAME_PATH } from '#lib/games/polonais-masque/paths.ts';
import type { RequestHandler } from './$types';

export const GET: RequestHandler = () => redirect(301, GAME_PATH);
