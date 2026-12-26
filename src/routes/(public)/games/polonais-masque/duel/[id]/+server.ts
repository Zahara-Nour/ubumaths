/**
 * Ancienne adresse d'un duel, avant que le jeu s'appelle Cache-cache (D36) : un lien de défi déjà
 * envoyé à un camarade arrive sur la nouvelle page. L'identifiant est repris tel quel, encodé ;
 * la page du duel le vérifie.
 */
import { redirect } from '@sveltejs/kit';
import { duelPath } from '#lib/games/polonais-masque/paths.ts';
import type { RequestHandler } from './$types';

export const GET: RequestHandler = ({ params }) =>
	redirect(301, duelPath(encodeURIComponent(params.id)));
