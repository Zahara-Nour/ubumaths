/**
 * Behavior-layer runners for the exercise-validation pipeline.
 *
 * Runtime-agnostic: every runner takes an explicit `pyodide` handle and a
 * caller-provided `namespace` PyProxy, so this module runs unchanged in the
 * browser Web Worker and in a Node serverless function. Nothing here touches
 * `postMessage` or any browser global.
 */

import type {
	PyodideInterface,
	PyProxy,
	BehaviorCheck,
	TestCaseResult
} from '#lib/shared/python/index.ts';
import { codedValuesMatch } from '#lib/shared/python/validation/coded-value-compare.ts';
import { compareOutputs } from '#lib/shared/python/validation/output-compare.ts';
import {
	unitTestValuesMatch,
	type UnitTestTolerance
} from '#lib/shared/python/validation/unit-test-compare.ts';
import {
	compareValue,
	type VariableCompareOptions
} from '#lib/shared/python/validation/variable-compare.ts';

// =============================================================================
// Types
// =============================================================================

/** Un cas généré : la réponse de la solution du prof, déjà calculée. */
type ReferenceCase = {
	argsRepr: string;
	/** Valeur codée par `CODER_PY`, lue par `codedValuesMatch` */
	expected: unknown;
	expectedRepr: string;
};

/** Tous les cas générés, préparés avant de charger le programme de l'élève. */
type PreparedCases = {
	cases: ReferenceCase[];
	/** Erreur du générateur ou de la solution, au cas `cases.length` */
	teacherError?: string;
	/** Liste Python des arguments de chaque cas */
	argsList: PyProxy;
	/** Portée où le générateur a tourné (les arguments peuvent y renvoyer) */
	generatorScope: PyProxy;
};

type GeneratorCaseResult =
	| { kind: 'compared'; passed: boolean; actualRepr: string }
	| { kind: 'student_error'; error: string };

// =============================================================================
// Constants
// =============================================================================

/**
 * Appel de la fonction de l'élève, dans une portée jetable (L209). Le résultat
 * en ressort en JSON, comparé ensuite en JS : la valeur attendue n'entre
 * jamais dans Python. Tout ce qui tourne ici est du domaine de l'élève.
 * Un argument renvoyé tel quel est un JsProxy : `to_py`. Les clés de
 * dictionnaire doivent être des chaînes (le JSON changerait `1` en `"1"`).
 */
const UNIT_TEST_CALL_PY = `
import json as _chiphre_json

def _chiphre_natif(o):
    if hasattr(o, 'to_py'):
        return o.to_py()
    raise TypeError(f"valeur renvoyée de type {type(o).__name__} : impossible de la comparer")

def _chiphre_cles_chaines(v):
    v = _chiphre_natif(v) if hasattr(v, 'to_py') else v
    if isinstance(v, dict):
        for k, x in v.items():
            if not isinstance(k, str):
                raise TypeError(f"clé de dictionnaire {k!r} : seules les chaînes sont comparables")
            _chiphre_cles_chaines(x)
    elif isinstance(v, (list, tuple)):
        for x in v:
            _chiphre_cles_chaines(x)

_chiphre_actual = _chiphre_fn(*_chiphre_test_args)
_chiphre_cles_chaines(_chiphre_actual)
_chiphre_actual_json = _chiphre_json.dumps(_chiphre_actual, default=_chiphre_natif)
`;

/**
 * Code une valeur Python en listes `[étiquette, …]` que le JSON garde sans
 * perte (tuple, ensemble, clés non chaînes, grands entiers). Comparées en JS
 * par `codedValuesMatch`. Un objet inconnu est codé par son type et son `repr`.
 */
const CODER_PY = `
import json as _chiphre_json
import numbers as _chiphre_numbers
import random as _chiphre_random

def _chiphre_coder(v):
    if hasattr(v, 'to_py'):
        v = v.to_py()
    if v is None:
        return ['n']
    if isinstance(v, bool):
        return ['b', v]
    if isinstance(v, int):
        return ['i', str(int(v))]
    if isinstance(v, float):
        return ['f', repr(float(v))]
    if isinstance(v, complex):
        return ['c', repr(v.real), repr(v.imag)]
    if isinstance(v, str):
        return ['s', str(v)]
    if isinstance(v, (list, tuple)):
        return ['l', [_chiphre_coder(x) for x in v]]
    if isinstance(v, (set, frozenset)):
        return ['e', [_chiphre_coder(x) for x in v]]
    if isinstance(v, dict):
        return ['d', [[_chiphre_coder(k), _chiphre_coder(x)] for k, x in v.items()]]
    if type(v).__module__ == 'numpy' and hasattr(v, 'tolist'):
        if getattr(v, 'ndim', 0) == 0:
            return _chiphre_coder(v.tolist())
        return ['a', [_chiphre_coder(x) for x in v]]
    if isinstance(v, _chiphre_numbers.Number):
        try:
            if float(v) == v:
                return ['f', repr(float(v))]
        except (TypeError, ValueError, OverflowError):
            pass
    return ['o', type(v).__name__, repr(v)]
`;

/**
 * Remplit la portée du générateur : `random`, `math` et ce que la solution
 * IMPORTE (modules, et noms qui sont le même objet dans leur module d'origine).
 * Rien de ce qu'elle définit : cette portée vit pendant que l'élève tourne, et
 * un `memo = {}`, une fonction `@lru_cache` ou une liste de fonctions lui
 * donneraient les réponses par `gc.get_objects()` (L230).
 */
