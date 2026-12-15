---
couvre:
  - 'src/lib/math-terminal/**'
verifie: 2026-12-08
---

# `pnpm math` — le terminal (`src/lib/math-terminal/`)

> Chantier `registre-reference`, étape B (2026-12-02), branché sur la conduite de l'Atelier à
> l'étape D (PR D1 pour les lignes, PR D2 pour les commandes, 2026-12-05). Décisions :
> ADR [0046](../adr/0046-registre-en-langue-interne-une-porte-traduit.md) (la porte),
> [0048](../adr/0048-calcul-memoire-outils-trois-etages.md) (calcul, mémoire, outils).

`pnpm math` est un **outil**, au sens de l'ADR 0048 : il crée SA mémoire des objets
(`ObjectMemory`, sans rangement prêté) et passe par la porte du registre. Il n'a pas d'écran :
c'est la preuve que la mémoire des objets vit sans l'Atelier, hors de Vite (sous `tsx`). **La
réponse de l'Atelier fait foi** : toute ligne, commande comprise, passe par la même conduite
(`runInput`) et rend la même réponse, mot pour mot, sauf ce que seul l'écran sert.

## Trois usages

| Commande                         | Ce qu'elle fait                                                   |
| -------------------------------- | ----------------------------------------------------------------- |
| `pnpm math`                      | le terminal : une session, ligne après ligne, jusqu'à `.quit`     |
| `pnpm math "f(x) = 2x+3" "f(2)"` | rejoue les lignes dans une session neuve, écrit chaque réponse    |
| `pnpm math tree "x^2"`           | une sous-commande à un coup de `mathAST/cli/cli.ts`, sans session |

Les sous-commandes à un coup (`parse`, `tree`, `latex`, `custom`, `simplify`, `normal`, `hash`,
`equiv`, leurs raccourcis, `help`, toute option `-…`) sont celles de `src/lib/mathAST/cli/cli.ts`,
gardées telles quelles (Q-D4 : pour le développement) ; `ONE_SHOT` (`math-terminal/cli.ts`) en tient la liste. Tout autre premier
argument est une ligne à rejouer.

## Les fichiers

- `cli.ts` — l'entrée (`"math"` de `package.json`) : choisit entre terminal, rejeu et sous-commande.
- `terminal.ts` — `startTerminal` (readline, invite `math> `) et `replay` : lisent et écrivent,
  rien d'autre.
- `session.ts` — `createSession()` (une `ObjectMemory`, un `WebReplEngine` sans mémoire, et la
  `LineSession` de la conduite commune sur cette mémoire : `bareHolderOf`, `conduite/bare-holder.ts`) et
  `runLine(session, ligne)` → `{ text, quit? }`, testée sans terminal.

## Ce que fait une ligne

1. **Ligne vide** : rien. `.quit`, `.exit`, `.q`, `.quitter` : fin.
2. **Mots de la session** : `.objets` (une ligne par objet, suivie de son état s'il n'est pas
   prêt : `g(x) = b x — En attente de « b », …`), `.supprimer f` (`removeWithDependents` : ce qui
   en dépendait part avec, et c'est dit), `.renommer f g` (`rename`).
3. **Toute autre ligne, commande comprise,** passe par **la conduite de l'Atelier** (`runInput`,
   `conduite/line.ts`, étape D, PR D1 et D2 ; [conduite.md](conduite.md)) : mêmes contrôles dans le même ordre, même rangement
   dans la mémoire, même réponse. `session.ts` écrit seulement ce qu'elle rend : le texte d'un
   calcul ou d'un refus (suivi de sa note sur une ligne à elle), ou la ligne de l'objet rangé,
   comme sa carte l'écrit (`f(x) = x^2 sur [0 ; 5]`, `u(n+1) = 2u(n) avec u(0) = 3`,
   `d : y = 3x - 2`) ; un point donné par ses coordonnées et une grandeur s'écrivent comme leur
   réponse (`A = (0;0)` → `A(0 ; 0)`, `d = 5 km` → `d = 5 km`, pas `5[km]`) ; un point construit
   garde sa construction (`I = milieu(A, B)`). Une récurrence sans premier terme s'écrit
   `avec u(0) = 0` : c'est la valeur de la carte de l'Atelier, et le calcul s'en sert
   (`u(5)` → `0`). Les six genres se lisent donc : suites récurrentes et premier
   terme (`u(0) = 3`, `u_0 = 4`), « sur », fonctions par morceaux, points, courbes, constructions
   (`I = milieu(A, B)`), mesures (`AC`, `aire(A, B, C)`), listes (`.stats L`), grandeurs
   (`d = 5 km`, `3 km`, `3 km en m`, `2 h 30 min` puis `.convertir min`), avec les garde-fous de
   l'Atelier (`ln x`, `mediane(L)`, `(1 ; 2)`, `A(1 ; 2)`, `a := 2`). Une ligne de calcul s'écrit
   comme dans l'Atelier, sans « (variables: …) » (`g(2)` → `2b`).
