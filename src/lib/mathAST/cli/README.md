# MathAST CLI

Command-line interface for parsing and displaying mathematical expressions. Supports both LaTeX and custom syntax input.

## Quick Start

```bash
# Parse expression (shows AST tree + LaTeX + custom syntax)
pnpm math "x^2 + 3x - 5"

# Parse with specific input format
pnpm math --format=latex "\frac{a}{b}"
pnpm math --format=custom "a/b"

# Start interactive REPL
pnpm math
```

## Commands

### Parse (default)

Parse an expression and display AST tree, LaTeX, and custom syntax output.

```bash
pnpm math "x^2 + 3x - 5"
pnpm math parse "x^2 + 3x - 5"
pnpm math p "x^2 + 3x - 5"

# Force input format
pnpm math parse --format=latex "\frac{a}{b}"
pnpm math parse --format=custom "a/b"
```

**Output:**

```
Addition
├─ left:
│  └─ Superscript
│     ├─ base:
│     │  └─ Variable: x
│     └─ exponent:
│        └─ Number: 2
└─ right:
   └─ Multiplication [implicit]
      ├─ left:
      │  └─ Number: 3
      └─ right:
         └─ Variable: x

LaTeX:  x^2 + 3 x - 5
Custom: x^2+3x-5
```

### Tree

Display only the AST tree.

```bash
pnpm math tree "\frac{a}{b}"
pnpm math t "\frac{a}{b}"

# Disable colors
pnpm math tree "\frac{a}{b}" --no-colors
```

### LaTeX

Output only the LaTeX representation.

```bash
pnpm math latex "\sqrt{x^2 + 1}"
pnpm math l "\sqrt{x^2 + 1}"

# Include metadata (colors, styles)
pnpm math latex "\sqrt{x}" --metadata

# Parse custom syntax, output LaTeX
pnpm math latex --format=custom "sqrt(x^2+1)"
```

### Custom

Output only the custom syntax representation.

```bash
pnpm math custom "\frac{a}{b}"
pnpm math c "\frac{a}{b}"
# Output: a/b

# Include metadata (colors)
pnpm math custom "\sqrt{x}" --metadata

# Parse custom syntax, output custom
pnpm math custom --format=custom "2x^2+3x+1"
```

### Simplify

Simplify a mathematical expression and display the canonical form.

```bash
pnpm math simplify "2x + 3x"
pnpm math s "2x + 3x"
pnpm math simp "x^2 - x^2 + 5"
```

**Output:**

```
Simplified: 5x
LaTeX:  5 x
Custom: 5x
Hash:   V(x)*5
```

### Normal

Display the detailed normal form structure of an expression, including a simplified human-readable version.

```bash
pnpm math normal "2x + 3x"
pnpm math n "x^2 + 2x + 1"
pnpm math norm "(a+b)^2"
```

**Output:**

```
NormalForm:
  Numerator:
    Term 1: coefficient=5, monomial=[x^1]
  Denominator: [1]

Simplified: 5x
Hash:       5*V(x)
```

### Hash

Compute the canonical hash of an expression. Equivalent expressions have identical hashes.

```bash
pnpm math hash "2x + 3x"
pnpm math h "5x"
```

**Output:**

```
Hash: V(x)*5
```

### Equiv

Check if two mathematical expressions are equivalent. Supports two syntaxes:

```bash
# Two argument syntax
pnpm math equiv "2x + 3x" "5x"
pnpm math eq "x^2 - 1" "(x+1)(x-1)"

# === operator syntax (single argument)
pnpm math "2x + 3x === 5x"
pnpm math "(a+b)^2 === a^2 + 2ab + b^2"
```

**Output:**

```
Equivalent: true

Expression 1: 2x + 3x
  Hash: V(x)*5

Expression 2: 5x
  Hash: V(x)*5
```

### Terminal interactif

`pnpm math` seul ouvre un terminal, et `pnpm math "f(x) = 2x+3" "f(2)"` rejoue des lignes. Ce
terminal ne vit plus ici depuis le 2026-12-02 (registre-reference, étape B : `repl.ts` et
`startRepl` retirés) : voir `src/lib/math-terminal/` et `docs/systeme/pnpm-math.md`. Il a sa
mémoire des objets : on y définit en écrivant (`f(x) = 2x+3`, `a = 2`) ; `.let`, `.def`, `.vars`,
`.fns`, `.unset`, `.undef`, `.clear` y répondent ce qu'on tape à la place (elles sont retirées du
registre depuis la PR C9b), et les bascules `.latex` / `.custom` / `.auto` comme `a === b`
n'existent plus.

