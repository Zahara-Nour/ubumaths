---
couvre:
  - 'src/lib/math-terminal/**'
---

# `pnpm math` — le terminal (`src/lib/math-terminal/`)

> Chantier `registre-reference`, étape B (2026-12-02), branché sur la conduite de l'Atelier à
> l'étape D (PR D1, 2026-12-05). Décisions :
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
- `session.ts` — `createSession()` (une `ObjectMemory`, un `WebReplEngine` sans mémoire, et la
  `LineSession` de la conduite commune sur cette mémoire : `holderOf`) et
  `runLine(session, ligne)` → `{ text, quit? }`, testée sans terminal.

## Ce que fait une ligne

1. **Ligne vide** : rien. `.quit`, `.exit`, `.q`, `.quitter` : fin.
2. **Mots de la session** : `.objets` (une ligne par objet, suivie de son état s'il n'est pas
   prêt : `g(x) = b x — En attente de « b », …`), `.supprimer f` (`removeWithDependents` : ce qui
   en dépendait part avec, et c'est dit), `.renommer f g` (`rename`).
3. **Toute autre ligne** passe par **la conduite de l'Atelier** (`runInput`,
   `atelier/calcul.ts`, étape D, PR D1) : mêmes contrôles dans le même ordre, même rangement
   dans la mémoire, même réponse. `session.ts` écrit seulement ce qu'elle rend : le texte d'un
   calcul ou d'un refus (suivi de sa note sur une ligne à elle), ou la ligne de l'objet rangé,
   comme sa carte l'écrit (`f(x) = x^2 sur [0 ; 5]`, `u(n+1) = 2u(n) avec u(0) = 3`,
   `d : y = 3x - 2`, `A = (0;0)`). Les six genres se lisent donc : suites récurrentes et premier
   terme (`u(0) = 3`, `u_0 = 4`), « sur », fonctions par morceaux, points, courbes, constructions
   (`I = milieu(A, B)`), mesures (`AC`, `aire(A, B, C)`), listes (`.stats L`), grandeurs
   (`d = 5 km`, `3 km`, `3 km en m`, `2 h 30 min` puis `.convertir min`), avec les garde-fous de
   l'Atelier (`ln x`, `mediane(L)`, `(1 ; 2)`, `A(1 ; 2)`, `a := 2`). Une ligne de calcul s'écrit
   comme dans l'Atelier, sans « (variables: …) » (`g(2)` → `2b`).
4. **Une commande** : le registre, par sa porte (`executeTyped` : virgule décimale à l'aller et
   au retour), après traduction du nom français de la commande (`resolveCommand`), avec le
   contexte de calcul de la mémoire (`consoleContextOf`). `.aide` seule fait précéder l'aide du
   registre des mots de la session. Les écritures de l'ancien sac (`.def`, `.let`, `.undef`,
   `.unset`, `.clear`, `.inv`, `.def'`, `.fns`, `.vars` et leurs raccourcis) répondent ce qu'il
   faut taper à la place. Une commande de calcul n'écrit pas ses lignes « LaTeX: », « Custom: »,
   « Hash: » (`withoutOtherWritings`) ; les commandes d'écriture (`parse`, `tree`, `latex`,
   `custom`, `normal`, `hash`) gardent tout. Un refus qui ne porte son message que dans `error`
   (`.résoudre 2+2`) est écrit.

Le mode exact / décimal et la dernière réponse (`.arbre` tapé seul, `.convertir m`) sont tenus par
la mémoire de la session (PR C9a) ; la loi posée par `.binomiale X 10 0,3` aussi (`P(X ⩽ 3)` la
relit, PR C8b). Ni tracé, ni curseur, ni « Garder », ni étapes : pas d'écran. Pas de grille non
plus : `B2+1` se lit comme un calcul.

## Ce qui reste à l'étape D (PR D2)

Les commandes passent encore par le registre seul : `.aide` y est celle du registre (« MathAST
CAS »), `.simuler`, `.relever`… répondent « Commande inconnue : .simulate », et cinq phrases
communes disent « dans l'atelier ». La PR D2 les fait passer par la conduite (aide de l'Atelier,
refus d'une phrase des commandes de données, phrases sans lieu), avec les gardes et la doc versée.

## Tests

- `__tests__/session.test.ts` — les comportements B1 à B12 de la phase 0, une ligne → un texte.
- `__tests__/pnpm-math-complet.test.ts` — étape D (D-N1 à D-N7) : chaque enchaînement joué dans
  l'Atelier ET dans `pnpm math`, chaque calcul ou refus comparé mot pour mot.
- `__tests__/sans-ecran.test.ts` — aucun fichier du dossier ne charge Svelte ni un module à
  runes ; `pnpm math` lancé pour de bon sous `tsx` (rejeu, sous-commande à un coup). Ce second
  test a trouvé que la mémoire lisait `import.meta.env.DEV`, absent hors de Vite
  (`atelier/parse.ts`, `atelier/engine.ts` : `import.meta.env?.DEV`).