4. **Une commande** : la même conduite (PR D2), donc le catalogue de l'Atelier (noms français,
   raccourcis arbitrés par lui : `.s` simplifie, `.h` est l'aide), ses refus et ses listes
   (`.valeurs`, `.fonctions`). Différences, toutes dues à l'absence d'écran :
   - **`.aide`** est celle de l'Atelier (`studentHelpText`), précédée des mots de la session, sans
     les commandes de l'écran seul ; `.aide dev` montre la liste du registre (« MathAST CAS »).
   - **L'écran seul** (`SCREEN_COMMANDS`, `conduite/line.ts` ; Q-D2) : `.simuler`, `.fréquence`,
     `.échantillons`, `.croiser`, `.filtrer`, `.comparer`, `.relever`, `.exporter` répondent
     « .simuler : seulement dans l'Atelier. ». Elles rangent des listes pour la grille et les
     graphiques, ou téléchargent l'historique.
   - **`.tabuler f de 0 à 3`** : sans grille, le tableau du registre, en texte.
   - **Une loi** (`.binomiale X 10 0,3`) : la phrase, puis E, V, σ sur les lignes suivantes (dans
     l'Atelier, ils sont sur la scène).
   - Une commande de calcul n'écrit pas ses lignes « LaTeX: », « Custom: », « Hash: »
     (`withoutOtherWritings`) ; les commandes d'écriture (`parse`, `tree`, `latex`, `custom`,
     `normal`, `hash`) gardent tout.
     Les écritures de l'ancien sac (`.def`, `.let`, `.undef`, `.unset`, `.clear`, `.inv`, `.def'` et
     leurs raccourcis) répondent ce qu'il faut taper à la place (Q-B5).

Le mode exact / décimal et la dernière réponse (`.arbre` tapé seul, `.convertir m`) sont tenus par
la mémoire de la session (PR C9a) ; la loi posée par `.binomiale X 10 0,3` aussi (`P(X ⩽ 3)` la
relit, PR C8b). Ni tracé, ni curseur, ni « Garder », ni étapes : pas d'écran. Pas de grille non
plus : `B2+1` se lit comme un calcul.

## Les phrases communes

Une phrase que la conduite dit à tous les outils ne nomme pas de lieu (Q-D3) : « « z » n'existe
pas. », « a vaut déjà 2 : efface a avant. ». Les phrases de l'écran seul (grille, `.relever`,
Python) gardent « dans l'atelier ».

## Tests

- `__tests__/session.test.ts` — les comportements B1 à B12 de la phase 0, une ligne → un texte.
- `__tests__/pnpm-math-complet.test.ts` — étape D (D-N1 à D-N7) : chaque enchaînement joué dans
  l'Atelier ET dans `pnpm math`, chaque calcul ou refus comparé mot pour mot ; plus aucun « pas
  encore ».
- `__tests__/commandes-par-la-conduite.test.ts` — PR D2 : les commandes jouées des deux côtés,
  l'écran seul refusé, `.aide`, les phrases sans lieu, l'écriture des points et des grandeurs.
- `__tests__/commandes-hypotheses-et-refus.test.ts`, `commandes-tapees-seules.test.ts`, `evaluer-apres-une-expression.test.ts`, `valeur-absolue-par-la-conduite.test.ts` — les écarts du registre
  rejoués par la conduite.
- `__tests__/sans-ecran.test.ts` — aucun fichier du dossier ne charge Svelte ni un module à
  runes ; `pnpm math` lancé pour de bon sous `tsx` (rejeu, sous-commande à un coup). Ce second
  test a trouvé que la mémoire lisait `import.meta.env.DEV`, absent hors de Vite
  (`atelier/parse.ts`, `atelier/engine.ts` : `import.meta.env?.DEV`).
