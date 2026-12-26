/**
 * Ce sur quoi l'élève a cliqué, en clair, pour les dernières actions d'un signalement.
 * ==================================================================================
 *
 * « bouton « Valider » » plutôt que `.flex`. ⚠️ Un bouton peut porter le nom d'un camarade
 * (« Écrire à … ») : son texte n'est repris que s'il est dans la liste ci-dessous, jamais
 * autrement, ni son `aria-label`. Un champ ne donne jamais ce qui est saisi.
 */

// Constantes
const CONTROL_SELECTOR =
	'button, a, input, textarea, select, math-field, summary, [contenteditable="true"], [role="button"], [role="tab"], [role="option"], [role="checkbox"], [role="radio"]';

/** Textes de boutons sans donnée personnelle, en minuscules */
const KNOWN_LABELS: ReadonlySet<string> = new Set([
	'ajouter',
	'annuler',
	'commencer',
	'continuer',
	'correction',
	'corriger',
	'démarrer',
	'effacer',
	'enregistrer',
	'envoyer',
	'exécuter',
	'fermer',
	'lancer',
	'modifier',
	'passer',
	'précédent',
	'question précédente',
	'question suivante',
	'quitter',
	'recommencer',
	'retour',
	'retour à la question',
	'réessayer',
	'suivant',
	'supprimer',
	'terminer',
	'valider',
	'vérifier',
	'voir la correction',
	'énoncé'
]);

// Functions
function knownLabel(control: Element): string | null {
	const candidates = [control.textContent, control.getAttribute('aria-label')];
	for (const candidate of candidates) {
		const label = candidate?.replace(/\s+/g, ' ').trim();
		if (label && KNOWN_LABELS.has(label.toLowerCase())) return label;
	}
	return null;
}

export function describeActionTarget(target: Element): string {
	const control = target.closest(CONTROL_SELECTOR);
	if (!control) return target.tagName.toLowerCase();

	if (control instanceof HTMLAnchorElement) {
		// `mailto:` : le chemin serait l'adresse d'une personne
		return control.protocol.startsWith('http') ? `lien ${control.pathname}` : 'lien';
	}
	const role = control.getAttribute('role');
	if (control.tagName === 'BUTTON' || control.tagName === 'SUMMARY' || role) {
		const kind = role === 'tab' ? 'onglet' : 'bouton';
		const label = knownLabel(control);
		return label ? `${kind} « ${label} »` : kind;
	}
	return 'champ';
}
