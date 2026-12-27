---
rubrique: outils
couvre:
  - 'src/lib/math-terminal/**'
verifie: 2026-12-08
---

# L'Atelier dans le terminal

> Chantier `registre-reference`, étape B (2026-12-02), branché sur la conduite de l'Atelier à
> l'étape D (PR D1 pour les lignes, PR D2 pour les commandes, 2026-12-05). Décisions :
> ADR [0046](../adr/0046-registre-en-langue-interne-une-porte-traduit.md) (la porte),
> [0048](../adr/0048-calcul-memoire-outils-trois-etages.md) (calcul, mémoire, outils).

## En clair

### Ce que ça fait

`pnpm math`, c'est **l'Atelier sans écran**, dans le terminal du Mac. On tape une ligne, on lit
la réponse : **la même que dans l'Atelier, mot pour mot**. Il ne sert ni aux élèves ni au prof ;
c'est un outil de travail pour David et pour Claude.

**Il se lance de trois façons** :

| Ce qu'on tape                    | Ce qui se passe                                                            |
| -------------------------------- | -------------------------------------------------------------------------- |
| `pnpm math`                      | une séance : on tape ligne après ligne, jusqu'à `.quit`                    |
| `pnpm math "f(x) = 2x+3" "f(2)"` | les lignes sont jouées l'une après l'autre, chaque réponse est écrite      |
| `pnpm math tree "x^2"`           | un outil de développement : la structure d'une formule, vue de l'intérieur |

**Il se souvient de ce qu'on définit**, comme les cartes de l'Atelier : fonctions, suites, points,
listes, grandeurs (`d = 5 km`). Un objet qui dépend d'une lettre pas encore définie est **en
attente**, et c'est dit : `g(x) = b x` répond « En attente de « b », qui n'est pas encore
défini. ». Exemple d'une séance (`math>` est l'invite, la réponse est dessous) :

```
math> f(x) = 2x+3
f(x) = 2x+3
math> f(2)
7
math> u(n+1) = 2u(n)
u(n+1) = 2u(n) avec u(0) = 0
math> u(0) = 3
u(n+1) = 2u(n) avec u(0) = 3
math> u(5)
96
math> 3 km en m
3 km = 3000 m
math> .binomiale X 10 0,3
X suit B(10 ; 0,3)
E(X) = 3
V(X) = 2,1
σ(X) ≈ 1,45
math> P(X <= 3)
P(X ⩽ 3) ≈ 0,650
```

**Il a quatre mots à lui** : `.objets` (la liste de ce qui est défini, avec son état),
`.supprimer f` (f part, avec ce qui dépendait de f, et c'est dit), `.renommer f g`, `.quit`
(`.exit`, `.q` et `.quitter` marchent aussi).

**Toutes les commandes de l'Atelier y sont** (`.résoudre`, `.dériver`, `.factoriser`,
`.convertir`…), avec les mêmes noms français, les mêmes raccourcis, les mêmes refus et les mêmes
conseils (`ln x` → « écris ln(x) avec des parenthèses »). `.aide` donne l'aide de l'Atelier,
précédée d'un court rappel des mots de la séance. Les différences viennent toutes de l'absence d'écran :

- **ce qui ne vit qu'à l'écran est refusé** : simuler, fréquences, échantillons, croiser,
  filtrer, comparer, relever, exporter répondent « seulement dans l'Atelier » ; pas de courbe, pas de curseur, pas d'étapes, pas de
  grille ;
