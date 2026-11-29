---
title: Lot d'outils case-texte — journal
date: 2026-11-29
status: phase 0 de l'outil 101 posée, en attente de David
---

# Lot `case-texte` (outils 101, puis 103)

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture du lot._

- **État** : outil 101 (plusieurs réponses justes dans une case texte) vérifié manquant ; phase 0 posée à David.
- **Prochaine action** : réponse de David à la phase 0 du 101, puis tests rouges.
- **En attente de David** : syntaxe d'auteur et comportements du 101 (§ Phase 0 — outil 101).
- **Pièges en cours** : ne pas utiliser `|` dans `expectedAnswer` (déjà pris par `{{if:…|…}}`).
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
