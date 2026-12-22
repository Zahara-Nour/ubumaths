/**
 * L'écusson du Palotin dans la ligne « Quitter » d'une séance (E122)
 * ==================================================================
 *
 * Au téléphone, un écusson fixe en bas à droite couvrait les boutons de la carte.
 * `PalotinPresence` (layout racine) publie ici de quoi l'afficher, et l'en-tête de la
 * séance l'affiche (`PalotinSeanceBadge`) : il défile avec la page et ne couvre rien.
 */

import type { PalotinType } from '#lib/config/buddy-messages.ts';

// Types
export interface SeanceBadge {
	palotin: PalotinType;
	/** Nom affiché du Palotin, ex. « Cotice » */
	name: string;
	/** La fiche du Palotin est ouverte */
	open: boolean;
	toggle: () => void;
}

// Constantes
/** Téléphone, ou écran tactile (tablette, téléphone couché) : l'ordinateur ne change pas */
export const SEANCE_BADGE_QUERY = '(max-width: 639px), (pointer: coarse)';

// Variables
/** `null` : rien à montrer (ordinateur, hors séance, pas de Palotin) */
export const seanceBadge = $state<{ current: SeanceBadge | null }>({ current: null });
