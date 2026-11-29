---
title: Carte d'une fonction par morceaux sur plusieurs lignes
date: 2026-11-29
status: phase 0 validée le 2026-11-29
---

# Chantier `carte-morceaux-lignes` — la carte d'une fonction par morceaux, une ligne par morceau

## Reprendre ici

_Mis à jour le 2026-11-29, phase 0 validée._

- **État** : phase 0 validée par David le 2026-11-29 (« je te suis ») : Q1 accolade **oui**, Q2 curseur **à la fin**. Rien codé.
- **Prochaine action** : tests rouges (carte au repos en lignes avec accolade, clic → une ligne curseur à la fin, refus → reste sur une ligne, un seul morceau inchangé), puis code dans `FunctionCard.svelte` / `DefinitionField.svelte`, vérif à l'écran (Chrome + iPhone, `pnpm voir`).
- **En attente de David** : rien.
- **Pièges en cours** : la carte EST le champ MathLive (`DefinitionField`, mode `validate`) : tout changement d'affichage touche la saisie. Sur iPhone, le focus du champ doit partir du geste (tape) pour ouvrir le clavier.
- **Worktree / branche** : `../ubumaths-wt-carte-morceaux-lignes` · `feat/carte-morceaux-lignes`.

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
