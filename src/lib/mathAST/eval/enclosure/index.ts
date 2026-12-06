/**
 * L'encadrement garanti d'une valeur numérique : deux bornes qui contiennent TOUJOURS la valeur
 * exacte. Sert à tous les outils (comparaisons trop longues, valeurs approchées, parties
 * entières).
 *
 * @module mathAST/eval/enclosure
 */

export { compareEnclosures, enclosure, type Enclosure } from './enclosure';
