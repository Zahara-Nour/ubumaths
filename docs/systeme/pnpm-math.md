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
- `session.ts` — `createSession()` (une `ObjectMemory`, un `WebReplEngine` sans mémoire) et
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

## Limites (écrites dans le code, levées au fil de l'étape C)

- **Genres lus** : valeur, fonction, suite explicite. Points, listes, « sur [0;5] », fonctions
  par morceaux et suites récurrentes sont refusés d'une phrase (« … : pas encore dans pnpm math. »).
  Depuis la PR C6a, « sur » est reconnu par la lecture commune (`DefinitionLine.set`) et refusé
  ici ; `f(x) = x^2 si x > 0` reçoit le refus commun (« Écris « pour » : … »).
- **Le contexte de calcul** (étape C, PR C1) : chaque calcul passe la porte avec le contexte que
  la mémoire fabrique (`calculationContextOf`, `atelier/engine.ts` : les objets prêts). Le
  registre ne retient rien. Un objet en erreur, ou en attente d'une fonction, est dans le
  contexte avec la phrase de son refus (`refused`, PR C4) : une ligne ou une commande qui le
  cite reçoit la phrase de l'Atelier (« « f » est mal définie (sa ligne est en erreur) :
  corrige sa définition d'abord. », « En attente de « q », qui n'est pas encore défini. »). Un objet **en attente d'une valeur** y est (`pending`,
  PR C3) : `g(x) = b x`, `a = b + 1`, `u(n) = b n`. Une ligne de CALCUL répond alors avec la
  lettre attendue, comme l'Atelier : `g(2)` → `2b  (variables: b)`, `g'(1)` → `b`, et
  `g(2) = 4` → « Le résultat dépend de b… ». Dans `2g`, `g + 1`, g est lue comme une lettre,
  comme dans l'Atelier (`2g  (variables: g)`).
- **Les commandes lisent le contexte** (PR C4, `withContextArgument`,
  `mathAST/cli/core/context-arguments.ts`) : `pnpm math` n'a plus de refus à lui
  (`unreadyCitedIn` retirée) et répond comme l'Atelier. `.dériver g` → `g'(x) = b` ;
  `.résoudre g(x) = 4`, `.variations g`, `.limite`, `.domaine` → « Le résultat dépend de b… » ;
  `.évaluer g en x=1 ; b=2` → 2 ; la lettre de la fonction (`h(t) = t^3` : `.dériver h` →
  `h'(t) = 3t^2`, `.évaluer h en t=2`) ; `.résoudre f'(x) = 0`, `.limite k en a`,
  `.équivalent f et x^2` ; `.dériver a^2 pour a` avec a posé → « a vaut déjà 2… » ;
  `.dériver u` d'une suite → refus ; `.latex f` → `x^2`. Une suite explicite PRÊTE citée dans
  `.résoudre`, `.variations`, `.limite` garde la lecture propre du registre (rangs entiers)
  jusqu'à la PR C5. Le quotient en ligne de la langue interne (`:/`) est écrit `/`.
- **La réciproque** (PR C6b, `mathAST/cli/core/context-reciprocals.ts`) : `p^{-1}(5)`,
  `p⁻¹(5)`, `p^(-1)(5)` répondent 1 pour `p(x) = 2x+3` (avant : « Écriture non reconnue », ou un
  produit) ; `f⁻¹` se lit dans toute commande (`.dériver p^{-1}`, `.résoudre p^{-1}(x) = 1`) ;
  `f^{-1}(4)` d'une fonction pas bijective reçoit le refus de `.réciproque f` ; `.réciproque a`
  d'une valeur, `.réciproque z` d'un nom que personne ne porte sont refusés comme dans l'Atelier
  (« … n'existe pas dans l'atelier. » : le mot de l'Atelier, jusqu'à l'étape D) ; `.réciproque m`
  d'une fonction qui cite une valeur garde sa lettre (`(x-1)/a`). La ligne tapée est d'abord
  écrite `f^{-1}` (`reciprocalsWrittenIn`), la forme que range une définition.
- **Les lois** (PR C8b, `mathAST/cli/core/law-commands.ts`) : `.binomiale X 10 0,3 P(X ⩽ 4)`
  répond la phrase puis les lignes du dessin de l'Atelier, en texte (`E(X) = 3`, `V(X) = 2,1`,
  `σ(X) ≈ 1,45`, `P(X ⩽ 4) ≈ 0,850`) ; de même `.géométrique`, `.uniforme`, `.exponentielle`,
  `.normale`. La session RETIENT la loi à côté de ses objets (`memory.rememberLaw`, ni ligne
  dans `.objets`, ni nom pris) : `P(X ⩽ 3)` tapé ensuite répond `P(X ⩽ 3) ≈ 0,650`, `E(X)`
  répond `E(X) = 3`, et `P(X ⩽ 3) ; E(X)` une ligne par question (V187, V191). Un
  paramètre qui a une valeur compte (`.binomiale X m p`).
