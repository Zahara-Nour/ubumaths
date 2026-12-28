---
title: Mots proposés dans une case de texte (pool)
date: 2026-12-28
status: en cours
---

# Chantier `mots-proposes` — brancher `pool` dans la case de texte

## Reprendre ici

_Mis à jour le 2026-12-28, ouverture._

- **État** : phase 0 commencée, rien de codé.
- **Prochaine action** : réponse de David à Q3, puis les questions suivantes, une à la fois.
- **En attente de David** : Q3 (affichage, téléphone et clavier).
- **Pièges en cours** : `pool` n'est lu par aucun composant ; la recopie dans l'instance ne résout pas les `{{…}}`.
- **Worktree / branche** : `../ubumaths-wt-mots-proposes`, `feat/mots-proposes`.

## Constat (2026-12-28)

- `pool` : déclaré (`questions/types.ts`), accepté (`template-schema.ts`), recopié tel quel (`instance-generator.ts`) ;
  ni `BlankInput.svelte` ni l'éditeur (`AnswerEditor.svelte`) ne le connaissent.
- Plus aucun modèle publié ne s'en sert (V430, #4743).
- Déjà là pour montrer les mots : bloc `choix` (cocher) et bloc `trous` (étiquettes à placer, avec intrus).
- La case de texte ignore déjà casse et accents, tolère une lettre d'écart dès 5 lettres, et accepte `alsoAccepted`.
- Base locale (peut retarder sur la prod) : 18 modèles publiés ont une case `[_]` ; presque tous attendent un nombre.
  Seuls à attendre un mot : « Nommer un solide, prisme droit compris » (CM1) et `0113c53d`, passé depuis aux choix.

## Phase 0

- **Q1**, quand les mots apparaissent-ils ? **Tranché par David le 2026-12-28 : A, pendant la frappe.** L'élève
  retrouve le mot, la liste l'aide à l'écrire. Écartés : dès l'entrée dans la case (l'élève choisirait parmi des mots
  montrés, comme avec les choix à cocher) ; toujours visibles (déjà le bloc `trous`).
- **Q2**, à partir de combien de lettres ? **Tranché par David le 2026-12-28 : 2 lettres**, accents et casse ignorés
  (« co » montre « cône »). Une lettre au hasard ne doit pas dévoiler la moitié de la liste.
- **Q3** : où et comment les mots s'affichent (téléphone, clavier) ? _Posée._
- À poser ensuite : éditeur de modèle, garde-fous (bonne réponse absente de la liste…), modèles à équiper.
