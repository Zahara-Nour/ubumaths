/**
 * La mémoire nue, tenue sans écran : ce que la conduite demande à un outil
 * (`CalcHolder`) quand cet outil n'a ni carte, ni tracé, ni grille. `pnpm math`
 * s'en sert, la calculatrice aussi (chantier `calculatrice`, phase B1).
 *
 * @module conduite/bare-holder
 */

import type { ObjectMemory } from '#lib/object-memory/object-memory.ts';
import { DEFAULT_DOMAIN_MODE } from '#lib/atelier/domain-mode.ts';
import type { CalcHolder } from './holder.ts';

// =============================================================================
// Functions
// =============================================================================

/**
 * Ce que la conduite demande à l'outil (`CalcHolder`), sur la mémoire nue :
 * ranger, c'est la mémoire qui range ; ni tracé, ni carte dérivée (pas d'écran) ;
 * le réglage du domaine est celui de l'Atelier par défaut.
 */
export function bareHolderOf(memory: ObjectMemory): CalcHolder {
	return {
		memory,
		domainMode: DEFAULT_DOMAIN_MODE,
		get names() {
			return memory.names;
		},
		get functionNames() {
			return memory.functionNames;
		},
		get objects() {
			return memory.objects;
		},
		get: (name) => memory.get(name),
		create: (input, provenance) => memory.create(input, provenance),
		update: (name, definition, provenance, letter, interval) =>
			memory.update(name, definition, provenance, letter, interval),
		setSequence: (name, patch) => memory.setSequence(name, patch),
		firstTermRefusal: (term) => memory.firstTermRefusal(term),
		removalOf: (name) => memory.removalOf(name),
		rememberLaw: (variable, head) => memory.rememberLaw(variable, head),
		lawOf: (variable) => memory.lawOf(variable),
		approximateNames: () => memory.approximateNames(),
		angleQuantities: () => memory.angleQuantities()
	};
}
