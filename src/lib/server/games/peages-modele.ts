/**
 * Les Péages d'Empoche-les-Bains — le modèle de question d'une grille
 * ===================================================================
 *
 * Chantier `peages`, PR 3 (ADR 0060) : une grille vérifiée compte comme une réponse au modèle
 * publié de même sorte. Identifiants : `scripts/questions/traverser-modeles/`.
 *
 * | Partie                                 | Modèle                    |
 * | -------------------------------------- | ------------------------- |
 * | Péage 3                                | sommes, petite grille     |
 * | Péages 4 à 6                           | sommes, grande grille     |
 * | Péages 7 à 9                           | produits, petite grille   |
 * | Péages 10 à 12, libre, Péage du jour   | produits, grande grille   |
 * | Écluses 3 à 5                          | distances, petite grille  |
 * | Écluses 6 à 9, libre, Écluse du jour   | distances, grande grille  |
 *
 * Les grilles d'apprentissage (1 et 2 de chaque campagne) ne comptent pas.
 *
 * @module server/games/peages-modele
 */

import type { SortePeages } from '#lib/games/peages/peages.ts';

export const MODELES_TRAVERSER: Record<SortePeages, string> = {
	'sommes-petite': 'c2e161e2-ca4b-4cec-af73-59905aee051c',
	'sommes-grande': '05d35423-e9ad-4d27-8c8f-e705e0c93f61',
	'produits-petite': 'ec2ce455-092c-443a-ba41-f14bfdabcea4',
	'produits-grande': '89976d42-d276-4c0a-ad17-d51afc8b5d3f',
	'distances-petite': '2eb98afd-51fe-4e39-88fb-60b5c0cba6ce',
	'distances-grande': '65185b4f-4689-4d4a-9e13-d04bf8a91a02'
};