const GENERATOR_SCOPE_PY = `
import math as _chiphre_math
import random as _chiphre_random
import sys as _chiphre_sys

def _chiphre_importe(nom, v):
    if isinstance(v, type(_chiphre_sys)):
        return True
    origine = getattr(v, '__module__', None)
    if origine == '__main__':
        return False
    origine = _chiphre_sys.modules.get(origine) if isinstance(origine, str) else None
    noms = (nom, getattr(v, '__name__', None))
    return any(
        isinstance(n, str) and m is not None and getattr(m, n, _chiphre_sys) is v
        for m in (origine, _chiphre_math, _chiphre_sys.modules.get('numpy'))
        for n in noms
    )

_chiphre_gen_scope['random'] = _chiphre_random
_chiphre_gen_scope['math'] = _chiphre_math
for _chiphre_nom, _chiphre_valeur in list(_chiphre_ref_globals.items()):
    if not _chiphre_nom.startswith('_') and _chiphre_importe(_chiphre_nom, _chiphre_valeur):
        _chiphre_gen_scope[_chiphre_nom] = _chiphre_valeur
`;

/**
 * Calcule tous les cas générés, dans une portée à part : la solution peut avoir
 * redéfini `str` ou `range` dans la sienne. Les erreurs sont
 * attrapées ici, pas en JS : l'interpréteur garde sinon la dernière exception,
 * dont la trace mène à la solution.
 */
const PREPARE_CASES_PY = `
import copy as _chiphre_copy
import traceback as _chiphre_traceback

_chiphre_cas = []
_chiphre_cas_args = []
_chiphre_erreur = None
for _chiphre_i in range(_chiphre_count):
    try:
        _chiphre_random.seed(_chiphre_seed + _chiphre_i)
        _chiphre_args = _chiphre_gen_inputs()
        if not isinstance(_chiphre_args, tuple):
            raise TypeError("Le générateur doit renvoyer un tuple d'arguments (une virgule est nécessaire, ex: (x,))")
        _chiphre_args_repr = repr(_chiphre_args)
        _chiphre_ref_args = _chiphre_copy.deepcopy(_chiphre_args)
        _chiphre_random.seed(_chiphre_seed + _chiphre_i)
        _chiphre_expected = _chiphre_ref_func(*_chiphre_ref_args)
        _chiphre_stu_args = _chiphre_copy.deepcopy(_chiphre_args)
        _chiphre_cas.append({
            'argsRepr': _chiphre_args_repr,
            'expected': _chiphre_coder(_chiphre_expected),
            'expectedRepr': repr(_chiphre_expected),
        })
        _chiphre_cas_args.append(_chiphre_stu_args)
    except BaseException:
        _chiphre_erreur = _chiphre_traceback.format_exc()
        break
_chiphre_json.dumps({'cases': _chiphre_cas, 'teacherError': _chiphre_erreur})
`;

/** Appel de la fonction de l'élève sur un cas généré, même graine que la solution. */
const GENERATED_CALL_PY = `
_chiphre_random.seed(_chiphre_seed)
_chiphre_actual = _chiphre_fn(*_chiphre_args)
_chiphre_actual_json = _chiphre_json.dumps({'actual': _chiphre_coder(_chiphre_actual), 'repr': repr(_chiphre_actual)})
`;

// =============================================================================
// Functions
// =============================================================================

/**
 * Run the behavior layer of the new pipeline. Dispatches by `kind` and
 * returns `{ valid, test_results }` — the surrounding pipeline owns the
 * `failed_layer` / `behavior_kind` fields.
 *
 * `skipCodeExec` is set in notebook checkpoint mode: the namespace is already
 * populated by the notebook's prior cell executions, so `code` (top-level
 * parameter) should NOT be re-exec'd.
 */
export async function runBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: BehaviorCheck,
	namespace: PyProxy,
	skipCodeExec: boolean
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	if (behavior.kind === 'output') {
		return runOutputBehavior(pyodide, code, behavior, namespace);
	}
	if (behavior.kind === 'unit_test') {
		return runUnitTestBehavior(pyodide, code, behavior, namespace, skipCodeExec);
	}
	if (behavior.kind === 'assert') {
		return runAssertBehavior(pyodide, code, behavior, namespace, skipCodeExec);
	}
	if (behavior.kind === 'variable_check') {
		return runVariableCheckBehavior(pyodide, code, behavior, namespace, skipCodeExec);
	}
	return runReferenceSolutionBehavior(pyodide, code, behavior, namespace);
}

/**
 * Run an `assert` behavior. Execs the assertion code (`behavior.code`) against
 * the resolved namespace; a clean run is `passed`, any raised exception is
 * `failed`.
 *
 * In exercise mode (`skipCodeExec = false`), the top-level `code` is exec'd
 * first to populate the namespace, then the assertions are exec'd.
 * In checkpoint mode (`skipCodeExec = true`), the namespace is already
 * populated by the notebook's prior cell executions, so we only exec the
 * assertions.
 */
