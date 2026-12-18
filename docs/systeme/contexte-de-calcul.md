---
couvre:
  - 'src/lib/mathAST/cli/core/calculation-context.ts'
  - 'src/lib/mathAST/cli/core/assignment-refusal.ts'
  - 'src/lib/mathAST/cli/web/__tests__/console-session.ts'
verifie: 2026-12-08
---

# Le contexte de calcul : le registre ne retient rien

> Revérifiée en entier le 2026-12-08 (`verifie:`).
> Chantier `registre-reference`, étape C (PR C1 à C10, close le 2026-12-05 avec la PR C9b).
> Décisions : ADR [0048](../adr/0048-calcul-memoire-outils-trois-etages.md) (calcul, mémoire,
> outils), [0049](../adr/0049-memoire-six-genres-calcul-trois-calculateurs.md) (six genres, trois
> calculateurs). Détail fichier par fichier : [mathast/README.md](mathast/README.md) (lignes
> `calculation-context.ts`, `context-*.ts`, `definition-line.ts`).

## En clair

### Ce que ça fait

Le **registre des commandes**, c'est la partie de Chiphre qui calcule : il reçoit une ligne
(`f(3)`, `.résoudre x^2 = 4`, `3 km en m`) et rend une réponse. L'Atelier, la calculatrice et
`pnpm math` s'en servent tous les trois.

Cette doc dit une seule règle : **le registre ne retient rien**. Il calcule, il répond, il oublie.
Ce qu'il faut savoir pour calculer lui est donné à chaque ligne, dans un **contexte de calcul** :

- les objets déjà définis : valeurs (`a = 2`), fonctions, suites et leurs premiers termes, listes,
  lois de probabilité, fonctions par morceaux ou définies « sur » un intervalle ;
- les noms déjà pris, et ce qu'ils désignent ;
- les réglages : mode exact ou décimal, degrés ou radians, pleine précision ;
- la dernière réponse, que reprennent par exemple `.arbre` ou `.convertir m` tapés seuls.

