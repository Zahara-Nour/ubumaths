---
title: Lot d'écarts ubumark-listes (V388)
date: 2026-12-25
status: en cours
---

# Lot d'écarts `ubumark-listes`

## Reprendre ici

- **État** : phase 0 validée par David le 2026-12-25 ; V388 et le second défaut corrigés, revue faite, PR ouverte.
- **Prochaine action** : merger quand la CI est verte, puis clore le lot (registre, `ecarts-lots.md`, archivage de ce journal).
- **En attente de David** : rien.
- **Pièges** : tester au-delà de `src/lib/ubumark` (`worksheets`, `typst`, `questions`) ; corriger seulement le rattachement casserait les tableaux (voir « Second défaut ») ; les lignes vides d'un bloc de code doivent rester.
- **Worktree** : `../ubumaths-wt-ecarts-ubumark-listes`, branche `fix/ecarts-ubumark-listes`.

## Phase 0 (validée par David le 2026-12-25)

- **Nominal** : dans une sous-question, un paragraphe écrit après des puces et aligné sur leur tiret (ou moins en retrait) appartient à la sous-question, pas à la dernière puce. À l'écran comme au PDF.
- **Limite** : un paragraphe plus en retrait que le tiret reste dans la puce. Un tableau, un graphique ou un bloc de code placé là reste entier.
- **Erreur** : aucun message neuf ; un texte mal aligné reste affiché.

## Cause

`parseList` calcule la marge d'un item en supposant tous ses parents du même type : une puce de
niveau 2 attend son texte à 6 espaces, or 6 est la marge de la sous-question numérotée (3 + 3).
Correction essayée hors du dépôt : retenir la colonne du marqueur ; une ligne à cette colonne ou
avant, hors bloc de code, va au parent.

## Second défaut, à corriger avec

Les paragraphes écrits après une sous-liste (`lateContinations`) sont rangés ligne par ligne : un
tableau devient un paragraphe par ligne, et un bloc de code perd ses lignes vides. C'est déjà vrai
au premier niveau (sonde `parseMarkdown`, 2026-12-25). Sans cette correction, V388 corrigé
casserait le tableau de `data/fiches/dm-vacances-eam-1spe/sol/E1-guided.md`.
Correction : garder ensemble les lignes d'un même tableau et celles d'un bloc de code, lignes vides
comprises. Pas toutes les lignes qui se suivent : la revue a montré qu'une image collée à un tableau
s'afficherait en texte brut.

## Mesures (2026-12-25, prototype contre code actuel)

- Dépôt hors `docs/` : 67 475 listes lues. V388 seul en change 21 (3 annales, 18 fichiers de
  corrigés guidés, fr et en). Les 13 fichiers français lus un à un : chaque paragraphe déplacé conclut la
  sous-question, aucun ne visait la puce. Les 8 fichiers `sol-en` n'ont pas été relus.
- Second défaut : 11 listes de plus, dont 2 annales (formule sur plusieurs lignes, tableau de
  variations), une fixture de test, et des fichiers de travail (plans, skills).
- Prod (comptage par motif, approché) : 16 exercices ont la forme de V388 ; aucun modèle de
  question, aucune énigme ; aucun exercice trouvé avec un tableau après des puces au premier niveau.
- Code final contre code d'avant : 22 listes changent, les 21 de V388 et une annale dont le tableau de
  variations retrouve ses lignes vides. Les mesures du second défaut ci-dessus datent du prototype.

## Vérifié (2026-12-25)

- Tests du module ubumark verts ; rendu regardé à l'écran (`pnpm voir`, page jetable) et au PDF
  (corrigé E1 du DM 1re spé, compilateur de la prod) avant les retouches de la revue.
- Revue `code-reviewer` : quatre régressions trouvées (image, formule, accents graves en ligne, saut
  de ligne dur), corrigées, un test pour chacune.
- CI rouge au premier passage : la clôture d'une courbe dans un bloc `associer` fermait le bloc
  extérieur. Corrigé (une clôture plus en retrait que l'ouverture ne ferme pas), avec son test.
