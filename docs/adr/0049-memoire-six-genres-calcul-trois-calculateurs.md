# 0049 — La mémoire des objets connaît les six genres ; le calcul, trois calculateurs

- **Statut** : acceptée — complète l'[ADR 0048](0048-calcul-memoire-outils-trois-etages.md), dont
  elle ferme le point ouvert (mise en œuvre : chantier `registre-reference`,
  `docs/wip/registre-reference-progress.md`)
- **Date** : 2026-12-01 · **Décidée par** : David (« je valide les recos des 3 premiers points »)

## Contexte

L'ADR 0048 laissait ouvert : la mémoire des objets connaît-elle les six genres de l'Atelier
(valeur, fonction, suite, liste, point, courbe), ou trois avec des genres ajoutés par l'outil ?
Lu le 2026-12-01 dans `src/lib/atelier/atelier.svelte.ts` (`recomputeAll`, `#refsOf`,
`#shortcutKinds`, `#numberRefs`) et `rename.ts` :

- **un seul espace de noms** : un nom est unique tous genres confondus ;
- **un seul mécanisme de liens** : « qui cite qui » se relit du texte pour tous les genres ;
- **les listes** ne sont liées que dans un sens : la grille lit les objets, aucun objet ne lit une
  liste (`a = L + 1` est refusé), elles se recalculent en dernier ;
- **les points et les courbes** sont liés aux valeurs dans les deux sens : `A = (a ; 2a)` (un point
  cite une valeur), `S = AM` et `aire(A, M, N)` (une valeur cite des points), `(AB)` (valeur ou
  droite selon le genre de A et B, et l'objet change de genre après coup), `a = A + 1` refusé
  parce que A est un point ;
- **trois calculateurs** existent, pas un : le registre des commandes, la géométrie
  (`construction.ts`, `measures.ts` : coordonnées d'un point, valeur d'une mesure) et les formules
  de la grille (`formula.ts`). Les deux derniers ne passent pas par le registre ;
- **l'affichage est rangé sur les objets** (`plotted`, `display`, `slider`, `plottedWith`), alors que
  la mémoire des objets est sans écran.

## Décision

1. **Six genres, sans mécanique d'ajout.** La mémoire des objets connaît les six genres. Un outil
   dit seulement lesquels il accepte (la calculatrice peut refuser `A = (1 ; 2)`). Le code est rangé
   par genre ; il n'y a pas de système d'extension.
2. **L'étage du calcul couvre trois calculateurs** : le registre des commandes, la géométrie
   (constructions, mesures) et les formules de la grille. Tous sans mémoire, tous servis par le
   contexte de calcul. Précise l'ADR 0048, qui ne nommait que le registre.
3. **L'affichage voyage dans une pochette.** Chaque objet porte une pochette où l'outil met ce qui
   lui est propre (couleur, tracé ou non, bornes du curseur…). La mémoire la transporte — renommer,
   supprimer, photographier, restaurer — sans jamais la lire. L'annulation reste à l'Atelier : la
   mémoire sait se prendre en photo et se restaurer, l'Atelier garde la pile.

## Écarté

- **Trois genres (valeur, fonction, suite), les autres ajoutés par l'outil** : possible pour les
  listes, pas pour les points et les courbes — l'ajout devrait intervenir dans la lecture d'une
  valeur (`S = AM`) et changer le genre d'un objet (`(AB)`). Les mêmes règles, coupées en deux.
- **Une abstraction « genre » générique** (chaque genre déclaré par une description) : inventée
  avant qu'un deuxième outil montre ce dont il a besoin.
- **L'outil tient sa table « nom → affichage »**, mise à jour à chaque renommage ou suppression
  signalé par la mémoire : plus séparé, mais un oubli désaccorde (une couleur perdue).

## Conséquences

- Le module commun dépend de la géométrie (`geometry-core`) et des formules ; la calculatrice et
  `pnpm math` l'embarquent même sans créer de point ni de liste. `pnpm math` peut rejouer un
  Atelier entier.
- Les modules qui reçoivent aujourd'hui l'`Atelier` en paramètre (`formula.ts`, `construction.ts`,
  `measures.ts`, `engine.ts`, `calcul.ts`, `figure-sync.ts`) recevront la mémoire des objets.
- À préciser au découpage, pas décidé ici : la frontière de la grille (recommandé : les textes des
  cellules dans la mémoire, puisque les formules citent des objets ; couleurs, formats et
  diagrammes dans l'Atelier) ; l'ordre (recommandé : déplacer à comportement identique d'abord,
  les divergences ensuite une par une, `pnpm math` branché tôt).