- **Appels et dérivées** (PR C3) : `f'(2)`, `f''(x)`, `f'` répondent (avant : « Dérivée f' sans
  définition ») ; `f(x+1)` répond `(x+1)^2`, `f` seule sa formule (`x^2  (variables: x)`, avant
  « Fonction: f(x) = x^2 ») — le registre les lit dans le contexte (`context-calls.ts`). Le
  terme indicé d'une suite explicite ou d'une fonction (`u_3`) y est lu comme `u(3)`, comme
  dans l'Atelier.
- **Rien à côté de la mémoire** : les écritures de l'ancien sac du registre (retirées du registre
  en PR C9b, 2026-12-05) répondent ce qu'il faut taper à la place — `.def`, `.def'`, `.let`,
  `.inv` (écrire `f(x) = …`, `a = 2`), `.undef`, `.unset`, `.clear` (`.supprimer f`), `.fns`,
  `.vars` (`.objets`), leurs raccourcis compris (`.fn`, `.delete`, `.variables`…), `a := 2`,
  `b <- 5`.
  Ce qu'une autre ligne écrirait part avec elle. Le mode exact / décimal et la dernière réponse
  (`.arbre` tapé seul, `.convertir m`) sont tenus par la mémoire de la session (registre-reference,
  PR C9a) : le registre les rend (`mode`, `lastAnswer`), la session les range ; `.mode décimal`
  répond les phrases de l'Atelier, `.latex` et `.texte` nus sont refusés comme dans l'Atelier.
- **Refusés aussi d'une phrase** : courbe (`d : y = 3x-2` ; `6 : 3` reste la division), fonction
  de plusieurs variables (`f(x,y) = …` → « Les fonctions de plusieurs variables ne sont pas
  encore lues ici. », la phrase du registre), grandeur (`d = 5 km`), dérivée définie à la main
  (`f'(x) = …` → la phrase de l'Atelier : « f′ est la dérivée de f : elle se calcule… »).
- Un refus du registre qui ne porte son message que dans `error` (`.résoudre 2+2`) est écrit.
- **Habillage** : une commande de calcul n'écrit pas ses lignes « LaTeX: », « Custom: »,
  « Hash: » (`withoutOtherWritings`) ; les commandes d'écriture (`parse`, `tree`, `latex`,
  `custom`, `normal`, `hash`) gardent tout.
- **Une ligne qui définit** (étape C, PR C2) : lue par le registre (`readDefinitionLine`,
  `mathAST/cli/core/definition-line.ts` — la même lecture que l'Atelier), rangée par le geste
  commun de la mémoire (`planDefinition` puis `storeDefinition`, `object-memory/definition.ts`,
  enchaînés dans `defineStored`). La forme du membre de gauche décide : un nom seul ou
  `f(lettre)` définit et redéfinit ; `a == 3` demande toujours ; `f(a) = 4` avec a et f
  existants est une question. Les refus sont les phrases de l'Atelier (« « a » est déjà un
  nombre : supprime-le ou choisis un autre nom pour créer une fonction. ») ; une fonction ou une
  suite redéfinie le dit sur une seconde ligne (« f est remplacée (elle valait x^2)… »). Seul
  `y = 3` garde la phrase générale des noms réservés (pas de courbe dans `pnpm math`).

## Tests

- `__tests__/session.test.ts` — les comportements B1 à B12 de la phase 0, une ligne → un texte.
- `__tests__/sans-ecran.test.ts` — aucun fichier du dossier ne charge Svelte ni un module à
  runes ; `pnpm math` lancé pour de bon sous `tsx` (rejeu, sous-commande à un coup). Ce second
  test a trouvé que la mémoire lisait `import.meta.env.DEV`, absent hors de Vite
  (`atelier/parse.ts`, `atelier/engine.ts` : `import.meta.env?.DEV`).
