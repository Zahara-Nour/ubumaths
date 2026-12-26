---
title: Fonctions par morceaux dans l'Atelier
date: 2026-11-28
status: clos le 2026-11-29 (#3335, #3336, #3340)
---

# Chantier `fonctions-par-morceaux` — `f(x) = x pour x < k, x^2 pour x >= k` dans l'Atelier

## Reprendre ici

_Mis à jour le 2026-11-29, après #3340 : chantier clos, journal archivé._

- **État** : découpage validé fait en entier (#3335 moteur, #3336 Atelier, #3340 `x = a` et ronds Graphe/Géométrie). Doc durable : `docs/systeme/atelier.md` § « Fonction par morceaux », `docs/systeme/grapheur.md` § « Fonction par morceaux ». En prod : #3335 et #3336 (0.118.0, 2026-11-28 23 h) ; #3340 pas encore (mergée après).
- **Prochaine action** : aucune dans ce chantier. Suite possible, nouveau chantier : commandes d'étude (Q3) morceau par morceau.
- **En attente de David** : mise en prod de #3340 (sur sa demande seulement) ; constat de la carte (`x ≠ 0, 1 pour x = 0` se lit « x ≠ 0,1 »), à corriger ou non.
- **Worktree / branche** : aucun.

## Demande

« je veux poursuivre ce qu'on vient de faire sur l'écriture du domaine d'une fonction (par
exemple f(x)=x pour x>k) dans l'atelier, en l'étendant aux fonctions par morceaux. je veux
maintenant pouvoir écrire : f(x)=x pour x<k, x^2 pour x>=k » (David, 2026-11-28).

Suite de `fonctions-domaines` (#3304, #3310) et `fonctions-morceaux` (#3298, `[k;5]`).

## Phase 0 (validée par David le 2026-11-28, « je te suis » à mes recommandations)

- **Nominal** : `k = 2`, `f(x) = x pour x < k, x^2 pour x >= k` → tracée en deux morceaux,
  coupure qui suit le curseur ; `f(1)` = 1, `f(3)` = 9 ; la carte réaffiche ce qui a été tapé ;
  les propriétés disent l'ensemble (réunion des conditions). Trois morceaux ou plus acceptés.
- **Limites** : trou entre les morceaux accepté (`x pour x < 0, x^2 pour x > 1` : non définie sur
  [0 ; 1], `f(0,5)` refusé, message habituel). Curseur qui fait se chevaucher les conditions →
  carte en erreur, retour quand k revient (règle de `[k;5]`).
- **Refus** : morceau sans condition au milieu ; autre lettre que celle de la fonction ;
  formule hors de son domaine sur sa condition (`ln(x) pour x < 1`).
- **Q1** : conditions qui se chevauchent → **refus** (« Les conditions se chevauchent … »).
- **Q2** : `sinon` en dernier morceau → **accepté** (`x pour x < 0, x^2 sinon`).
- **Q3** : `.résoudre`, `.variations`, `.dériver`, tableau de valeurs sur une fonction par
  morceaux → **refus clair dans ce chantier** ; un second chantier les fera morceau par morceau.
- **Q4** : tracé aux coupures, rond plein (borne comprise) / rond vide (exclue) → **oui si
  l'outil de tracé le permet** ; sinon revenir vers David avant de promettre.

## Constats de départ (mesurés dans le code, 2026-11-28)

- mathAST a `PiecewiseNode` (`types.ts`, `factory.ts piecewise`), dérivé (`differentiate.ts`),
  compilé en numérique (`eval/compile.ts`), rendu LaTeX `\begin{cases}`. Pas d'évaluation
  exacte, ni `solve`, ni `variations`.
- `interval.ts` refuse aujourd'hui la seconde formule (`ONE_FORMULA`).

## Trajet d'une fonction (carte du 2026-11-28)

- La définition est rangée en TEXTE (`definition`, `interval`), relue par `astOf` à chaque usage.
- `syncEngine` / `expressionOf` (`engine.ts`) font AST → texte maison → AST : le parseur maison
  ne relit pas `{ v si c }` ; le parseur LaTeX ne relit pas `\begin{cases}`.
- Le calcul exact (`eval/evaluate.ts`) ignore `piecewise` : `f(3)` échouerait.
- Graphe (`plot-sync.ts`) : la courbe part d'un texte LaTeX ; la restriction (`CurvePiece`) et
  ses ronds pleins/creux (`endpointMarkers`) valent pour UNE formule.
- Géométrie (`figure-sync.ts`) : `GeoFunction` accepte un `PiecewiseNode`, ronds pleins/creux
  à chaque coupure déjà rendus (`svg-primitives.ts`, `analyzeBoundary`).
- Refus centraux des commandes : `calcul.ts` ~2430 (`cited`) et `computeAction` ; héritage
  `citedIntervals`.

## Découpage (validé par David le 2026-11-28, « c'est bon »)

1. **Moteur** (mathAST) : calcul exact d'un nœud par morceaux quand la condition se décide
   (`f(3)` → 9), relecture de `\begin{cases}` et de `{ v si c }` (aller-retour).
2. **Atelier** : écriture, refus (chevauchement, morceau sans condition, autre lettre, formule
   hors domaine), `sinon`, images, carte, propriétés, refus des commandes (Q3), tracé Géométrie.
3. **Graphe** : tracé morceau par morceau, ronds pleins/creux aux coupures.

## Ce qui est fait

### PR 1 — moteur

- `eval/evaluate.ts` : étape 1a `reducePiecewise` / `chosenPiece` — le premier morceau vrai
  (`evaluateToBoolean`), seul calculé ; condition non tranchée avant la première vraie → nœud
  gardé ; aucun morceau vrai sans `sinon` → `unevaluable`, `NO_PIECE_APPLIES` (« Aucun morceau
  ne s’applique pour cette valeur »), convention de `1/0`.
- `parser/latex/parser-pratt.ts` : `\begin{cases}` (`si`, `pour`, `if` devant la condition ;
  `\text{sinon}`/`\text{otherwise}` en dernier ; ligne sans condition refusée), aller-retour
  avec `toLatex`.
- Tests : `evaluate-piecewise` (15), `web-repl-piecewise` (5, chemin `createFunctionBinding`),
  `cases-environment` (11) ; 25 rouges avant.
- Revue (`code-reviewer`, Opus) : (1) `x = k` / `x ≠ k`, k sans valeur, tranchés à tort
  (comparaison d'écritures) → condition à lettre libre = nœud gardé (`hasFreeLetter`, π exclu) ;
  (2) nœud gardé ouvert quand même, un morceau imbriqué levait « aucun morceau » → pas ouvert ;
  (3) message de `\text{…}` inconnu complété (`if`, `otherwise`). 5 tests, 3 rouges avant.
- Constats : `simplify` ne réduit pas un nœud par morceaux (seul `evaluate`) ; la console ne
  remplace pas une valeur liée dans le corps d'une fonction (vrai pour toute fonction ; l'Atelier
  substitue avant, `expressionOf`).

### PR 2 — Atelier

- **Rangement** : la définition garde TOUTE l'écriture (`x pour x < k, x^2 pour x ≥ k`, en x), sans
  `interval` ; `astOf` la lit en nœud `piecewise` (`parse.ts` → `piecewise.ts`). Aucun champ neuf,
  sauvegarde inchangée. `splitInterval` ne coupe plus une écriture à plusieurs morceaux.
- **Découpage** (`piecewise.ts`, `piecesOf`) : virgules de premier niveau (ni dans `()`/`{}`, ni
  `0,5` en texte, ni `{,}` en LaTeX) ; par morceaux dès qu'une partie a « pour » + condition ou finit
  par « sinon ». Refus : morceau sans condition, `sinon` pas en dernier, formule vide.
- **Conditions en arbre** : chaque comparaison lue seule, « et » plus fort que « ou » (les parseurs
  lisaient mal `x<0 ou x>1` et `2\lt x\lt 4`). L'ensemble, lui, vient de `readInterval`.
- **Atelier** (`checkPieces`, `interval.ts`) : conditions lisibles, pas de chevauchement (Q1, « Les
  conditions se chevauchent sur … »), chaque formule définie sur sa condition (`formulaOutside`,
  factorisé de `checkInterval`) ; ensemble = réunion, ℝ avec `sinon`. Recalculé à chaque passage
  dans `parameterInterval` (comme `[k;5]`) : curseur qui fait chevaucher → carte en erreur « (k = 3) ».
- **`interval-words.ts`** : les mots « sur »/« pour » sortis d'`interval.ts`, pour que `parse.ts`
  les lise sans cycle.
- **Q3** (`piecewise-refusals.ts`) : toute commande (sauf `.domaine`), `f′`, et les boutons sauf
  « Image » refusent une fonction par morceaux ou qui en cite une. `.évaluer` aussi (son chemin
  passe par le texte maison). `.domaine f` : « (réunion des conditions de ses morceaux) ».
- **Carte** : texte de Calcul réaffiché morceau par morceau (`\text{ pour }`, `\text{ sinon}`),
  jamais `\begin{cases}`.
- **Constat** : `a = 3 pour x < 0, 4 pour x ≥ 0` crée une fonction `a` (règle actuelle : `a = x^2`
  aussi).
- **Revue** (`code-reviewer`, Opus) : (1) carte en lettre t, mots collés (`tpourt<3,…`) : le renommage
  mot à mot échouait, le repli rangeait un `\begin{cases}` qui échappait à `checkPieces` → renommage
  morceau par morceau (`renameVariable`), et `\begin{cases}` refusé dans une définition
  (`WRITE_WITH_POUR`) ; (2) `f(1)` sur une fonction par morceaux en attente repassait par le texte
  maison → refus « f attend k » (`pendingPiecewiseRefusal`) ; (4) suite par morceaux : message à elle
  (`SEQUENCE_PIECES`). Restent : `x = 0` (question à David), `1,2x` ambigu en texte. 7 tests.
- **Vu à l'écran** (`e2e/verifs/atelier-fonctions-par-morceaux.spec.ts`, Chrome) : carte, images,
  refus Q3, chevauchement sur la carte, Graphe (deux morceaux, saut en 2, sans ronds).

### PR 3 (#3340, mergée) — morceau en un point, ronds du Graphe (phase 0 validée le 2026-11-28, « je suis tes recos » : Q5 rond plein, Q6 Géométrie aussi, Q7 refus)

Worktree `../ubumaths-wt-fonctions-par-morceaux-3`, branche `feat/fonctions-par-morceaux-3`.

**Mesuré le 2026-11-28 (sonde dans Calcul, sur `main`)** :

- `x ≠ a` marche déjà : `h(x) = x^2 pour x ≠ 0, 5 sinon` → h(0) = 5 ; `p(x) = x pour x ≠ 0` →
  p(0) refusé, ensemble ℝ \ {0}.
- `x = a` n'est lu nulle part : `sin(x)/x pour x ≠ 0, 1 pour x = 0` est refusé avec un message
  faux (« Chaque morceau a sa condition après « pour » ») ; `q(x) = 1 pour x = 0` seul est lu
  comme une équation (« en attente de 4 noms » : p, o, u, r !). Cause : `=` absent de
  `COMPARISON` (`interval-words.ts`), et `parseStudentDomain` ne lit pas `x = 0`.
- ⚠️ `parseStudentDomain` (mathAST) sert aussi à corriger les réponses des élèves (domaines) :
  lire `x = a` DANS l'atelier, ne pas élargir ce lecteur.
- Graphe : la courbe se trace morceau par morceau (saut visible), sans aucun rond. Géométrie :
  ronds aux coupures (`analyzeBoundary`, `extractPiecewiseBoundaries`), mais pas de point isolé :
  un morceau `x = a` n'y donne pas de coupure.

**(a) Calcul et la carte**

- **Nominal** : `f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0` est accepté. f(0) = 1, f(π) = 0, et
  l'ensemble est ℝ. Même chose pour `g(x) = (x^2-1)/(x-1) pour x ≠ 1, 2 pour x = 1`, où g(1) = 2.
  La carte réaffiche ce qui a été tapé.
- Plusieurs points dans un morceau : `0 pour x = 0 ou x = 1` est accepté. Un point au milieu
  aussi : `x pour x < 0, 7 pour x = 0, x^2 pour x > 0`. `sinon` après un point aussi :
  `1 pour x = 0, x sinon`.
- Point qui suit un curseur : `x^2 pour x ≠ k, 5 pour x = k`. Quand k bouge, le point bouge.
- **Refus** :
  - point déjà pris par un autre morceau : `x pour x ≤ 0, 1 pour x = 0` → « Les conditions se
    chevauchent sur {0} … » (Q1, même message) ;
  - formule non définie en son point : `1/x pour x = 0` → « 1/x n'est pas défini en 0 » ;
  - **Q7** : fonction qui n'a QUE des points (`f(x) = 1 pour x = 0` seul) → refus « Une
    fonction ne se définit pas seulement en des points isolés », comme `[2;2]` aujourd'hui
    (au lieu de l'équation lue de travers).
- Rien ne change pour les commandes (Q3 : toujours refusées) ni pour `x ≠ a`.

**(b) Les ronds, dans le Graphe** (règle des manuels, coupure par coupure) :

- **Saut** (`x pour x < 2, x^2 pour x ≥ 2`) : chaque bout reçoit un rond, plein si sa
  condition prend 2 (≤, ≥), vide sinon. Ici : vide en (2 ; 2), plein en (2 ; 4).
- **Trou bouché ailleurs** (`(x^2-1)/(x-1) pour x ≠ 1, 5 pour x = 1`) : rond vide en (1 ; 2) sur
  la courbe, point plein isolé en (1 ; 5).
- **Trou bouché au même endroit** (`sin(x)/x pour x ≠ 0, 1 pour x = 0`, ou g(1) = 2) : voir Q5.
- **Trou jamais bouché** (`x pour x ≠ 0`) : rond vide, comme aujourd'hui (ensemble choisi).
- **Point sans courbe autour** (`1/x pour x ≠ 0, 0 pour x = 0`) : point plein seul en (0 ; 0).
- Coupure ou point qui suit un curseur : les ronds suivent.
- **Q5** : à une coupure SANS saut, où la valeur est bien prise (`x pour x < 2, 2 pour x ≥ 2`,
  ou `sin(x)/x` bouchée par 1), faut-il un rond plein ou rien du tout ? La Géométrie met
  aujourd'hui un rond plein. Recommandation : **un rond plein, comme la Géométrie** (il dit
  « la valeur est prise ici », et les deux onglets s'accordent sans retoucher geometry-core).
- **Q6** : la Géométrie reçoit-elle aussi le point isolé et le rond vide d'un trou bouché
  ailleurs ? Recommandation : **oui**, sinon les deux onglets se contredisent sur la même
  fonction (changement dans `svg-primitives.ts`, `geometry-expert`).

**Fait (branche `feat/fonctions-par-morceaux-3`)** :

- Atelier : `=` dans `COMPARISON` ; `domainText` réécrit `x = a` en `a ≤ x ≤ a` (lecteur des élèves
  intact) ; `readInterval(…, points)` pour les morceaux ; Q7 `POINTS_ONLY` ; « n'est pas défini en 0 ».
- mathAST `piecewise/cut-markers.ts` : `extractPiecewiseCuts`, `cutMarkers` (règle par la VALEUR,
  limites par deux sondes, côté infini écarté), `avoidingCuts`. Géométrie (`functionToSVG`) : remplace
  `analyzeBoundary`. Graphe : `cutViewports`, `piecewiseMarkers`, `curveMarkers` (pas de rond en double
  quand l'ensemble rangé et une coupure tombent au même endroit).
- Tests : `fonctions-par-morceaux-points.test.ts` (22, 20 rouges avant), `cut-markers.test.ts` (13),
  `grapheur/__tests__/piecewise-cuts.test.ts` (11). Vérif à l'écran : 18/18 (Chrome, iPhone), captures
  regardées (saut, point isolé + rond vide, sin(x)/x).
- Revue (`code-reviewer`, Opus) : (1) Géométrie, fonction à trou rognée morceau par morceau → ni
  ronds aux bords ni point `5 pour x = 1` → une seule courbe pour une fonction par morceaux
  (`figure-sync.ts`) ; (2) bornes `1/2`, `π`, `2k` sans coupure → calculées par `compile` ; (3) sonde
  10⁻⁹ trop fine (`(1 − cos x)/x²`) et (4) tangente verticale (`∛x`) prise pour une asymptote →
  trois sondes 10⁻², 10⁻⁴, 10⁻⁶, limite si l'écart diminue ; (5) `x ≠ 1 et x = 1` vide mal nommé ;
  (6) coupures passées en paramètre au Graphe. 11 tests neufs, 9 rouges avant.
- Constat pour David : la carte affiche `x ≠ 0, 1 pour x = 0`, qui se lit « x ≠ 0,1 » (virgule entre
  morceaux collée au nombre). Pas corrigé ici.