async function runAssertBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: Extract<BehaviorCheck, { kind: 'assert' }>,
	namespace: PyProxy,
	skipCodeExec: boolean
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	// Exercise mode: exec student code first. A runtime error here aborts
	// before we even reach the assertion code (same semantics as
	// runVariableCheckBehavior — keeps the diff between the two minimal).
	if (!skipCodeExec) {
		try {
			await pyodide.runPythonAsync(code, { globals: namespace });
		} catch (error) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: error instanceof Error ? error.message : String(error)
					}
				]
			};
		}
	}

	try {
		await pyodide.runPythonAsync(behavior.code, { globals: namespace });
		return {
			valid: true,
			test_results: [{ passed: true }]
		};
	} catch (error) {
		const message = error instanceof Error ? error.message : String(error);
		return {
			valid: false,
			test_results: [
				{
					passed: false,
					error: message
				}
			]
		};
	}
}

/**
 * Run a teacher-defined Python `compare(expected, actual, stdin)` function in
 * an isolated namespace, normalise its return value, and enforce a dedicated
 * timeout. The comparator's namespace is separate from the student's: neither
 * can see the other's locals.
 *
 * L231 : la portée est vidée dans tous les cas, et une erreur de `compare` est
 * attrapée en Python. Sinon la sortie attendue d'un test caché restait lisible
 * au test suivant, par `gc.get_objects()` ou par la trace de `sys.last_value`.
 *
 * Accepts either a bool return (treated as `{ passed: bool }`) or a dict with
 * `passed` (and optionally `diff`/`error`). Anything else degrades to a clear
 * `passed: false` with an explanatory error.
 */
async function compareWithCustomScript(
	pyodide: PyodideInterface,
	code: string,
	expected: string,
	actual: string,
	stdin: string,
	timeoutMs: number
): Promise<{ passed: boolean; diff?: string; error?: string }> {
	const namespace = pyodide.runPython('dict()') as PyProxy;

	try {
		// Load the comparator code into the isolated namespace.
		try {
			await pyodide.runPythonAsync(code, { globals: namespace });
		} catch (e) {
			return {
				passed: false,
				error: `Erreur dans le comparateur : ${e instanceof Error ? e.message : String(e)}`
			};
		}

		// Verify that `compare` exists and is callable.
		const hasCompare = (await pyodide.runPythonAsync(`'compare' in dir() and callable(compare)`, {
			globals: namespace
		})) as boolean;
		if (!hasCompare) {
			return {
				passed: false,
				error: "Le comparateur doit définir une fonction 'compare(expected, actual, stdin)'."
			};
		}

		// Inject args into the namespace (no string interpolation, safe).
		namespace.set('_chiphre_cmp_expected', expected);
		namespace.set('_chiphre_cmp_actual', actual);
		namespace.set('_chiphre_cmp_stdin', stdin);

		const compareCall = pyodide.runPythonAsync(
			`
import json as _chiphre_json
import traceback as _chiphre_traceback
try:
    _chiphre_raw = compare(_chiphre_cmp_expected, _chiphre_cmp_actual, _chiphre_cmp_stdin)
    if isinstance(_chiphre_raw, bool):
        _chiphre_payload = {'passed': _chiphre_raw}
    elif isinstance(_chiphre_raw, dict):
        _chiphre_payload = {
            'passed': bool(_chiphre_raw.get('passed', False)),
        }
        if 'diff' in _chiphre_raw and _chiphre_raw['diff'] is not None:
            _chiphre_payload['diff'] = str(_chiphre_raw['diff'])
        if 'error' in _chiphre_raw and _chiphre_raw['error'] is not None:
            _chiphre_payload['error'] = str(_chiphre_raw['error'])
    else:
        _chiphre_payload = {'passed': False, 'error': "Le comparateur doit retourner True/False ou un dict {'passed': ..., 'diff'?: ...}."}
except BaseException:
    _chiphre_payload = {'passed': False, 'error': 'Erreur dans le comparateur : ' + _chiphre_traceback.format_exc()}
_chiphre_json.dumps(_chiphre_payload)
`,
			{ globals: namespace }
		);

		const timeoutPromise = new Promise<never>((_, reject) =>
			setTimeout(() => reject(new Error('CompareTimeout')), timeoutMs)
		);

		const jsonStr = (await Promise.race([compareCall, timeoutPromise])) as string;

		const parsed = JSON.parse(jsonStr) as {
			passed?: boolean;
			diff?: string;
			error?: string;
		};
		return {
			passed: parsed.passed === true,
			...(parsed.diff ? { diff: parsed.diff } : {}),
			...(parsed.error ? { error: parsed.error } : {})
		};
	} catch (e) {
		if (e instanceof Error && e.message === 'CompareTimeout') {
			return { passed: false, error: 'Le comparateur a dépassé le temps imparti.' };
		}
		return {
			passed: false,
			error: `Erreur dans le comparateur : ${e instanceof Error ? e.message : String(e)}`
		};
	} finally {
		clearPyDict(namespace);
		destroyIfProxy(namespace);
	}
}

/** Message montré à l'élève quand un test caché plante (L173). */
const HIDDEN_TEST_ERROR = 'Erreur pendant un test caché.';

/** Un dictionnaire Python neuf, vide : un espace de noms jetable. */
function newPyDict(pyodide: PyodideInterface): PyProxy {
	return pyodide.runPython('dict()') as PyProxy;
}

/**
 * Le résultat de l'élève, sorti de Python en JSON. Une valeur que JSON ne sait
 * pas lire (NaN, Infinity) ou un faux résultat (l'élève peut truquer `json`)
 * fait échouer le test, avec un message.
 */
