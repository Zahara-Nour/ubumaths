---
title: Outil n° 105 — formule de tableur jugée en la recalculant
date: 2026-11-30
status: phase 0 validée le 2026-11-30, code en cours (décision C)
---

# Lot `formule-tableur` (outil n° 105)

## Reprendre ici

_Mis à jour le 2026-11-30, décision C (moteur propre au bloc)._

- **État** : bloc ` ```tableur ` codé (609a0d3818), relecture opus corrigée (e9140d1206), encore sur le moteur de
  l'Atelier · **Prochaine action** : remplacer le moteur de l'Atelier par un petit calculateur propre au bloc
  (décision C), mesure du paquet, relecture, `merge origin/main`, PR · **En attente de David** : rien ·
  **Pièges en cours** : le moteur de l'Atelier pèse +120 Ko gzip sur le code de correction de TOUTES les
  questions (mesure : `answer-validator.ts` minifié, 429 → 549 Ko gzip) ; `robot-executer` touche les mêmes
  fichiers d'enregistrement : `merge origin/main` avant la PR · **Worktree / branche** :
  `../ubumaths-wt-outil-formule-tableur`, `feat/outil-formule-tableur`

## Décision : moteur de formules propre au bloc (2026-11-30)

Le moteur de l'Atelier (`atelier/formula.ts` et ce qu'il importe) ajoute 120 Ko gzip au code de correction
chargé par toutes les pages de questions. Le charger à la demande (option A, acceptée d'abord par « je te
suis ») obligeait à retoucher environ 6 écrans communs qui jugent en s'affichant (`CorrectionCard`,
`FlashCard`, `ExpectedResultView`, `series-trace`…) : abandonné. Trois voies réexpliquées à David :
A (chargement à part), B (accepter le poids), C (petit calculateur propre au bloc : + − × ÷ ^, parenthèses,
cellules, plages, SOMME, MOYENNE, MEDIANE, MIN, MAX, SI, ARRONDI, calcul par mathAST déjà chargé).
**Réponse de David : « C ».** Conséquence : un second lecteur de formules à côté de celui de l'Atelier.

**Synchronisation** : test `tableur-synchro-atelier.test.ts` (« oui ajoute le test ») : les deux calculateurs
sur une même liste de formules, la CI rougit s'ils divergent.

**Puissances et moins devant** (2026-11-30) : sens des maths, comme l'Atelier (`=-A2^2` = −49, `=2^3^2` =
512), et non celui d'Excel / LibreOffice (49 et 64). Réponse de David à ma recommandation : « je suis tes
recos ». `=2^3^2` reste hors de la comparaison : l'Atelier ne lit pas deux `^` de suite.

## Ce qui existe

- Aucun tableur dans les questions : 3-032 et 4-045 (modèle 5c092e43) = tableau Markdown + ` ```choix `
  parmi quatre formules.
- Le **tableur de l'Atelier** (`src/lib/atelier/formula.ts`, `grid-functions.ts`) calcule déjà les
  formules : références `A2`, `$B$3`, plages `B2:B8`, SOMME, MOYENNE, MEDIANE, MIN, MAX, ARRONDI, SI…,
  cycles et cellules vides dits. Le juge le réutiliserait : pas de second moteur de formules.
- Précédent du juge « rejoué » : ` ```calcul ` (`jugerProgrammeCalcul`, programme rejoué sur des essais).

## Phase 0 (2026-11-30)

### Syntaxe d'auteur proposée

````
```tableur
  | A      | B
