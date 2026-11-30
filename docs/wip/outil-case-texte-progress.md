---
title: Lot d'outils case-texte — journal
date: 2026-11-29
status: 101 livré (#3440) ; 103 codé, PR à ouvrir
---

# Lot `case-texte` (outils 101, puis 103)

## Reprendre ici

_Mis à jour le 2026-11-30, 103 codé sur la branche (PR à ouvrir)._

- **État** : 101 livré (#3440). 103 codé, testé, vu à l'écran, sur `feat/outil-case-texte` ; revue puis PR.
- **Prochaine action** : PR du 103 → CI → merge ; puis sur `main` : 103 au § 4 « Livré » d'`outils-manquants.md`, lot `case-texte` « fait » dans `outils-lots.md`, journal archivé (lot fini).
- **En attente de David** : rien.
- **Pièges en cours** : tests client en local → `--browser.headless` (le Chrome à fenêtre plante en SIGTRAP sans écran ouvert, 2026-11-30). Juge flou des cases texte = `isFuzzyTextMatch` (`src/lib/utils/text-answer.ts`).
- **Worktree / branche** : `../ubumaths-wt-outil-case-texte`, `feat/outil-case-texte`.

## Lot

- 101 : case texte à plusieurs réponses justes (« pavé » ou « pavé droit », « prisme » ou « prisme droit »). CM2-098, CM1-110, CM2-099.
- 103 : erreurs prévues sur une case texte (« sphère » pour une boule, « pyramide » pour un cône). CM2-098, CM1-109.
- Source : `idees-6e-espace` (journal archivé), modèle b80d1619 (variation 5, « Qui suis-je ? »).

## Vérification : l'outil 101 manque encore

- `src/lib/utils/answer-validator.ts` : `blank.type === 'text'` → `isFuzzyTextMatch(userAnswer, blank.expectedAnswer)`, une seule chaîne (casse et accents ignorés, une lettre d'écart tolérée dès 5 lettres).
- `src/lib/questions/template-schema.ts` (`blankSchema`) : aucun champ pour une seconde réponse juste.

## Phase 0 — outil 101

Proposition : un champ neuf dans la case, `alsoAccepted` (liste), à côté de `expectedAnswer`.

```json
{ "expectedAnswer": "pavé droit", "alsoAccepted": ["pavé"] }
```

- **Nominal** : l'élève écrit « pavé » ou « Pavé droit » → juste. Chaque réponse de la liste est jugée comme
  `expectedAnswer` aujourd'hui (majuscules, accents, une lettre d'écart dès 5 lettres : « pavé drot » juste).
- **Limite** : la correction montre `expectedAnswer` (la réponse « complète »). `alsoAccepted` accepte les
  `{{…}}` comme `expectedAnswer` (une liste par tirage, ex. `{{if:s==1|pavé|prisme}}`) ; une entrée vide
  après tirage est retirée.
- **Erreur (auteur)** : `alsoAccepted` sur une case qui n'est pas une case texte → refus au tirage
  (« ne va que dans une case texte ») ; une entrée égale à `expectedAnswer` → refus (doublon).
- **Erreur (élève)** : « prisme » quand l'attendu est « pavé droit » (avec `pavé` accepté) → faux, comme aujourd'hui.

Question à David : ce nom de champ et ces trois comportements te vont ?

Réponse de David (2026-11-30) : « je te suis » → validé tel quel.

## Outil 101 — fait

- `alsoAccepted` : `types.ts` (`TemplateBlank`, `InstanceBlank`), `template-schema.ts` (deux schémas, ≤ 10 entrées de ≤ 500 caractères).
- Générateur (`instance-generator.ts`) : entrées tirées comme l'attendu, vides retirées ; refus hors case texte tapée (`type !== 'text'` ou case d'un bloc) et en doublon de l'attendu (casse ignorée).
- Juge (`answer-validator.ts`, `isTextBlankMatch`) : l'attendu ou l'une des entrées, chacune avec `isFuzzyTextMatch`.
- Question publique (évaluation notée) : liste blanche de `public-question.ts`, le champ n'y passe pas.
- Atelier (`AnswerEditor.svelte`) : champ « Autres réponses justes, séparées par « ; » » sous la réponse d'une case texte.
- Tests : `generation-case-texte-reponses.test.ts` (15, 8 rouges avant le code), `AnswerEditor-autres-reponses.svelte.test.ts` (3).
- Rendu vu : `pnpm voir` de l'édition d'un modèle à case texte (champ sous la réponse, 0 erreur de console).
- Doc : `docs/systeme/questions.md`, ligne « Texte » du tableau des cases.

Revue `code-reviewer` (Opus), 6 constats, tous corrigés :

1. champ montré sur les cases de bloc et de tableau → `isTypedTextCase` (`assign-blank-indices.ts`), commun au générateur et à l'Atelier (`typedTextCases`) ;
2. `alsoAccepted` ignoré sans rien dire sur une case choix, figure ou tableau → refus dans la passe d'après (comme les erreurs prévues) ;
3. champ resté sur une case devenue calcul → bandeau « Retirer » dans l'Atelier ;
4. entrée tirée qui déplaçait les autres tirages → `errorRandom` ;
5. doublons jugés à la casse seule → `normalizeForFuzzy` (sorti dans `src/lib/utils/text-answer.ts`), contre l'attendu et entre entrées ;
6. entrée vide permise par Zod → `.trim().min(1)`.
   Preuve rouge : 5 nouveaux cas rouges sur le générateur d'avant.

## Phase 0 — outil 103

- **Nominal** : attendu « boule », erreur prévue « sphère » et son message ; l'élève tape « sphère » → faux, avec le message ; l'erreur compte sous son nom dans les types d'erreur du prof.
- **Q1** : l'erreur prévue se reconnaît avec la tolérance de la bonne réponse (casse, accents, une faute de frappe dès 5 lettres : « sphre » → message ; « cône » exact, accent mis à part).
- **Q2** : une erreur prévue que la correction jugerait juste (l'attendu ou une autre réponse juste, à une faute près) → le modèle refuse de se générer, message pour le prof.
- Case texte tapée seulement ; choix, figure, tableau restent refusés ; pas de « Jamais en QCM » sur une case texte.

Réponse de David (2026-11-30) : « je te suis » → Q1 et Q2 comme recommandé.

## Outil 103 — fait

- Générateur (`instance-generator.ts`) : case texte tapée (`isTypedTextCase`) → erreurs prévues résolues comme texte après `alsoAccepted` (`{{if:…}}`, même `errorRandom`), refus « serait jugée juste » par `isTextBlankMatch` ; les autres cases gardent leur refus (message élargi : « ou une case texte tapée »).
- Juge flou (`isFuzzyTextMatch`, Levenshtein) sorti d'`answer-validator.ts` dans `text-answer.ts` ; `isTextBlankMatch` exporté.
- `expected-errors.ts` (`blankExpecting`) : `alsoAccepted` retiré du juge de l'erreur prévue.
- Atelier : `ExpectedErrorsEditor` prend `textCase` (pas de « Jamais en QCM », exemples « sphère », « Sphère pour boule ») ; bandeau des erreurs orphelines : « ou une case texte ».
- Tests : `generation-case-texte-erreurs.test.ts` (20, 18 rouges avant le code), `AnswerEditor-erreurs-prevues.svelte.test.ts` (+2, 1 rouge avant le code).
- Rendu vu : `e2e/verifs/case-texte-erreur-prevue.spec.ts` (ordi-chrome, 3/3) : aperçu « Sphere » → « Faux » et le message sous la réponse ; « cube » sans le message ; éditeur avec l'erreur prévue, sans « Jamais en QCM ».
- Doc : `docs/systeme/questions.md` (ligne « Texte », erreurs prévues, éditeur).

Revue `code-reviewer` (Opus) : rien de bloquant ; 3 mineurs.

1. M1 : condition mal écrite dans une erreur prévue texte, message non situé → « Case i, erreur prévue k » (corrigé) ;
2. M2 : erreur prévue vide après tirage gardée (jamais déclenchée) → retirée, comme `alsoAccepted` ; la passe d'après ne refuse plus une case texte dont toutes les erreurs sont vides (corrigé) ;
3. M3 : une erreur tirée qui tombe sur la bonne réponse fait échouer le tirage (Q2) ; en série, la question est alors retirée sans bruit, comme pour un doublon d'`alsoAccepted`. Signalé à David, non changé.
   Preuve rouge : 2 nouveaux cas rouges avant la correction.
