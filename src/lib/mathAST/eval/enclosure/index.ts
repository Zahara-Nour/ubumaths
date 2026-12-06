/**
 * L'encadrement garanti d'une valeur numérique : deux bornes qui contiennent TOUJOURS la valeur
 * exacte. Sert à tous les outils (comparaisons trop longues, valeurs approchées, parties
 * entières).
 *
 * @module mathAST/eval/enclosure
 */

export { compareEnclosures, enclosure, type ExactValue } from './enclosure';
export { guaranteed, type Guaranteed } from './guaranteed';
export {
	containsZero,
	decimalScaled,
	isPoint,
	type Enclosure,
	type UndecidedReason
} from './arithmetic';
export { compare, magnitude, signOf, toFraction, type Binary } from './binary';