### Couleurs : terminal seulement

Les commandes servent aussi à l'atelier, dans le navigateur. Elles écrivent leurs mises en valeur
par la palette de `core/terminal-colors.ts` (`colors.bold`, `colors.cyan`…), qui rend le **texte
brut** par défaut. Seul le point d'entrée du terminal (`cli.ts`) y branche `chalk`
par `useChalkColors()` (`terminal-palette.ts`). Ne jamais importer `chalk` ailleurs : il partirait
dans le code de l'atelier (garde : `__tests__/core/terminal-colors.test.ts`).

## Supported LaTeX Syntax

### Basic

| Type          | Examples                              |
| ------------- | ------------------------------------- |
| Numbers       | `42`, `3.14`, `.5`                    |
| Variables     | `x`, `y`, `velocity`                  |
| Greek letters | `\alpha`, `\beta`, `\Delta`, `\Omega` |
| Symbols       | `\infty`, `\partial`, `\nabla`        |

### Operations

| Type           | Examples                                            |
| -------------- | --------------------------------------------------- |
| Addition       | `x + y`                                             |
| Subtraction    | `x - y`                                             |
| Multiplication | `x * y`, `x \cdot y`, `x \times y`, `xy` (implicit) |
| Division       | `x / y`, `\frac{x}{y}`                              |
| Power          | `x^2`, `x^{n+1}`                                    |
| Subscript      | `x_1`, `x_{ij}`                                     |

### Functions

| Type                | Examples                         |
| ------------------- | -------------------------------- |
| Trigonometric       | `\sin(x)`, `\cos(x)`, `\tan(x)`  |
| Inverse trig        | `\arcsin(x)`, `\arccos(x)`       |
| Logarithmic         | `\ln(x)`, `\log(x)`, `\log_2(x)` |
| Exponential         | `\exp(x)`                        |
| Square root         | `\sqrt{x}`, `\sqrt[3]{x}`        |
| Powers of functions | `\sin^2(x)`, `\cos^{-1}(x)`      |

### Relations

| Type          | Examples                                 |
| ------------- | ---------------------------------------- |
| Equality      | `x = 5`                                  |
| Inequalities  | `x < y`, `x > y`, `x \leq y`, `x \geq y` |
| Not equal     | `x \neq y`                               |
| Approximation | `x \approx y`                            |

### Delimiters

| Type | Examples |
| -------------- | ----------------------------- | --- | --------- | -------- | --- |
| Parentheses | `(x + y)`, `\left( x \right)` |
| Absolute value | `                            | x   |`, `\left | x \right | ` |

## Supported Custom Syntax

Custom syntax is an ASCII Math-style format that's easier to type.

> **Auto-detection**: Functions like `sqrt(x)`, `sin(x)`, `cos(x)`, `ln(x)`, etc. are automatically detected as custom syntax and don't require the `.custom` mode.

### Basic

| Type          | Examples                  |
| ------------- | ------------------------- |
| Numbers       | `42`, `3.14`              |
| Variables     | `x`, `y`                  |
| Greek letters | `\pi`, `\alpha`, `\theta` |

### Operations

| Type           | Examples                |
| -------------- | ----------------------- |
| Addition       | `x + y`                 |
| Subtraction    | `x - y`                 |
| Multiplication | `2x`, `x*y`             |
| Fraction       | `a/b` (tight binding)   |
| Inline div     | `a:/b` (multiplicative) |
| Ratio          | `a:b`                   |
| Power          | `x^2`, `x^{n+1}`        |
| Subscript      | `x_1`, `x_{ij}`         |

### Functions

| Type          | Examples                      |
| ------------- | ----------------------------- |
| Trigonometric | `sin(x)`, `cos(x)`, `tan(x)`  |
| Logarithmic   | `ln(x)`, `log(x)`, `log_2(x)` |
| Square root   | `sqrt(x)`, `sqrt[3](x)` (nth) |
| Absolute      | `\|x\|`                       |
| Powers        | `sin^2(x)`                    |