C'est la **mémoire de l'outil** (celle de l'Atelier, de la calculatrice, de `pnpm math`) qui
fabrique ce contexte. Quand une ligne change quelque chose (`f(x) = 2x + 3` définit f, `u(0) = 3`
pose un premier terme, `.mode décimal` change le mode), le registre ne le range pas : il **dit** ce
que la ligne change, et c'est l'outil qui le range dans sa mémoire.

Sans contexte (un test, les questions que pose le Grapheur), le registre calcule sur un **contexte
vide** : aucun objet, mode exact, pas de dernière réponse.

Pas d'image ici : le contexte de calcul n'a pas d'écran. On le voit à l'œuvre dans
[l'Atelier](atelier.md) et la [calculatrice](calculatrice.md), par la [conduite](conduite.md).

### Comment s'en servir

**L'élève, le prof** : rien à faire, ils tapent dans l'Atelier ou la calculatrice.

**Une écriture refusée** : `a := 2`, `b <- 5` ou `f(x) := x^2` ne définissent rien. Partout, la
réponse est la phrase de l'Atelier : « Pour définir « a », écris a = 2. » Pour `b <- 5`, elle
ajoute que, pour comparer, il faut laisser une espace (`b < -5`).

**Pendant le travail sur Chiphre** : `pnpm math` a sa propre mémoire, comme l'Atelier, et passe
par la même [conduite](conduite.md). Une suite de lignes y donne donc les mêmes réponses que dans
l'Atelier. Un test qui enchaîne plusieurs lignes passe lui aussi par une mémoire, comme la console.

### Les décisions et pourquoi

- **Trois étages : le calcul, la mémoire des objets, les outils** (ADR 0048, 2026-12-01). Avant,
  il y avait deux mémoires : celle de l'Atelier, et un « sac » de valeurs que le registre gardait
  pour lui. L'Atelier recopiait ses objets dans ce sac, et les deux divergeaient : `a = 2`
  répondait « faux » au registre, et `b <- 5` tapé dans l'Atelier posait une valeur invisible
  (`b + 1` répondait 6 sans aucune carte). Critère de David : « le résultat le plus propre et le
  plus maintenable, quelle que soit la quantité de travail demandée ».
- **Le sac est retiré** (2026-12-05, David : « je valide »). Avec lui, le registre a perdu ses
  commandes (`.def`, `.let`, `.undef`, `.clear`, `.vars`, `.fns`…) et les écritures `:=` et `<-`.
  Ces commandes n'ont pas été gardées comme d'autres façons de faire la même chose, parce que les
  gestes existaient déjà (`f(x) = …`, `a = 2`, `.supprimer f`, `.objets`). Dans `pnpm math`,
  `.def` ou `.clear` répondent par le geste à faire (« un objet se définit en l'écrivant »,
  « un objet se supprime par son nom ») ; `.vars` et `.fns` y listent encore les objets, comme
  `.valeurs` et `.fonctions`.
- **Une seule écriture définit : `a = 2`** (2026-12-02). Deux écritures pour la même chose, c'était
  deux comportements à tenir d'accord.
- **C'est gardé par des tests** : deux appels du même registre ne se passent rien, et plus aucun
  code ne lit un état caché du registre.

### Ce qu'on pourrait améliorer

- **Le registre des écarts n'est pas à jour.** Deux écarts encore ouverts décrivent des défauts
  disparus (vérifié le 2026-12-18) :
  - V165 : `f(x) = a*x`, `a := 2`, puis `f(3)` répondrait « Écriture non reconnue ». Aujourd'hui,
    `a := 2` est refusé d'une phrase, et après `a = 2`, `f(3)` répond 6 ;
  - V203 : `pnpm math` accepterait une loi sur un nom déjà pris. Aujourd'hui, il répond « L est
    déjà une liste : choisis une autre lettre pour la variable aléatoire ».
- Rien d'autre de connu : les ADR n'annoncent rien sur ce point, et le registre n'a pas d'autre
  écart ouvert sur la zone.

## Trois étages

| Étage                  | Code                                      | Ce qu'il fait                                                                  |
| ---------------------- | ----------------------------------------- | ------------------------------------------------------------------------------ |
| **Calcul**             | `WebReplEngine` (`mathAST/cli/web/`)      | lit une ligne, calcule, répond ; ne garde rien d'un appel à l'autre            |
| **Mémoire des objets** | `ObjectMemory` (`src/lib/object-memory/`) | range les objets et leurs liens, le mode, l'unité d'angle, la dernière réponse |
| **Outils**             | Atelier, `pnpm math`, calculatrice        | prêtent (ou non) un rangement à leur mémoire, montrent les réponses            |

Chaque appel du registre reçoit le **contexte de calcul** que fabrique la mémoire
(`calculationContextOf`, `consoleContextOf` pour la console : `atelier/engine.ts`) : les valeurs
et fonctions prêtes, tous les noms pris et leur genre, les objets en attente, les récurrences et
premiers rangs, les ensembles « sur », les fonctions par morceaux, les réciproques, les listes, les
lois, l'unité d'angle, la pleine précision, le mode exact / décimal et la dernière réponse
(`CalculationContext`, `calculation-context.ts`).

## Ce que le registre rend, l'outil le range

Le registre ne range rien. Il **dit** ce que la ligne change, et l'outil le range dans sa mémoire :

- `definition` : « ceci définit f » (`f(x) = 2x+3`, `a = 2`, `u(n+1) = …`) — l'outil le range par
  le geste commun (`planDefinition`, `storeDefinition` de `object-memory/definition.ts`), qui
  refuse un nom réservé, un genre qui change, et range en erreur une formule qui se cite ;
- `firstTerm` : le premier terme d'une récurrence (`u(0) = 3`) — `storeFirstTerm` ;
- `mode` : le mode réglé (`.mode décimal`) — `setCalcMode` ;
- `lastAnswer` : la dernière réponse (ce que reprennent `.arbre` tapé seul et `.convertir m`) —
  `setLastAnswer`, sauf pour une ligne calculée en passant (carte d'une mesure, essai) ;
- `law` : une loi posée (`X ~ B(10 ; 0,3)`) — `rememberLaw`.

**Sans contexte** (le corpus du registre, les questions du Grapheur, un test), le registre calcule
sur le contexte vide, `NO_CONTEXT` : aucun objet, mode exact, pas de dernière réponse. Avant la PR
C9b, il gardait alors son propre état entre deux appels — le « sac » (`EvalState` gardé,
`getState`, `getEvalState`) et ses commandes `.def`, `.let`, `.undef`, `.unset`, `.clear`, `.inv`,
`.def'`, `.vars`, `.fns`, `:=`, `<-`. Tout cela est retiré (Q-C9-2 (a), David, 2026-12-05) :

- `a := 2`, `b <- 5`, `f(x) := x^2` répondent la phrase de l'Atelier, au registre comme dans
  l'Atelier : « Pour définir « a », écris a = 2. » (`assignmentRefusal`) ;
- les commandes retirées répondent « commande inconnue » au registre ; l'Atelier sert lui-même
  `.valeurs` et `.fonctions` depuis ses cartes ; `pnpm math` dit ce qu'on tape à la place (Q-B5).

Gardes : `registre-sans-sac.test.ts` (un même moteur, deux appels, rien ne passe de l'un à l'autre ;
plus de méthode pour lire l'état), `sans-recopie.test.ts` (aucun fichier de `src` n'appelle
`getEvalState`, `engine.getState`, `engine.getFunctions`).

## Enchaîner des lignes dans un test

Un test qui enchaîne des lignes passe par une mémoire, comme la console :
`consoleSession('f(x) = x^2', '.mode décimal').run('f(3)')`
(`mathAST/cli/web/__tests__/console-session.ts`). Il range ce que rend chaque ligne (définition,
premier terme, mode, dernière réponse) et rend le refus du rangement comme un refus du registre.
`runTyped` passe par la porte (`executeTyped`, virgule décimale).

## Ce qui a changé pour un appel sans contexte (PR C9b)

Rien pour les outils, qui donnent toujours un contexte. Pour un appel sans contexte, les réponses
sont désormais celles de l'Atelier : `f'(2)` sans f → « « f » n'existe pas : sa dérivée non plus. »,
`.taylor sin(x)` → « Il manque l'ordre… », `f(x)` tapée seule après `f(x) = x^2` → `x^2` ; une
ligne qui définit est lue (`definition`), pas rangée. Une fonction de plusieurs variables ne se
définit plus nulle part (la mémoire la refuse, Q-C2-3).
