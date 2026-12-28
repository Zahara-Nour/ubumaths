---
title: Mots proposés dans une case de texte (pool)
date: 2026-12-28
status: en cours
---

# Chantier `mots-proposes` — brancher `pool` dans la case de texte

## Reprendre ici

_Mis à jour le 2026-12-28, ouverture._

- **État** : récapitulatif validé par David le 2026-12-28 ; outil codé, testé et vu à l'écran ; modèle `b80d1619` prêt
  (`scripts/questions/mots-proposes/`).
- **Prochaine action** : PR, puis, **après la mise en prod de l'outil**, publication du modèle.
- **En attente de David** : `deploy:prod`, puis
  `pnpm tsx scripts/update-published-questions.ts --lot mots-proposes --publier` (d'abord sans `--publier`).
- **Pièges en cours** : publier le modèle avant l'outil n'afficherait rien ; clavier réel de l'iPhone non vu.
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
- **Q6**, quels modèles équiper ? **Tranché par David le 2026-12-28 : un seul**, `b80d1619` « Nommer un solide, prisme
  droit compris » (CM1, CM2). Vocabulaire (médiatrice, médiane…) : chantier suivant éventuel.
- **Vérifié en prod (lecture seule, 2026-12-28)** : 17 modèles publiés ont une case `[_]`, 0 brouillon, 0 `pool` ;
  `b80d1619` est le seul à attendre un mot, et dans sa **5e variation seulement** (« Qui suis-je ? ») ; les quatre autres
  sont des choix à cocher, inchangées.

## Récapitulatif des comportements (validé par David le 2026-12-28)

**Nominal**

1. Dès 2 lettres tapées, petite liste sous la case : les mots proposés dont un des mots commence par ces lettres (« dr »
   montre « prisme droit »), accents et casse ignorés, par ordre alphabétique (la bonne réponse ne se repère pas).
2. Toucher un mot, ou flèches puis Entrée : la case est remplie, la liste se ferme, rien n'est validé.
3. L'élève peut répondre un mot hors liste : jugé comme aujourd'hui.
4. Éditeur : champ « Mots proposés » sous « Autres réponses justes », séparés par « ; », `{{…}}` permis, case de texte
   tapée seulement ; deux aides : bonne réponse toujours ajoutée, 5 mots ou plus conseillés.

**Limite**

5. Moins de 2 lettres, ou aucun mot ne correspond : pas de liste, pas de message.
6. Mot déjà écrit en entier et seul restant : la liste se ferme.
7. Case jugée ou désactivée : jamais de liste. Sans mots proposés : la case ne change en rien.
8. Mot en double (accents et casse ignorés), ou bonne réponse déjà écrite par le prof : montré une fois.

**Erreur**

9. Moins de 3 mots différents, bonne réponse comprise : enregistrement refusé, avec la raison.
10. Mots proposés sur une case qui n'est pas une case de texte tapée : refusé, bouton « Retirer » dans l'éditeur (comme
    `alsoAccepted`).

**Contenu** : 5e variation de `b80d1619`, mots : boule, cône, cube, cylindre, pavé droit, prisme droit, pyramide, sphère.
Publication par David, une fois l'outil en prod.

## Fait (2026-12-28)

- `questions/word-pool.ts` (recherche, liste d'un tirage, minimum), schémas, générateur, `BlankInput.svelte`,
  `AnswerEditor.svelte`. Tests : `word-pool`, `generation-mots-proposes`, `BlankInput-mots-proposes`,
  `AnswerEditor-mots-proposes`, et à l'écran `e2e/verifs/mots-proposes.spec.ts` (téléphone, écran raccourci, ordinateur).
- **Évaluation** : la version publique d'une question est une liste blanche ; `pool` y est ajouté (sinon rien ne
  s'afficherait en évaluation). Trié, sans marque de la bonne réponse.
- Banc `/dev/carte-question` : cas « Un mot à écrire, mots proposés ».

## Relectures (2026-12-28, code et sécurité : aucun bloquant)

- Corrigé : l'écriture du prof est gardée (la casse de l'attendu le trahissait) ; les mots jugés justes comptent pour un
  dans le minimum de 3 ; réponse tirée (`{{…}}`) : le formulaire demande d'écrire toutes les réponses possibles (deux
  tirages comparés la désigneraient) ; iOS 16 sans `popover` ; case au bord droit ; focus d'un lecteur d'écran ; source
  de hasard à part ; « ; » dans un `{{…}}` (vaut aussi pour « Autres réponses justes »).
- Laissé : doublons nés de certains tirages seulement → le tirage échoue avec son message (comme `alsoAccepted`).
