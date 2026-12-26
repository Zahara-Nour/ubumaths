/**
 * Verdict d'un exercice Blocs relu (réponse du serveur, essai gardé en base) : forme vérifiée
 * avant l'affichage, et résumé en une phrase pour l'historique des essais (journal
 * `blockly-playground`, PR 3b).
 *
 * Un verdict relu vient d'ailleurs (autre version du serveur, essai ancien) : on ne lui fait
 * confiance qu'après `estVerdict`, et il ne s'affiche qu'en texte.
 */
import type { VerdictExercice } from './verification.ts';

// ============================================================================
// FUNCTIONS
// ============================================================================

function estObjet(valeur: unknown): valeur is Record<string, unknown> {
	return typeof valeur === 'object' && valeur !== null;
}

function estListeDeTextes(valeur: unknown): valeur is string[] {
	return Array.isArray(valeur) && valeur.every((v) => typeof v === 'string');
}

function estScalaire(valeur: unknown): boolean {
	return (
		(typeof valeur === 'number' && Number.isFinite(valeur)) ||
		typeof valeur === 'string' ||
		typeof valeur === 'boolean'
	);
}

/** Valeur de départ montrable : scalaire, ou liste de scalaires (une seule profondeur). */
function estValeurDeDepart(valeur: unknown): boolean {
	return estScalaire(valeur) || (Array.isArray(valeur) && valeur.every(estScalaire));
}

function estCas(valeur: unknown): boolean {
	if (!estObjet(valeur)) return false;
	if (typeof valeur.reussi !== 'boolean' || typeof valeur.cache !== 'boolean') return false;
	if (valeur.message !== undefined && typeof valeur.message !== 'string') return false;
	if (valeur.attendu !== undefined && !estListeDeTextes(valeur.attendu)) return false;
	if (valeur.obtenu !== undefined && !estListeDeTextes(valeur.obtenu)) return false;
	if (valeur.blocId !== undefined && typeof valeur.blocId !== 'string') return false;
	if (valeur.valeurs === undefined) return true;
	return estObjet(valeur.valeurs) && Object.values(valeur.valeurs).every(estValeurDeDepart);
}

/** Forme du verdict, vérifiée avant l'affichage. */
export function estVerdict(valeur: unknown): valeur is VerdictExercice {
	if (!estObjet(valeur) || typeof valeur.reussi !== 'boolean') return false;
	if (valeur.etape === 'programme' || valeur.etape === 'figes') {
		return valeur.reussi === false && typeof valeur.message === 'string';
	}
	if (valeur.etape === 'exigences') {
		return valeur.reussi === false && estListeDeTextes(valeur.messages);
	}
	return valeur.etape === 'cas' && Array.isArray(valeur.cas) && valeur.cas.every(estCas);
}

/** Une phrase pour l'historique : « Réussi : 3 cas sur 3 », « Pas encore : 1 cas sur 4 »… */
export function resumeVerdict(verdict: unknown): string {
	if (!estVerdict(verdict)) return 'Verdict illisible';
	// Le message du verdict dit déjà quoi (« Ajoute des blocs… », bloc figé touché)
	if (verdict.etape === 'programme' || verdict.etape === 'figes') {
		return `Pas encore : ${verdict.message}`;
	}
	if (verdict.etape === 'exigences') return 'Pas encore : exigences non respectées';
	const reussis = verdict.cas.filter((c) => c.reussi).length;
	const total = verdict.cas.length;
	const cas = `${reussis} cas sur ${total}`;
	return verdict.reussi ? `Réussi : ${cas}` : `Pas encore : ${cas}`;
}
