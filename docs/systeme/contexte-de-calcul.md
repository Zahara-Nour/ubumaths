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