- **un tableau de valeurs** (`.tabuler f de 0 à 3`) s'écrit en texte, ligne par ligne ;
- **une loi de probabilité** écrit son espérance, sa variance et son écart type à la suite (dans
  l'Atelier, ils sont à côté) ;
- **les anciennes écritures** (`.def`…) répondent ce qu'il faut taper à la place.

Pas d'image ici : `pnpm math` n'a pas d'écran.

### Comment s'en servir

**L'élève, le prof, le parent** : ils ne le voient jamais.

**David** :

- **Essayer un calcul vite**, sans ouvrir le site : `pnpm math "2/3 + 1/4"` depuis le dossier du
  projet (réponse : `11/12`). Virgule décimale et « ; » s'écrivent comme dans l'Atelier.
- **Rejouer un enchaînement** qui pose problème, en donnant toutes ses lignes d'un coup : les
  réponses se copient et se collent dans un message.
- **Regarder comment une formule est comprise** : `pnpm math tree "…"` (ou `parse`, `latex`…).
  Ces outils de développement sont gardés tels qu'ils étaient, en anglais ; `pnpm math help` les
  liste.

**Claude** s'en sert pour sonder le moteur avant d'écrire une doc ou de corriger un écart. Mais
**la réponse de l'Atelier fait foi** : en cas de doute, c'est l'Atelier qu'on regarde.

### Les décisions et pourquoi

- **Une seule porte traduit l'écriture française** (2026-11-29) : virgule décimale, « ; » et « ° »
  sont traduits à un seul endroit, devant le moteur, pour l'Atelier comme pour `pnpm math`. Avant,
  chaque commande lisait la virgule à sa façon, et une commande sur deux l'oubliait.
- **Trois étages : le calcul, la mémoire, les outils** (2026-12-01) : le moteur calcule ; la
  mémoire tient les objets et leurs liens ; l'Atelier, `pnpm math` et la future calculatrice sont
  des outils posés dessus. Avant, `pnpm math` passait par son propre chemin : pas de virgule
  décimale, pas de suites par récurrence, et des réponses qui différaient de l'Atelier.
- **`pnpm math` a sa propre mémoire, sans écran** (2026-12-02) : c'est la preuve que la mémoire
  des objets marche sans l'Atelier, donc qu'elle pourra servir à la calculatrice. Un test lance
  `pnpm math` pour de bon ; il a trouvé un vrai défaut : la mémoire lisait un indicateur propre à
  l'outil qui construit le site, et plantait hors de lui.
- **Toute ligne passe par le même chemin que dans l'Atelier** (2026-12-05) : calculs, définitions
  et commandes. Des tests jouent chaque enchaînement des deux côtés et comparent les réponses mot
  pour mot.
- **Les phrases communes ne nomment pas de lieu** (2026-12-05) : « « z » n'existe pas. » se lit
  aussi bien dans l'Atelier que dans le terminal ; seules les phrases propres à l'écran disent
  « dans l'Atelier ».
- **Les outils de développement restent tels quels** (2026-12-05) : `tree`, `parse`, `latex`…
  servent au développement, pas aux élèves ; ils n'ont pas été traduits.

### Ce qu'on pourrait améliorer

- **`.dériver` rappelle encore la question** : `d/dx(x^3/2) = {3x^2}/2`, là où l'Atelier affiche la
  dérivée seule.

## Principe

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
   - **`.simplifier`, `.taylor`, `.intégrer`** écrivent la réponse seule, celle que l'Atelier compose
     en formule (V326, V327) : `2x+1`, `1+x+{1/2}x^2`, `{1/3}x^3 + C`, `1/3` pour une intégrale
     bornée (sans sa primitive), `≈ 0,7468`. C'est le champ `answerText` du registre, transporté par
     la conduite ; `output` garde le texte du moteur. Les accolades sont voulues : `{1/4}x^2` lève
     l'ambiguïté sans parenthèses inutiles une fois la formule composée.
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
- `__tests__/reponse-seule.test.ts` — V326, V327 : la réponse seule de `.simplifier`, `.taylor`, `.intégrer`.
- `__tests__/sans-ecran.test.ts` — aucun fichier du dossier ne charge Svelte ni un module à
  runes ; `pnpm math` lancé pour de bon sous `tsx` (rejeu, sous-commande à un coup). Ce second
  test a trouvé que la mémoire lisait `import.meta.env.DEV`, absent hors de Vite
  (`atelier/parse.ts`, `atelier/engine.ts` : `import.meta.env?.DEV`).
