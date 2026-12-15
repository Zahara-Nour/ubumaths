/**
 * Envoi d'un exercice Blocs à l'API (création ou modification, journal `blockly-playground`,
 * PR 2c). Une erreur lève une `ErreurEnvoi` au message lisible ; si le serveur refuse la
 * solution, `problemes` dit pourquoi.
 */

import type { CorpsExercice } from '#lib/shared/blockly/exercices/formulaire.ts';

export class ErreurEnvoi extends Error {
	constructor(
		message: string,
		readonly problemes: string[] = []
	) {
		super(message);
		this.name = 'ErreurEnvoi';
	}
}

function estObjet(valeur: unknown): valeur is Record<string, unknown> {
	return typeof valeur === 'object' && valeur !== null;
}

/** Envoie l'exercice ; rend son identifiant. */
export async function envoyerExercice(
	adresse: string,
	methode: 'POST' | 'PUT',
	corps: CorpsExercice
): Promise<string> {
	const reponse = await fetch(adresse, {
		method: methode,
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(corps)
	});
	const lu: unknown = await reponse.json().catch(() => null);
	if (!reponse.ok) {
		const message = estObjet(lu) && typeof lu.message === 'string' ? lu.message : null;
		const problemes =
			estObjet(lu) && Array.isArray(lu.problemes)
				? lu.problemes.filter((p): p is string => typeof p === 'string')
				: [];
		throw new ErreurEnvoi(message ?? `Enregistrement impossible (${reponse.status}).`, problemes);
	}
	const exercice = estObjet(lu) && estObjet(lu.exercice) ? lu.exercice : null;
	if (!exercice || typeof exercice.id !== 'string') {
		throw new ErreurEnvoi('Exercice enregistré, mais réponse illisible.');
	}
	return exercice.id;
}