function parseStudentJson(raw: unknown): unknown {
	if (typeof raw !== 'string') throw new Error('Valeur renvoyée impossible à comparer.');
	try {
		return JSON.parse(raw);
	} catch {
		throw new Error('Valeur renvoyée impossible à comparer (NaN ou infini ?).');
	}
}

/** Vide un dictionnaire Python (méthode `dict.clear` exposée par le PyProxy). */
function clearPyDict(scope: PyProxy): void {
	(scope as unknown as { clear: () => void }).clear();
}

/** Élément d'une liste Python (le type de `PyProxy.get` ne connaît que les dictionnaires). */
function listItem(list: PyProxy, index: number): unknown {
	return (list as unknown as { get: (i: number) => unknown }).get(index);
}

/**
 * Libère un PyProxy ; une valeur JS ordinaire passe sans rien faire. Une
 * fonction Python est un PyProxy de type `function`, pas `object` : oubliée,
 * elle resterait en mémoire, à portée de `gc.get_objects()` (L230).
 */
function destroyIfProxy(value: unknown): void {
	if (value === null || (typeof value !== 'object' && typeof value !== 'function')) return;
	const { destroy } = value as { destroy?: unknown };
	if (typeof destroy === 'function') destroy.call(value);
}

/**
 * Appelle la fonction de l'élève dans une portée jetable et rend son résultat,
 * sorti de Python en JSON. Commun à `unit_test` (L209) et aux cas fixes de
 * `reference_solution` (L230).
 */
async function callStudentFunction(
	pyodide: PyodideInterface,
	namespace: PyProxy,
	fnName: string,
	args: unknown[]
): Promise<unknown> {
	const callScope = newPyDict(pyodide);
	let studentFn: unknown = undefined;
	try {
		studentFn = namespace.get(fnName);
		callScope.set('_chiphre_fn', studentFn);
		callScope.set('_chiphre_test_args', args);
		await pyodide.runPythonAsync(UNIT_TEST_CALL_PY, { globals: callScope });
		return parseStudentJson(callScope.get('_chiphre_actual_json'));
	} finally {
		// Vider AVANT de libérer : les fonctions définies dans la portée la
		// référencent (cycle) ; elle survivrait jusqu'au ramasse-miettes,
		// que l'élève peut couper (`gc.disable()`) pour la fouiller.
		destroyIfProxy(studentFn);
		clearPyDict(callScope);
		destroyIfProxy(callScope);
	}
}

/**
 * Retire d'un TestCaseResult les champs sensibles (input/expected/actual/diff)
 * quand le test est caché. Il ne reste que `passed`, `hidden: true` et, en cas
 * de plantage, un message d'erreur neutre : le message d'origine peut contenir
 * ce que le code de l'élève y a mis, par exemple la valeur attendue lue dans
 * l'espace global (`raise Exception(repr(_chiphre_test_expected))`, L173).
 *
 * Fait dans le worker, pour que les champs retirés ne passent pas le postMessage.
 */
function redactIfHidden(result: TestCaseResult, hidden: boolean): TestCaseResult {
	if (!hidden) return result;
	const redacted: TestCaseResult = { passed: result.passed, hidden: true };
	if (result.error !== undefined) redacted.error = HIDDEN_TEST_ERROR;
	return redacted;
}

/**
 * Validate using output comparison strategy.
 *
 * @param namespace Isolated Python dict where the student code runs and
 *   `_chiphre_test_*` scaffolding lives. Must be a fresh empty dict
 *   provided by the caller; not shared with the playground namespace.
 */
async function runOutputBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: Extract<BehaviorCheck, { kind: 'output' }>,
	namespace: PyProxy
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	const testResults: TestCaseResult[] = [];
	let allPassed = true;

	for (const testCase of behavior.test_cases) {
		try {
			// Set up stdin redirection with test input.
			// Note: sys.stdin/stdout swap is global Python state; restored on
			// every path (success and error) below.
			await pyodide.runPythonAsync(
				`
import sys
from io import StringIO

_chiphre_test_stdin = StringIO(${JSON.stringify(testCase.input)})
_chiphre_test_stdout = StringIO()
_chiphre_old_stdin = sys.stdin
_chiphre_old_stdout = sys.stdout
sys.stdin = _chiphre_test_stdin
sys.stdout = _chiphre_test_stdout
`,
				{ globals: namespace }
			);

			// Execute student code in the isolated namespace
			await pyodide.runPythonAsync(code, { globals: namespace });

			// Capture output
			const actualOutput = (await pyodide.runPythonAsync(
				`
_actual = _chiphre_test_stdout.getvalue()
sys.stdin = _chiphre_old_stdin
sys.stdout = _chiphre_old_stdout
_actual
`,
				{ globals: namespace }
			)) as string;

			// Compare outputs. Custom comparators run a teacher-defined Python
			// `compare()` in an isolated namespace; everything else uses the
			// JS-pure engine.
			const cmp = testCase.comparison ?? behavior.comparison;
			const compareResult =
				cmp.kind === 'custom'
					? await compareWithCustomScript(
							pyodide,
							cmp.code,
							testCase.expected_output,
							actualOutput,
							testCase.input,
							cmp.timeout_ms ?? 2000
						)
					: compareOutputs(testCase.expected_output, actualOutput, cmp);
			allPassed = allPassed && compareResult.passed;

			testResults.push(
				redactIfHidden(
					{
						passed: compareResult.passed,
						input: testCase.input,
						expected: testCase.expected_output,
						actual: actualOutput,
						...(compareResult.diff ? { diff: compareResult.diff } : {}),
						// Surface the comparator's error (crash / missing compare() /
						// timeout) — otherwise a buggy teacher comparator shows the
						// student a bare "failed" with no explanation.
						...(compareResult.error ? { error: compareResult.error } : {})
					},
					testCase.hidden === true
				)
			);
		} catch (error) {
			allPassed = false;
			testResults.push(
				redactIfHidden(
					{
						passed: false,
						input: testCase.input,
						expected: testCase.expected_output,
						error: error instanceof Error ? error.message : String(error)
					},
					testCase.hidden === true
				)
			);

			// Restore sys.stdin/stdout even on error
			try {
				await pyodide.runPythonAsync(
					`
import sys
sys.stdin = _chiphre_old_stdin
sys.stdout = _chiphre_old_stdout
`,
					{ globals: namespace }
				);
			} catch {
				// Ignore cleanup errors
			}
		}
	}

	return {
		valid: allPassed,
		test_results: testResults
	};
}

