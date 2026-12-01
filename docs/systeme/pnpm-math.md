---
couvre:
  - 'src/lib/math-terminal/**'
---

# `pnpm math` — le terminal (`src/lib/math-terminal/`)

> Chantier `registre-reference`, étape B (2026-12-02). Décisions :
> ADR [0046](../adr/0046-registre-en-langue-interne-une-porte-traduit.md) (la porte),
> [0048](../adr/0048-calcul-memoire-outils-trois-etages.md) (calcul, mémoire, outils).

`pnpm math` est un **outil**, au sens de l'ADR 0048 : il crée SA mémoire des objets
(`ObjectMemory`, sans rangement prêté) et passe par la porte du registre. Il n'a pas d'écran :
c'est la preuve que la mémoire des objets vit sans l'Atelier, hors de Vite (sous `tsx`).

## Trois usages

| Commande                         | Ce qu'elle fait                                                   |
| -------------------------------- | ----------------------------------------------------------------- |
| `pnpm math`                      | le terminal : une session, ligne après ligne, jusqu'à `.quit`     |
| `pnpm math "f(x) = 2x+3" "f(2)"` | rejoue les lignes dans une session neuve, écrit chaque réponse    |
| `pnpm math tree "x^2"`           | une sous-commande à un coup de `mathAST/cli/cli.ts`, sans session |

Les sous-commandes à un coup (`parse`, `tree`, `latex`, `custom`, `simplify`, `normal`, `hash`,
`equiv`, leurs raccourcis, `help`, toute option `-…`) sont celles de `src/lib/mathAST/cli/cli.ts`,
inchangées jusqu'à l'étape D ; `ONE_SHOT` (`cli.ts`) en tient la liste. Tout autre premier
argument est une ligne à rejouer.

## Les fichiers

- `cli.ts` — l'entrée (`"math"` de `package.json`) : choisit entre terminal, rejeu et sous-commande.
- `terminal.ts` — `startTerminal` (readline, invite `math> `) et `replay` : lisent et écrivent,
  rien d'autre.
- `session.ts` — `createSession()` (une `ObjectMemory`, un `WebReplEngine`) et
  `runLine(session, ligne)` → `{ text, quit? }`. Toute la conduite est là, testée sans terminal.

## Ce que fait une ligne

1. **Ligne vide** : rien. `.quit`, `.exit`, `.q`, `.quitter` : fin.
2. **Mots de la session** : `.objets` (une ligne par objet, suivie de son état s'il n'est pas
   prêt : `g(x) = b x — En attente de « b », …`), `.supprimer f` (`removeWithDependents` : ce qui
   en dépendait part avec, et c'est dit), `.renommer f g` (`rename`).
3. **Définition** — `f(x) = 2x+3`, `f(t) = t^2`, `u(n) = 2n+1`, `u_n = 2n+1`, `a = 2` : un geste
   de la mémoire (`create` ou `update`). `a = 2` crée la valeur, comme dans l'Atelier. La réponse
   est la ligne de l'objet, écrite dans sa lettre. Refus : ceux de la mémoire et des règles de
   nom de l'Atelier (nom réservé, lettre prise, objet qui se cite), plus « « a » est déjà une
   valeur. » quand le genre changerait.
4. **Tout le reste** : le registre, par sa porte (`executeTyped` : virgule décimale à l'aller et
   au retour), après traduction du nom français de la commande (`resolveCommand`). `.aide` seule
   fait précéder l'aide du registre des mots de la session.

## Limites de l'étape B (écrites dans le code, levées à l'étape C)

- **Genres lus** : valeur, fonction, suite explicite. Points, listes, « sur [0;5] », fonctions
  par morceaux et suites récurrentes sont refusés d'une phrase (« … : pas encore dans pnpm math. »).
- **La recopie** : avant chaque calcul, `syncEngine` (`atelier/engine.ts`) recopie les objets
  prêts de la mémoire dans le sac du registre — le mécanisme de l'Atelier, que le contexte de
  calcul remplacera. Un objet en attente ou en erreur n'est pas recopié : une ligne de calcul qui
  le cite (`g(2)`, `.dériver g`) reçoit sa ligne et son état (`g(x) = b x — En attente de « b »,
…`), sans aller au registre (`unreadyCitedIn`, lu sur le texte).
- **Rien à côté de la mémoire** : les lignes qui écriraient le sac du registre sont refusées avec
  ce qu'il faut taper à la place — `.def`, `.def'`, `.let`, `.inv` (écrire `f(x) = …`, `a = 2`),
  `.undef`, `.unset`, `.clear` (`.supprimer f`), `.fns`, `.vars` (`.objets`), `a := 2`, `b <- 5`.
  Après chaque calcul, le sac est remis tel que la recopie l'avait laissé (`calculate`) : un nom
  que le registre rangerait ou réécrirait de lui-même ne reste pas ; le mode exact / décimal, si.
- **Refusés aussi d'une phrase** : courbe (`d : y = 3x-2` ; `6 : 3` reste la division), fonction
  de plusieurs variables (`f(x,y) = …`), grandeur
  (`d = 5 km`), dérivée définie à la main (`f'(x) = …` → « elle se calcule : .dériver f »).
- Un refus du registre qui ne porte son message que dans `error` (`.résoudre 2+2`) est écrit.
- **Habillage** : une commande de calcul n'écrit pas ses lignes « LaTeX: », « Custom: »,
  « Hash: » (`withoutOtherWritings`) ; les commandes d'écriture (`parse`, `tree`, `latex`,
  `custom`, `normal`, `hash`) gardent tout.
- **La lecture d'une définition** (`define`) est une version courte de `defineObject`
  (`atelier/calcul.ts`), qui deviendra un geste de la mémoire.

## Tests

- `__tests__/session.test.ts` — les comportements B1 à B12 de la phase 0, une ligne → un texte.
- `__tests__/sans-ecran.test.ts` — aucun fichier du dossier ne charge Svelte ni un module à
  runes ; `pnpm math` lancé pour de bon sous `tsx` (rejeu, sous-commande à un coup). Ce second
  test a trouvé que la mémoire lisait `import.meta.env.DEV`, absent hors de Vite
  (`atelier/parse.ts`, `atelier/engine.ts` : `import.meta.env?.DEV`).
