---
title: Mots proposés dans une case de texte (pool)
date: 2026-12-28
status: en cours
---

# Chantier `mots-proposes` — brancher `pool` dans la case de texte

## Reprendre ici

_Mis à jour le 2026-12-28, ouverture._

- **État** : phase 0 commencée, rien de codé.
- **Prochaine action** : réponse de David à Q6, puis récapitulatif à valider.
- **En attente de David** : Q6 (modèles à équiper).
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
- **Q3**, où et comment ? **Tranché par David le 2026-12-28 : petite liste collée sous la case** (au-dessus s'il n'y a
  pas la place), par-dessus le texte, la même sur téléphone, tablette et ordinateur. Toucher un mot remplit la case et
  ferme la liste, sans valider. Flèches pour choisir, Entrée prend le mot choisi ; sans mot choisi, Entrée valide comme
  aujourd'hui ; Échap ferme. Aucun mot ne correspond : rien ne s'affiche, aucun message.
- **Q4**, bonne réponse absente des mots proposés ? **Tranché par David le 2026-12-28 : le site l'ajoute tout seul**, à
  chaque tirage, une seule fois si le prof l'a déjà écrite. L'éditeur le dit sous le champ : « La bonne réponse est
  toujours ajoutée aux mots proposés. »
- **Q5**, combien de mots au minimum ? **Tranché par David le 2026-12-28 : 3 mots différents, bonne réponse
  comprise** ; en dessous, enregistrement refusé avec la raison. Le champ conseille 5 mots ou plus.
- **Éditeur** (proposé avec Q6, à confirmer au récapitulatif) : champ « Mots proposés » sous « Autres réponses justes »,
  mots séparés par « ; », `{{…}}` permis, seulement sur une case de texte tapée.
- **Q6** : quels modèles équiper dans ce chantier ? _Posée._
- À faire ensuite : récapitulatif des comportements (nominal, limite, erreur), validation de David, puis tests.
