# 0049 — La mémoire des objets connaît les six genres ; le calcul, trois calculateurs

- **Statut** : acceptée — complète l'[ADR 0048](0048-calcul-memoire-outils-trois-etages.md), dont
  elle ferme le point ouvert (mise en œuvre : chantier `registre-reference`,
  `docs/archive/wip/registre-reference-progress.md`)
- **Date** : 2026-12-01 · **Décidée par** : David (« je valide les recos des 3 premiers points »)
- **Complétée** le 2026-12-03 (« je valide ») : une seule réponse par question, voir
  [§ Complément](#complément-du-2026-12-03--une-seule-réponse-par-question) ; le point 2 de la
  Décision en est précisé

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

## Complément du 2026-12-03 : une seule réponse par question

**Constat** (sonde du 2026-12-03, `docs/archive/wip/registre-reference-progress.md` § « Sonde « une
réponse par question » ») :

- **La vue Graphe était un quatrième calculateur**, non compté au point 2. `grapheur/analysis.ts`
  et `mathAST/analysis/critical-points.ts` trouvent zéros, extremums, intersections, tangente,
  intégrale et asymptotes par leur propre chemin. Ils appellent `solve` et `integrateDefinite`
  comme le registre, mais par une autre lecture, avec un repli numérique maison. Résultat : des
  réponses différentes pour la même question. Intersections et tangente sont approchées seules,
  |x − 2| est faux (V195), un point hors de la fenêtre en y est écarté. À l'inverse, le registre
  se trompe là où le grapheur a raison (V189, V190).
- **La grille n'a pas de calcul propre** : elle appelle `evaluate` de mathAST. Elle diverge
  quand même du registre par ce qui l'entoure : degrés, grands entiers, refus (V196, V192).

**Décision** (Q-P1 à Q-P4 du journal, recos (a) validées) :

1. **Une seule RÉPONSE par question, pas une seule porte.** Une question posée par plusieurs
   outils reçoit la même réponse partout, calculée au registre. Exemples : « les zéros de f »,
   « combien vaut sin 30° ». Chaque outil habille cette réponse : le dessin marque les points,
   la grille écrit `0,5` pour `1/2`. Une question qu'un seul outil pose reste à cet outil, puisque
   rien ne la double. C'est le cas de la longueur d'arc, de la courbure, de `NB.SI`, de `ALEA`,
   des plages de cellules. **La géométrie reste un calculateur à part** : elle ne double pas le
   registre.
2. **La vue Graphe demande au registre** les zéros, extremums, antécédents de k, intersections
   de f et g, le nombre dérivé, l'intégrale et les asymptotes, oblique comprise. Le registre
   répond par des **points rangés** (abscisse, ordonnée, exacte quand elle existe, approchée
   sinon), comme `quantities`. Le grapheur garde le tracé et choisit ce qu'il montre dans la
   fenêtre. Longueur d'arc, courbure et cercle osculateur lui restent. La méthode approchée
   (balayage, dichotomie) descend dans `mathAST`, où le registre la trouve.
3. **La grille demande au registre la valeur d'une formule**, une fois les cellules et les
   plages remplacées. Elle garde ses fonctions de tableur et son affichage : `=sin(30°)` vaut
   `1/2`, montré `0,5`.
4. **Ordre** : étape **C10** du chantier, avant C8c puis C9. C10a corrige V189 et V190, C10b fait
   passer les questions du dessin par le registre et la vue Graphe par lui, C10c traite la
   grille. La calculatrice (K8) attend C10b.

**Le point 2 de la Décision devient** : l'étage du calcul a deux calculateurs, le registre
des commandes et la géométrie. Les formules de la grille ne calculent plus : elles posent leur
question au registre et gardent ce qui est propre au tableur.

**Écarté** : une seule porte stricte, où tout calcul passe par le registre. La géométrie et les
fonctions de tableur y entreraient sans rien gagner, car aucune réponse n'y est doublée. Écarté
aussi : la grille comme calculateur à part, en corrigeant seulement les degrés et les grands
entiers. Deux chemins restent alors pour la même question, et le prochain désaccord reviendrait.

## Complément du 2026-12-05 : la calculatrice passe par la conduite

**Constat** (sonde de 54 lignes, chantier `calculatrice`, § « Les 7 cas ») : l'application Calculs
appelait le registre en direct (`executeTyped`), sans la conduite de l'Atelier. Même ligne,
réponses différentes : `f'(x) = 3x` jugé « faux », `A = (0;0)` refusé comme une liste,
`3 km en m` lu comme un produit de lettres.

**Décision** (David, 2026-12-05, recos validées) : **la calculatrice n'appelle plus le registre
en direct, elle passe par la conduite** (`#lib/conduite/line.ts`, sortie de l'Atelier par le
chantier `conduite-commune`). Ses refus viennent **avant** : préréglage, genres qu'elle ne garde
pas, 30 noms, « Remplacer f ? », géométrie, fonctions de la grille. Son habillage vient
**après** : 7 chiffres significatifs, `=` / `≈`. Calculs passe en B1, les applications
Fonctions, Tableau et Statistiques en B2.

**Précision du 2026-12-06** (B2, Q-B2-1 (a), David) : dans Fonctions, Tableau et Statistiques,
ce qui passe par la conduite, ce sont les **valeurs tapées** dans les cases. Les questions que
l'application écrit elle-même (tangente, intégrale, variations, tableau de valeurs, résumé
statistique) restent posées au registre en direct, comme le graphe et le tableau de l'Atelier :
une même question, un seul chemin.
