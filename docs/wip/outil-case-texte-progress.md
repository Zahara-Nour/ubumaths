---
title: Lot d'outils case-texte — journal
date: 2026-11-29
status: outil 101 codé, revue puis PR
---

# Lot `case-texte` (outils 101, puis 103)

## Reprendre ici

_Mis à jour le 2026-11-30, outil 101 codé._

- **État** : 101 codé (`alsoAccepted`), tests verts, rendu de l'Atelier vu ; revue puis PR.
- **Prochaine action** : PR du 101 → `pnpm pr:merger` ; puis phase 0 du 103 (erreurs prévues sur une case texte).
- **En attente de David** : rien.
- **Pièges en cours** : `{{if:…}}` utilise `|` : jamais de séparateur `|` dans une réponse ; champ de l'Atelier mis à jour à la sortie (`onchange`), sinon le « ; » final disparaît pendant la frappe.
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
