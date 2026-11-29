---
title: Carte d'une fonction par morceaux sur plusieurs lignes
date: 2026-11-29
status: suite choisie le 2026-11-29 (phase 0 à écrire)
---

# Chantier `carte-morceaux-lignes` — la carte d'une fonction par morceaux, une ligne par morceau

## Reprendre ici

_Mis à jour le 2026-11-29, après #3351 : David a choisi la suite (« je te suis »)._

- **État** : #3351 mergée. David a retenu (1) « sinon » tapé dans la carte → `\sin on`, refusé, et (2) libellé d'ensemble `]1.5 ; +∞[` (point) pour `x > 1,5`, console comprise. Le défaut (3), l'accolade sous `f(x) =` sur ordinateur, est LAISSÉ. Rien codé.
- **Prochaine action** : worktree neuf `../ubumaths-wt-carte-morceaux-lignes-sinon`, branche `fix/carte-sinon-virgule-ensemble` ; écrire la phase 0 (comportements nominal / limite / erreur de (1) et (2)) dans ce journal et ATTENDRE la validation de David avant de coder. Une seule PR pour les deux, puis clore le chantier.
- **En attente de David** : la validation de la phase 0, une fois écrite.
- **Pièges en cours** : tests navigateur locaux avec `--browser.headless` : sans, Chromium plante sur le Mac mini (« Browser connection was closed »), même sur `main`. Pour (1) : voir comment « pour » devient un mot (`finishWordOnSpace`, `cardWordAtCaret`) ; « sinon » finit souvent la saisie (Entrée sans espace).
- **Worktree / branche** : aucun pour l'instant.

## Demande

Constat de la fin du chantier `fonctions-par-morceaux` (#3340) : la carte affiche
`sin(x)/x pour x ≠ 0, 1 pour x = 0`, qui se lit « x ≠ 0,1 » (la virgule entre deux morceaux se
lit comme une virgule décimale). David (2026-11-29) : passer à la ligne entre les morceaux, option
B : plusieurs lignes au repos, une ligne pendant la modification.

## Constats (mesurés dans le code, 2026-11-29)

- `FunctionCard.svelte` : une fonction modifiable affiche TOUJOURS `DefinitionField` (champ MathLive
  `commit="validate"`, Entrée et sortie du champ rangent, Échap rétablit). Une fonction qui n'est pas
  modifiable (dérivée, réciproque) affiche un rendu fixe (`rendered`, `toLatex` + `convertLatexToMarkup`).
- Le champ montre `fieldLatexOf` (`mathfield.ts`) : ce qui a été tapé, morceaux séparés par des
  virgules (`\text{ pour }`, `\text{ sinon}`).
- Refus de saisie : le champ garde ce qui a été tapé et montre le message (`refusal`).

## Phase 0 — comportements (validée par David le 2026-11-29, « je te suis »)

**Nominal**

- `f(x) = sin(x)/x pour x ≠ 0, 1 pour x = 0`, carte au repos (personne ne la modifie) : un morceau
  par ligne, formules alignées à gauche, conditions alignées entre elles :
  ```
  f(x) = sin(x)/x   pour x ≠ 0
         1          pour x = 0
  ```
- Trois morceaux ou plus : une ligne chacun. `sinon` : `x^2   sinon` sur la dernière ligne.
- Clic (ou tape sur iPhone, ou Tab au clavier) sur la formule → la carte repasse sur UNE ligne,
  exactement le champ d'aujourd'hui (`sin(x)/x pour x ≠ 0, 1 pour x = 0`), prêt à taper ; sur iPhone,
  le clavier s'ouvre comme aujourd'hui.
- Entrée ou clic ailleurs → rangé comme aujourd'hui, puis retour aux lignes.
- La carte modifiée ailleurs (Calcul, curseur `k`) suit : les lignes changent.

**Limites**

- Un seul morceau (`x pour x > 2`, `x^2 sur [0;1]`) ou fonction ordinaire : rien ne change, une ligne.
- Lettre de l'élève (`f(t)`) : les lignes sont en t, comme le champ.
- Carte en erreur à cause du curseur (conditions qui se chevauchent pour k = 3) : les lignes restent,
  le message reste dessous, comme aujourd'hui.
- Carte neuve (vide) : le champ, prêt à taper, comme aujourd'hui.
- Écran étroit (iPhone) : une ligne trop longue passe à la ligne dans son morceau, sans déborder de la carte.

**Erreur**

- Saisie refusée (`x pour x < 0, x^2 pour x < 1` → « Les conditions se chevauchent… ») puis clic
  ailleurs : la carte RESTE sur une ligne avec ce qui a été tapé et le message — montrer les lignes de
  l'ancienne définition ferait croire que la saisie est rangée. Échap rétablit l'ancienne, puis lignes.

**Hors chantier** : la console (ligne tapée dans Calcul), les autres cartes (valeur, suite, figure),
le rendu des dérivées et réciproques.

**Accessibilité** : au repos, la formule est un bouton « Modifier la définition de f » ; le lecteur
d'écran lit les morceaux un par un (« sin x sur x pour x différent de 0 ; 1 pour x égal 0 »).

## Questions pour David (tranchées le 2026-11-29 : Q1 oui, Q2 à la fin)

- **Q1 — l'accolade.** Au repos, faut-il l'accolade du manuel devant les lignes ?
  ```
         ⎧ sin(x)/x   pour x ≠ 0
  f(x) = ⎨
         ⎩ 1          pour x = 0
  ```
  Reco : **oui**, c'est l'écriture du cahier et du manuel.
- **Q2 — le curseur au clic.** En repassant sur une ligne, où se met le curseur ?
  Reco : **à la fin** de la ligne. Le mettre dans le morceau cliqué demanderait de retrouver la
  position cliquée dans le texte d'une autre forme : fragile pour un gain faible.

## PR 1 — lignes au repos (`feat/carte-morceaux-lignes`)

- [x] tests rouges : `src/lib/atelier/__tests__/carte-morceaux-lignes.test.ts` (lignes, `sinon`, lecture
      d'écran, lettre t, cas d'une ligne) ; `src/lib/components/atelier/__tests__/carte-morceaux-lignes.svelte.test.ts`
      (repos, clic → curseur à la fin, Tab, Entrée → lignes, Calcul → lignes suivent, refus → une ligne, Échap)
- [x] `restingLinesOf` (`piece-lines.ts`) : `\begin{cases}` régénéré par `toLatex` depuis l'arbre (jamais le
      texte rangé : `{@html}`) ; « pour » / « sinon » en mots ; lecture d'écran morceau par morceau (« ; »)