/**
 * Run the unit-test behavior layer.
 *
 * @param namespace Isolated Python dict where the student-defined function
 *   lives. Test args and expected values are NEVER injected into it: each
 *   test runs in throwaway dicts (L209).
 */
async function runUnitTestBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: Extract<BehaviorCheck, { kind: 'unit_test' }>,
	namespace: PyProxy,
	skipCodeExec: boolean
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	const testResults: TestCaseResult[] = [];
	let allPassed = true;

	try {
		// Exercise mode: exec student code to define the function in the namespace.
		// Checkpoint mode: the function is already defined by the notebook's
		// prior cell executions, so we skip the exec step entirely.
		if (!skipCodeExec) {
			await pyodide.runPythonAsync(code, { globals: namespace });
		}

		// Verify the function exists *in the isolated namespace*. dir() with no
		// args in our globals returns the namespace's keys.
		const functionExists = (await pyodide.runPythonAsync(`'${behavior.function_name}' in dir()`, {
			globals: namespace
		})) as boolean;

		if (!functionExists) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: `La fonction '${behavior.function_name}' n'est pas definie`
					}
				]
			};
		}

		// Run test cases.
		// L209 : la valeur attendue n'entre JAMAIS dans l'interpréteur Python.
		// L'appel se fait dans un dictionnaire jetable (la fonction et ses
		// arguments), d'où le résultat sort en JSON ; la comparaison se fait en
		// JS (`unitTestValuesMatch`). En Python, l'élève pouvait remplacer
		// d'avance `json`, `isinstance`, `abs`… (modules et builtins partagés),
		// ou renvoyer un objet dont `__eq__` espionne, et recevoir la valeur
		// attendue d'un test caché pour la ressortir par un test visible.
		for (const testCase of behavior.test_cases) {
			const input = `${behavior.function_name}(${testCase.args.map((a) => JSON.stringify(a)).join(', ')})`;
			try {
				const actual = await callStudentFunction(
					pyodide,
					namespace,
					behavior.function_name,
					testCase.args
				);
				// Tolérance (`behavior.tolerance`) pour les transcendantes comme
				// math.exp / math.log, que IEEE 754 n'impose pas arrondies au plus près.
				const passed = unitTestValuesMatch(actual, testCase.expected, behavior.tolerance);
				allPassed = allPassed && passed;

				testResults.push(
					redactIfHidden(
						{
							passed,
							expected: JSON.stringify(testCase.expected),
							actual: JSON.stringify(actual),
							input
						},
						testCase.hidden === true
					)
				);
			} catch (error) {
				allPassed = false;
				testResults.push(
					redactIfHidden(
						{
							passed: false,
							input,
							expected: JSON.stringify(testCase.expected),
							error: error instanceof Error ? error.message : String(error)
						},
						testCase.hidden === true
					)
				);
			}
		}
	} catch (error) {
		return {
			valid: false,
			test_results: [
				{
					passed: false,
					error: error instanceof Error ? error.message : String(error)
				}
			]
		};
	}

	return {
		valid: allPassed,
		test_results: testResults
	};
}

/**
 * Run the variable_check behavior layer.
 *
 * Executes the student's code once in `namespace`, then for each entry in
 * `behavior.expected_vars` looks up the variable, converts its Pyodide value
 * to a plain JS structure (`toJs({ dict_converter: Object.fromEntries })`),
 * and compares against the teacher's declared value via the recursive engine
 * in `validation/variable-compare.ts`.
 *
 * One `TestCaseResult` is emitted per expected variable (Q2 = all errors
 * surfaced, no short-circuit). A failure to execute the student's code is a
 * single global error result. The student's `input` field carries the
 * variable name so the result UI can label each row.
 *
 * @param namespace Isolated Python dict (a fresh one is created per
 *   `runExerciseValidation` invocation by the surrounding pipeline).
 */
