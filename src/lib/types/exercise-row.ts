/**
 * Converter between the raw `exercises` row and the business `Exercise` type.
 *
 * The table keeps `variables`, `variations`, `shared` and `resources` as
 * `jsonb` — exposed as the `Json` union, which carries no keys — and stores
 * `category` and `distribution_mode` as free-form `text`. Converting here means
 * a schema change surfaces in one place instead of being cast away at each
 * page.
 *
 * Unknown values are not promoted: an unknown category becomes `technique`
 * (the former `automatisme` too — no row holds it any more, ADR 0058), an
 * unknown format becomes `classic`, and an unknown distribution mode becomes `on_demand`, the settings that
 * change nothing for the student (a fresh instance on each attempt) rather than
 * pinning a shared or per-student instance that was never asked for.
 */
import type {
	Exercise,
	ExerciseCategory,
	ExerciseFormat,
	ExerciseResource,
	ExerciseVariation,
	DistributionMode,
	SharedExerciseDefaults,
	Variable
} from '#lib/exercises/types.ts';
import { EXERCISE_CATEGORIES, EXERCISE_FORMATS } from '#lib/exercises/categories.ts';
import type { GradeCode } from '#lib/types/grades.ts';
import { isGradeCode } from '#lib/types/grades.ts';
import type { Json } from '#lib/types/database.ts';

/** Row shape shared by every `exercises` select (`select('*')`). */
export interface ExerciseRow {
	id: string;
	slug: string | null;
	title: string | null;
	source: string | null;
	/** Absents des lectures qui ne les demandent pas (ADR 0058, sujet d'examen). */
	exam_paper_id?: string | null;
	exam_exercise_number?: number | null;
	topic: string | null;
	category: string;
	/** Absent des lectures qui ne le demandent pas : lu `classic`. */
	format?: string;
	distribution_mode: string;
	is_public: boolean;
	grades: string[] | null;
	/** Absent des lectures qui ne le demandent pas : lu vide (ADR 0058). */
	extra_grades?: string[] | null;
	/** Absent des lectures qui ne le demandent pas : lu `false`. */
	off_programme?: boolean;
	generic_functions: string[] | null;
	variables: Json;
	variations: Json | null;
	shared: Json | null;
	resources: Json | null;
	created_at: string;
	updated_at: string;
	created_by: string;
}

export function asExerciseCategory(value: string): ExerciseCategory {
	const known = EXERCISE_CATEGORIES.find((c) => c.value === value);
	return known ? known.value : 'technique';
}

export function asExerciseFormat(value: string | undefined): ExerciseFormat {
	const known = EXERCISE_FORMATS.find((f) => f.value === value);
	return known ? known.value : 'classic';
}

export function asDistributionMode(value: string): DistributionMode {
	return value === 'per_student' || value === 'per_group' ? value : 'on_demand';
}

function asArray<T>(value: Json | null): T[] | undefined {
	return Array.isArray(value) ? (value as unknown as T[]) : undefined;
}

/**
 * @param tags read from `resource_tags` — tags are not a column
 * of `exercises`.
 */
export function toExercise(row: ExerciseRow, tags: string[] = []): Exercise {
	return {
		id: row.id,
		// Postgres says "absent" with `null`, TypeScript with `undefined`.
		slug: row.slug ?? undefined,
		title: row.title ?? undefined,
		source: row.source ?? undefined,
		exam_paper_id: row.exam_paper_id ?? null,
		exam_exercise_number: row.exam_exercise_number ?? null,
		topic: row.topic ?? undefined,
		category: asExerciseCategory(row.category),
		format: asExerciseFormat(row.format),
		tags,
		distribution_mode: asDistributionMode(row.distribution_mode),
		is_public: row.is_public,
		// A grade the application does not know is dropped rather than smuggled
		// into `GradeCode[]`.
		grades: (row.grades ?? []).filter(isGradeCode) as GradeCode[],
		extra_grades: (row.extra_grades ?? []).filter(isGradeCode),
		off_programme: row.off_programme ?? false,
		generic_functions: row.generic_functions ?? undefined,
		variables: asArray<Variable>(row.variables),
		variations: asArray<ExerciseVariation>(row.variations),
		resources: asArray<ExerciseResource>(row.resources),
		shared:
			typeof row.shared === 'object' && row.shared !== null && !Array.isArray(row.shared)
				? (row.shared as unknown as SharedExerciseDefaults)
				: undefined,
		created_at: row.created_at,
		updated_at: row.updated_at,
		created_by: row.created_by
	};
}
