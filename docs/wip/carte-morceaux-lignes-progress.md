---
title: Carte d'une fonction par morceaux sur plusieurs lignes
date: 2026-11-29
status: PR 2 codée, à pousser
---

# Chantier `carte-morceaux-lignes` — la carte d'une fonction par morceaux, une ligne par morceau

## Reprendre ici

_Mis à jour le 2026-11-29, PR 2 codée, pas encore poussée._

- **État** : PR 2 (« sinon » dans la carte, virgule de l'ensemble) codée, testée, vue à l'écran, revue faite ; commitée sur la branche.
- **Prochaine action** : retirer les captures d'échec `src/lib/components/atelier/__tests__/__screenshots__/` (accord de David : fichiers non suivis), puis push, PR, `pnpm pr:merger`, et clore le chantier (versement).
- **En attente de David** : son accord pour retirer ce dossier de captures (il fait planter `lint:fast`, donc le pre-push).
- **Pièges en cours** : tests navigateur locaux avec `--browser.headless`. Un test rouge laisse un DOSSIER `__screenshots__/<test>.svelte.test.ts/` que `check-await-render.ts` essaie de lire (EISDIR).
- **Worktree / branche** : `../ubumaths-wt-carte-morceaux-lignes-sinon`, `fix/carte-sinon-virgule-ensemble`.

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

## PR 2 — « sinon » dans la carte, virgule de l'ensemble (`fix/carte-sinon-virgule-ensemble`)

### Phase 0 — comportements (à valider par David)

**(1) « sinon » tapé dans la carte d'une fonction**

Aujourd'hui, MathLive change « sin » en sinus dès la 3e lettre. `x pour x < 0, x^2 sinon` arrive donc en
`x^2 \sin on` (x² fois sinus de o·n) et la carte refuse : « Chaque morceau a sa condition… ».

- Nominal : dans la carte, `x pour x < 0, x^2 sinon` puis Entrée est acceptée, comme dans Calcul. Au repos, la
  dernière ligne affiche `x²   sinon`.
- Nominal, pendant la frappe : l'espace tapée après « sinon » écrit le mot en droit (« sinon »), comme pour
  « pour ». Sans espace (Entrée juste après), la lecture le reconnaît quand même.
- Limite : seulement à la FIN d'un morceau d'une écriture qui en a plusieurs (une virgule qui coupe et au moins
  un « pour »). `f(x) = \sin(x)`, `f(x) = x \sin x` ne changent pas.
- Limite : « sinon » au milieu d'un morceau (`x^2 sinon pour x > 1`) → le refus d'aujourd'hui pour « sinon »
  pas en dernier (« « sinon » s'écrit au dernier morceau… »).
- Erreur : « sinon » seul, sans autre morceau (`f(x) = x sinon`) → rien ne change (pas une écriture par morceaux).

**(2) Le libellé de l'ensemble écrit le nombre décimal avec une virgule**

Aujourd'hui `f(x) = 2x pour x > 1,5` affiche l'ensemble `]1.5 ; +∞[`, dans la carte et dans la console.

- Nominal : `]1,5 ; +∞[`. Pareil pour `[−2,5 ; 3]`, `ℝ \ {0,5}`.
- Partout où l'atelier écrit l'ensemble en français : étiquette de la carte, liste de la console, messages
  (« f est définie sur ]1,5 ; +∞[ … »), étapes de résolution, limites, propriétés, réciproque — la même fonction
  `intervalText` les sert toutes.
- Limite : entiers, `π`, `+∞`, fractions inchangés. Le séparateur des bornes reste « ; » : pas de confusion avec
  la virgule.
- Hors PR : le moteur de maths (`formatInterval`) garde le point (CLI, tests du moteur).

**Q1 (David)** : le champ « ensemble » de la carte, quand on l'ouvre pour le modifier, montre-t-il aussi
`]1,5 ; +∞[` (virgule), ou je le laisse tel qu'il est aujourd'hui ? Je propose de le laisser : seule
l'étiquette affichée change dans cette PR, le champ est relu par un autre chemin.

### Avancement

- Phase 0 : « go » de David (2026-11-29) ; Q1 sans réponse → le choix qui ne change rien : le champ « ensemble » reste tel quel.
- [x] tests rouges : `carte-mot-sinon.svelte.test.ts` (4 rouges sans le correctif), `ensemble-virgule-decimale.test.ts` (4 rouges sans), propriétés (`properties.test.ts`, borne décimale en LaTeX)
- [x] `withSinonWord` (`piecewise.ts`), appliqué au `flush` de la carte : `\sin on` en FIN d'écriture par morceaux → `\text{ sinon}`. `sinonAtCaret` (`natural-input.ts`) : le mot à l'espace, après un « pour ».
- [x] `intervalText` : virgule décimale ; `setLatex` (`properties.ts`) la protège en `{,}` (revue)
- [x] vu dans Chrome par le lien du tailnet : « sinon » en mot dès l'espace, lignes au repos `x pour x < 0` / `2x sinon`, courbe juste, 0 erreur de console ; console `g(x) = 2x sur ]1,5 ; +∞[`
- [x] serveur atelier 7 930 verts ; navigateur atelier 703 verts + 1 instable sous charge (`CurveSettings`, 15/15 seul)
- Mesuré : `f(x) = 2x sinon` seule était déjà acceptée (2x·sin(o·n)) : elle le reste.
- Revue `code-reviewer` (Sonnet) : `setLatex` → corrigé ; « pour » cherché dans toute la ligne par `sinonAtCaret` → laissé (la lecture revérifie).