async function runVariableCheckBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: Extract<BehaviorCheck, { kind: 'variable_check' }>,
	namespace: PyProxy,
	skipCodeExec: boolean
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	// 1. Exercise mode: exec student code to populate the namespace. A runtime
	//    error here is a single global failure (no point checking variables —
	//    they may not be assigned).
	// Checkpoint mode: the variables are already assigned by the notebook's
	//    prior cell executions, so we skip the exec step.
	if (!skipCodeExec) {
		try {
			await pyodide.runPythonAsync(code, { globals: namespace });
		} catch (error) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: error instanceof Error ? error.message : String(error)
					}
				]
			};
		}
	}

	const testResults: TestCaseResult[] = [];
	let allPassed = true;
	const opts: VariableCompareOptions = behavior.tolerance ?? {};

	for (const [name, expected] of Object.entries(behavior.expected_vars)) {
		const expectedDisplay = serializeForDisplay(expected);
		try {
			namespace.set('_chiphre_var_name', name);

			// Look up the variable inside the isolated namespace.
			// `dir()` with no args lists the namespace's keys when invoked
			// under `pyodide.runPythonAsync(code, { globals: namespace })`.
			// Using `eval(name)` rather than `globals()[name]` keeps the
			// helper symmetrical with how the student would inspect the
			// value in a REPL.
			const lookup = (await pyodide.runPythonAsync(
				`
_chiphre_name = _chiphre_var_name
if _chiphre_name in dir():
    _chiphre_lookup_result = {'exists': True, 'value': eval(_chiphre_name)}
else:
    _chiphre_lookup_result = {'exists': False, 'value': None}
_chiphre_lookup_result
`,
				{ globals: namespace }
			)) as PyProxy;

			const jsLookup = (
				lookup as PyProxy & {
					toJs: (opts: { dict_converter: typeof Object.fromEntries }) => unknown;
				}
			).toJs({ dict_converter: Object.fromEntries }) as {
				exists: boolean;
				value: unknown;
			};

			if (typeof (lookup as { destroy?: () => void }).destroy === 'function') {
				(lookup as { destroy: () => void }).destroy();
			}
			// Clean up the three scratch names the snippet wrote into the
			// student's namespace (same approach as the AST checker — keeps
			// the student's namespace pristine between iterations and avoids
			// surprising hits when `dir()` is consulted later).
			namespace.delete('_chiphre_var_name');
			namespace.delete('_chiphre_name');
			namespace.delete('_chiphre_lookup_result');

			if (!jsLookup.exists) {
				allPassed = false;
				testResults.push({
					passed: false,
					input: name,
					expected: expectedDisplay,
					diff: `La variable '${name}' n'est pas définie dans ton code.`
				});
				continue;
			}

			// Pyodide converts Python `None` to `undefined` when crossing the JS
			// boundary. The comparator treats `null` (= JSON for None) and
			// `undefined` as different types, so normalise here — at this point
			// `exists === true` guarantees the variable was assigned, so an
			// `undefined` slot can only mean the student wrote `x = None`.
			const actualJs = jsLookup.value === undefined ? null : jsLookup.value;

			const cmpResult = compareValue(expected, actualJs, opts);
			allPassed = allPassed && cmpResult.passed;
			testResults.push({
				passed: cmpResult.passed,
				input: name,
				expected: expectedDisplay,
				actual: serializeForDisplay(actualJs),
				...(cmpResult.diff ? { diff: cmpResult.diff } : {})
			});
		} catch (error) {
			try {
				namespace.delete('_chiphre_var_name');
				namespace.delete('_chiphre_name');
				namespace.delete('_chiphre_lookup_result');
			} catch {
				// Ignore cleanup errors
			}
			allPassed = false;
			testResults.push({
				passed: false,
				input: name,
				expected: expectedDisplay,
				error: error instanceof Error ? error.message : String(error)
			});
		}
	}

	return { valid: allPassed, test_results: testResults };
}

/**
 * Serialise a value for display in the validation result UI. Handles `Set`
 * (becomes an array preview) and `Map` (becomes a plain-object preview) so
 * that the JSON encoder doesn't choke. Anything else falls through to
 * `JSON.stringify`. On encoder failure (cyclic, PyProxy, …) returns the raw
 * string form so the UI never shows `undefined`.
 */
function serializeForDisplay(v: unknown): string {
	try {
		return JSON.stringify(v, (_, value) => {
			if (value instanceof Set) return Array.from(value);
			if (value instanceof Map) return Object.fromEntries(value);
			return value;
		});
	} catch {
		return String(v);
	}
}

/**
 * Run the reference_solution behavior layer (differential testing).
 *
 * Two phases:
 *   1. `fixed` cases — teacher-supplied `(args, expected)` pairs, run like
 *      `unit_test`. All errors are surfaced (no short-circuit) because the
 *      teacher chose those cases deliberately; the student deserves to see
 *      each verdict.
 *   2. `generator` cases — the teacher provides a Python expression that
 *      returns a tuple of args. We seed `random` with `seed + i` for each
 *      iteration (reproducibility across students). Both the reference
 *      function and the student function are called with deep-copied args
 *      (Q4: avoids in-place mutation contaminating the other call). We
 *      STOP at the first failure (Q1: counter-example focus, à la
 *      Hypothesis) and surface one explicit `TestCaseResult`. If all
 *      `count` generated cases pass, we emit a single synthetic
 *      "passed" result so the UI reflects that work happened.
 *
 * L230 : la solution du prof tourne et répond à tous les cas générés AVANT que
 * le programme de l'élève soit chargé, dans une portée (`refNs`) vidée ensuite.
 * Ses réponses ne vivent plus qu'en JS, où se fait la comparaison : l'élève ne
 * peut ni appeler la solution, ni lire une valeur attendue. Limite : un
 * programme joué plus tôt dans le même worker a pu remplacer une fonction
 * partagée (`random.seed`…) qui verrait passer la solution.
 *
 * @param namespace Isolated Python dict for the student code.
 */