### Colors and Units

| Type   | Examples                       |
| ------ | ------------------------------ |
| Colors | `@red{x}`, `@#FF0000{x}`       |
| Units  | `5[m]`, `10[m/s]`, `v[kg*m/s]` |

### Grouping

Use `{...}` for transparent grouping:

```
{a+b}/c    # (a+b)/c as a fraction
x^{n+1}    # x to the power of n+1
```

## Examples

### Simple Expressions

```bash
pnpm math "x + y"
pnpm math "2x + 3"
pnpm math "x^2 - 1"
```

### Fractions

```bash
pnpm math "\frac{1}{2}"
pnpm math "\frac{x+1}{x-1}"
pnpm math "\frac{a}{b} + \frac{c}{d}"
```

### Functions

```bash
pnpm math "\sin(x)"
pnpm math "\cos^2(x) + \sin^2(x)"
pnpm math "\log_2(8)"
pnpm math "\sqrt{x^2 + y^2}"
```

### Complex Expressions

```bash
pnpm math "x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"
pnpm math "\int_0^1 x^2 dx"
pnpm math "\sum_{i=1}^n i^2"
```

## Programmatic Usage

```typescript
import { parse, createDefaultRegistry } from '$lib/mathAST/cli';

// Parse expression
const result = parse('x^2 + y');
if (result.ast) {
	console.log('Parsed successfully');
	console.log('Format:', result.inputFormat);
}

// Handle errors
if (result.errors.length > 0) {
	for (const err of result.errors) {
		console.error(`Error: ${err.message} at position ${err.position}`);
	}
}

// Use commands programmatically
const registry = createDefaultRegistry();
const treeCmd = registry.get('tree');

if (treeCmd && result.ast) {
	const output = treeCmd.execute({
		ast: result.ast,
		input: 'x^2 + y',
		format: 'latex',
		options: { colors: false },
		isRepl: false
	});
	console.log(output.output);
}
```

## Architecture

```
cli/
├── index.ts           # Public exports
├── types.ts           # Type definitions
├── cli.ts             # Commander entry point
├── core/
│   ├── input-detector.ts   # LaTeX detection
│   ├── pipeline.ts         # Parse pipeline
│   ├── output-formatter.ts # Chalk formatting
│   └── command-registry.ts # Command registry
└── commands/
    ├── base-command.ts       # Abstract base class
    ├── parse.command.ts      # Parse + display
    ├── tree.command.ts       # AST tree output
    ├── latex.command.ts      # LaTeX output
    ├── custom.command.ts     # Custom syntax output
    ├── simplify.command.ts   # Simplify expression
    ├── normal.command.ts     # Normal form display
    ├── hash.command.ts       # Canonical hash
    ├── equiv.command.ts      # Equivalence check
    └── help.command.ts       # Help command
```

## Adding New Commands

1. Create a new command file:

```typescript
// commands/simplify.command.ts
import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult } from '../types';

export class SimplifyCommand extends BaseCommand {
	readonly name = 'simplify';
	readonly aliases = ['s', 'simp'] as const;
	readonly description = 'Simplify mathematical expression';
	readonly usage = 'simplify <expression>';

	execute(ctx: CommandContext): CommandResult {
		if (!ctx.ast) {
			return {
				success: false,
				output: '',
				error: { code: 'NO_AST', message: 'No expression to simplify' }
			};
		}

		// Implement simplification logic
		const simplified = rewrite(ctx.ast, { toward: 'reduced' }).result;

		return {
			success: true,
			output: toLatex(simplified),
			ast: simplified
		};
	}
}
```

2. Export from `commands/index.ts`:

```typescript
export { SimplifyCommand } from './simplify.command';
```

3. Register in `createDefaultRegistry()`:

```typescript
import { SimplifyCommand } from './simplify.command';

export function createDefaultRegistry(): CommandRegistry {
	const registry = new CommandRegistry();
	// ... existing commands ...
	registry.register(new SimplifyCommand());
	return registry;
}
```

The new command is now available:

- CLI: `pnpm math simplify "x + x"`
- REPL: `.simplify` or `.s`