1 | Nombre | Double
2 | {{n}}  | ?
attendu B2: =A2*2
```
````

La grille s'affiche comme une feuille de calcul (lettres de colonnes, numéros de lignes). La cellule
`?` est encadrée : c'est la case. L'élève y tape sa formule.

### Comportements

**Nominal.** Grille : A2 = 7. L'élève tape `=A2*2` → juste. `=2*A2` → juste. `=A2+A2` → juste.
Le juge calcule la formule de l'élève et celle de l'auteur sur la grille affichée, puis sur cinq autres
grilles où **toutes les cellules nombres** changent de valeur (même genre de nombre : entier, décimal,
même signe). Mêmes valeurs partout → juste.

Avec fonctions : notes en B2:B8, cellule B9 `?`, `attendu B9: =MOYENNE(B2:B8)`. `=MOYENNE(B2:B8)` →
juste ; `=SOMME(B2:B8)/7` → juste ; `=(B2+B3+B4+B5+B6+B7+B8)/7` → juste.

**Limites.**

- `=14` (la bonne valeur pour A2 = 7) → faux : « Ta formule donne 14 ici, mais si A2 vaut 3, elle donne
  encore 14 au lieu de 6. Une formule doit utiliser les cellules. »
- `=a2*2`, `= A2 * 2`, `=A2×2`, `=A2*0,5` → lus comme `=A2*2`, `=A2*0.5` (minuscules, espaces, ×, ÷,
  virgule décimale acceptés).
- `=MOYENNE(B2;B8)` → faux, comme aujourd'hui en choix : « Si les notes changent, ta formule donne 12
  au lieu de 11. »
- Division : `=A2/3` attendu, `=A2*0,33` → faux (valeurs exactes comparées, comme l'Atelier).

**Erreurs (message, pas de verdict « faux » sec).**

- `14` ou `A2*2` sans `=` → « Une formule commence par =. » (faux, message dit).
- `=A2**2`, `=MOYEN(B2:B8)` → le message du tableur de l'Atelier (formule illisible, fonction inconnue).
- `=B2+1` dans B2 → « Ta formule utilise sa propre cellule. »
- Formule qui cite une cellule vide (`=C2*2`) → « La cellule C2 est vide. »
- Case vide → « Tu n'as écrit aucune formule. »

**Corrigé.** La formule de l'élève (cadre vert ou rouge, message), la formule de l'auteur, « D'autres
formules sont justes. » et un petit tableau des essais : valeur de A2 → ce que donne ta formule → ce
qu'il fallait (comme `CalculCorrige`).

**Saisie.** Champ texte d'une ligne (pas MathLive), avec une rangée de touches `=  +  −  ×  ÷  (  )  :`
pour le téléphone.

### Questions à David

Réponse de David le 2026-11-30 aux quatre questions : « je te suis ». Q1 à Q4 validées telles que
proposées.

- **Q1. Syntaxe** : bloc ` ```tableur ` ci-dessus (grille en `|`, `?` = case, `attendu B2: =…`), d'accord ?
- **Q2. Plusieurs cellules `?`** (chaîne d'opérations de 6I1B-4 : B1 depuis A1, C1 depuis B1…) : une
  case par cellule, chacune jugée seule, les cellules qu'elle cite prenant les **valeurs justes** (une
  erreur en B1 ne rend pas C1 fausse). D'accord ?
- **Q3. Recopie vers le bas** (`$`, formule tirée sur une colonne) : hors de l'outil pour l'instant ;
  `$A$2` est accepté s'il donne les mêmes valeurs. D'accord ?
- **Q4. `=14`** (bon nombre, pas une formule) : faux avec le message ci-dessus. D'accord ?

## Historique

- 2026-11-30 : lot réservé (`pnpm outils lancer`), worktree prêt ; code relu (tableur de l'Atelier,
  modèle 5c092e43, juge de ` ```calcul `) ; phase 0 proposée ; validée par David (« je te suis »).
- 2026-11-30 : code (agent) — bloc ` ```tableur ` (parseur, juge `tableur-answer.ts` sur le tableur de
  l'Atelier via un Atelier vide, `tableur-moteur.ts` ; une case par cellule `?`), écran, corrigé, PDF,
  série d'automatismes, fiche du catalogue, parcours `e2e/verifs/bloc-tableur.spec.ts` (android,
  ordi-chrome : 4 verts) ; docs `ubumark.md`, `questions.md`, `fiches-et-pdf.md`,
  `utilitaires-et-demos.md`. Pas encore poussé ni relu.
- 2026-11-30 : décision C appliquée (agent) — calculateur propre au bloc `tableur-calcul.ts`
  (fractions exactes en `BigInt`, `^` à droite, `-A2^2` = −(A2²), SOMME MOYENNE MEDIANE MIN MAX SI
  ARRONDI), plus rien de `src/lib/atelier/` ; garde `tableur-sans-atelier.test.ts` ; mesure du code
  de correction : 435 Ko gzip avec le tableur, 429 Ko sans (549 Ko avec l'Atelier).
- 2026-11-30 : test de synchronisation `tableur-synchro-atelier.test.ts` (49 formules, bloc et
  Atelier identiques) ; écart unique `=2^3^2` (bloc 512, Atelier illisible), en attente de David ;
  `=-C2^2` : −49 dans les deux.
- 2026-11-30 : relecture du calculateur — fractions bornées à 1 000 bits (« Le résultat est trop
  grand. »), `%`, mots et SI alignés sur l'Atelier, écriture `≈ 1,27 × 10^30`, garde d'import
  durcie ; synchro : 76 formules sur plusieurs feuilles, écarts `=2^3^2` (décidé) et `=2^50%`.