- [x] `DefinitionField` : bouton des lignes, champ monté mais caché (`display: none`) ; `startEditing` montre
      puis focalise dans le même geste (`flushSync`, iPhone) ; `dirty` devenu `$state`
- [x] vu : iPhone (WebKit, tape → une ligne, curseur à la fin 33/33, clavier ouvert, retour aux lignes),
      ordinateur (`pnpm voir --ordi`) ; 0 erreur de console
- Limite choisie : fonction par morceaux qui porte aussi un ensemble (`sur …`) → une ligne.
- Défaut vu en chemin, hors chantier : « sinon » tapé au clavier de la carte → `\sin on` (MathLive), refusé
  (« Chaque morceau a sa condition… »). Depuis Calcul, « sinon » marche.

### Suite de la PR 1 — revue et virgule décimale

- Revue `code-reviewer` (Sonnet) : (1) lignes écrites avec le `2.5` de `toLatex` → `coordinateLatex`
  exportée et réutilisée, test `2,5x pour x < 1,5, x sinon` ; (2) l'`aria-label` masquait la lecture des
  morceaux → elle est dans le nom du bouton ; mineurs : un seul écouteur `blur` (`try/finally`),
  commentaire sur `flushSync` → `focus()`.
- **Virgule décimale** (David, 2026-11-29, capture : `h(x) = 1,4` passe dans la console, `3,5` refusé dans la
  carte) : `withDecimalCommas` (`mathfield.ts`), appliquée dans `flush` aux fonctions et suites avant le
  découpage de « pour » / « sur ». Test `carte-virgule-decimale.svelte.test.ts` : 4 rouges sans, 4 verts avec.
- Vu en chemin, hors chantier : `intervalLabelOf` écrit `]1.5 ; +∞[` (point) pour `x > 1,5`, depuis la console aussi.