async function runReferenceSolutionBehavior(
	pyodide: PyodideInterface,
	code: string,
	behavior: Extract<BehaviorCheck, { kind: 'reference_solution' }>,
	namespace: PyProxy
): Promise<{ valid: boolean; test_results: TestCaseResult[] }> {
	const fnName = behavior.function_name;
	const testResults: TestCaseResult[] = [];
	let allPassed = true;

	// 1. Sandbox namespace for the teacher reference. Cleared before the
	//    student code is loaded, and destroyed in `finally`.
	const refNs = newPyDict(pyodide);
	let prepared: PreparedCases | undefined;

	try {
		// 2. Load reference_code into refNs. Errors here are teacher-side
		//    bugs: surface a single global error and stop everything.
		try {
			// La valeur de la dernière ligne, si c'est une expression, est à libérer (L230)
			destroyIfProxy(await pyodide.runPythonAsync(behavior.reference_code, { globals: refNs }));
		} catch (error) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: `Solution de référence : ${
							error instanceof Error ? error.message : String(error)
						}`
					}
				]
			};
		}

		const refExists = (await pyodide.runPythonAsync(`'${fnName}' in dir()`, {
			globals: refNs
		})) as boolean;
		if (!refExists) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: `La fonction '${fnName}' n'est pas définie dans la solution de référence`
					}
				]
			};
		}

		// 3. Réponses de la solution, puis oubli de la solution (L230).
		if (behavior.generator) {
			prepared = await prepareGeneratedCases(pyodide, fnName, behavior.generator, refNs);
		}
		forgetScope(pyodide, refNs);

		// 4. Load student code into the validation namespace.
		try {
			await pyodide.runPythonAsync(code, { globals: namespace });
		} catch (error) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: error instanceof Error ? error.message : String(error)
					}
				]
			};
		}

		const studentExists = (await pyodide.runPythonAsync(`'${fnName}' in dir()`, {
			globals: namespace
		})) as boolean;
		if (!studentExists) {
			return {
				valid: false,
				test_results: [
					{
						passed: false,
						error: `La fonction '${fnName}' n'est pas définie`
					}
				]
			};
		}

		// 5. Run fixed cases — all errors surfaced (no short-circuit).
		if (behavior.fixed) {
			for (const tc of behavior.fixed.cases) {
				const result = await runOneFixedRefCase(pyodide, fnName, tc, namespace, behavior.tolerance);
				allPassed = allPassed && result.passed;
				testResults.push(
					redactIfHidden(
						{
							passed: result.passed,
							input: `${fnName}(${tc.args.map((a) => JSON.stringify(a)).join(', ')})`,
							expected: JSON.stringify(tc.expected),
							...(result.actualJson !== undefined ? { actual: result.actualJson } : {}),
							...(result.diff ? { diff: result.diff } : {}),
							...(result.error ? { error: result.error } : {})
						},
						tc.hidden === true
					)
				);
			}
		}

		// 6. Run generator cases — STOP at first failure (Q1).
		if (behavior.generator && prepared) {
			const generator = behavior.generator;
			let aborted = false;

			for (let i = 0; i < generator.count; i++) {
				const refCase = prepared.cases.at(i);
				if (!refCase) {
					// Generator or reference threw — global teacher-side error.
					testResults.push({
						passed: false,
						error: `Solution de référence ou générateur (seed=${generator.seed + i}) : ${prepared.teacherError ?? 'réponse absente'}`
					});
					allPassed = false;
					aborted = true;
					break;
				}

				const result = await runOneGeneratorRefCase(
					pyodide,
					fnName,
					listItem(prepared.argsList, i),
					refCase,
					generator.seed + i,
					namespace,
					behavior.tolerance
				);

				if (result.kind === 'student_error') {
					testResults.push({
						passed: false,
						input: `${fnName}(${refCase.argsRepr})`,
						error: result.error
					});
					allPassed = false;
					aborted = true;
					break;
				}

				if (!result.passed) {
					testResults.push({
						passed: false,
						input: `${fnName}(${refCase.argsRepr})`,
						expected: refCase.expectedRepr,
						actual: result.actualRepr,
						diff: 'La solution de référence et ta fonction divergent sur cette entrée.'
					});
					allPassed = false;
					aborted = true;
					break;
				}
			}

			// All generated cases passed.
			// Only emit a synthetic OK when the generator is the sole source
			// of tests — otherwise the fixed cases already populate the
			// counter, and adding a synthetic row would make "N/N tests
			// passent" double-count (1 synthetic = 20 actual cases).
			if (!aborted && !behavior.fixed) {
				testResults.push({
					passed: true,
					input: `(${generator.count} cas générés, seed=${generator.seed})`
				});
			}
		}

		return { valid: allPassed, test_results: testResults };
	} finally {
		clearPyDict(refNs);
		destroyIfProxy(refNs);
		if (prepared) {
			destroyIfProxy(prepared.argsList);
			clearPyDict(prepared.generatorScope);
			destroyIfProxy(prepared.generatorScope);
		}
	}
}

/**
 * Vide une portée, puis force le ramasse-miettes : une classe définie par la
 * solution se référence elle-même et survivrait au vidage.
 */
function forgetScope(pyodide: PyodideInterface, scope: PyProxy): void {
	clearPyDict(scope);
	const scratch = newPyDict(pyodide);
	try {
		pyodide.runPython('import gc\ngc.collect()', { globals: scratch });
	} finally {
		destroyIfProxy(scratch);
	}
}

/**
 * Tire les arguments de chaque cas et y fait répondre la solution du prof.
 * S'arrête à la première erreur (`teacherError`), qui n'est montrée que si
 * l'élève réussit les cas d'avant.
 *
 * Le hasard est refixé (même graine) juste avant l'appel de la solution, et de
 * nouveau juste avant celui de l'élève : un programme qui tire au hasard
 * (`randint`…) voit les mêmes nombres des deux côtés.
 */
async function prepareGeneratedCases(
	pyodide: PyodideInterface,
	fnName: string,
	generator: { code: string; count: number; seed: number },
	refNs: PyProxy
): Promise<PreparedCases> {
	const generatorScope = newPyDict(pyodide);
	const workScope = newPyDict(pyodide);
	const refFunc = refNs.get(fnName) as unknown;
	let generatorFn: unknown = undefined;
	try {
		workScope.set('_chiphre_ref_globals', refNs);
		workScope.set('_chiphre_gen_scope', generatorScope);
		await pyodide.runPythonAsync(GENERATOR_SCOPE_PY, { globals: workScope });

		try {
			await pyodide.runPythonAsync(`def _chiphre_gen_inputs():\n    return ${generator.code}\n`, {
				globals: generatorScope
			});
		} catch (error) {
			return {
				cases: [],
				teacherError: error instanceof Error ? error.message : String(error),
				argsList: pyodide.runPython('list()') as PyProxy,
				generatorScope
			};
		}
		generatorFn = generatorScope.get('_chiphre_gen_inputs');

		workScope.set('_chiphre_ref_func', refFunc);
		workScope.set('_chiphre_gen_inputs', generatorFn);
		workScope.set('_chiphre_count', generator.count);
		workScope.set('_chiphre_seed', generator.seed);
		await pyodide.runPythonAsync(CODER_PY, { globals: workScope });
		const json = (await pyodide.runPythonAsync(PREPARE_CASES_PY, {
			globals: workScope
		})) as string;
		const { cases, teacherError } = JSON.parse(json) as {
			cases: ReferenceCase[];
			teacherError: string | null;
		};
		return {
			cases,
			...(teacherError !== null ? { teacherError } : {}),
			argsList: workScope.get('_chiphre_cas_args') as PyProxy,
			generatorScope
		};
	} catch (error) {
		clearPyDict(generatorScope);
		destroyIfProxy(generatorScope);
		throw error;
	} finally {
		destroyIfProxy(refFunc);
		destroyIfProxy(generatorFn);
		clearPyDict(workScope);
		destroyIfProxy(workScope);
	}
}

/**
 * Un cas fixe de `reference_solution` : même chemin que `unit_test`, la valeur
 * attendue n'entre jamais dans Python (L230).
 */
async function runOneFixedRefCase(
	pyodide: PyodideInterface,
	fnName: string,
	tc: { args: unknown[]; expected: unknown },
	namespace: PyProxy,
	tolerance: UnitTestTolerance | undefined
): Promise<{ passed: boolean; actualJson?: string; diff?: string; error?: string }> {
	try {
		const actual = await callStudentFunction(pyodide, namespace, fnName, tc.args);
		const passed = unitTestValuesMatch(actual, tc.expected, tolerance);
		const actualJson = JSON.stringify(actual);
		return {
			passed,
			actualJson,
			...(passed ? {} : { diff: `attendu ${JSON.stringify(tc.expected)}, obtenu ${actualJson}` })
		};
	} catch (error) {
		return {
			passed: false,
			error: error instanceof Error ? error.message : String(error)
		};
	}
}

/**
 * Un cas généré : la fonction de l'élève, seule dans une portée jetable, sur
 * les arguments préparés ; comparaison en JS avec la réponse de la solution.
 */
async function runOneGeneratorRefCase(
	pyodide: PyodideInterface,
	fnName: string,
	args: unknown,
	refCase: ReferenceCase,
	seed: number,
	namespace: PyProxy,
	tolerance: UnitTestTolerance | undefined
): Promise<GeneratorCaseResult> {
	const callScope = newPyDict(pyodide);
	let studentFn: unknown = undefined;
	try {
		studentFn = namespace.get(fnName);
		callScope.set('_chiphre_fn', studentFn);
		callScope.set('_chiphre_args', args);
		callScope.set('_chiphre_seed', seed);
		await pyodide.runPythonAsync(CODER_PY, { globals: callScope });
		await pyodide.runPythonAsync(GENERATED_CALL_PY, { globals: callScope });

		const parsed = parseStudentJson(callScope.get('_chiphre_actual_json')) as {
			actual?: unknown;
			repr?: unknown;
		} | null;
		return {
			kind: 'compared',
			passed: codedValuesMatch(parsed?.actual, refCase.expected, tolerance),
			actualRepr: String(parsed?.repr)
		};
	} catch (error) {
		return {
			kind: 'student_error',
			error: error instanceof Error ? error.message : String(error)
		};
	} finally {
		destroyIfProxy(studentFn);
		destroyIfProxy(args);
		clearPyDict(callScope);
		destroyIfProxy(callScope);
	}
}
