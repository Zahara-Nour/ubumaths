---
title: Écarts, lot typst-tableaux-figures
date: 2026-12-25
status: en cours, phase 0 de V390 à valider
---

# Écarts, lot typst-tableaux-figures

## Reprendre ici

_Mis à jour le 2026-12-25._

- **État** : V389 sorti du lot (limite déjà tranchée, voir plus bas). V390 reproduit, rien de codé.
- **Prochaine action** : dès la réponse de David à la phase 0, tests rouges, puis correctif dans `typstText` (`src/lib/geometry-core/rendering/export-typst.ts`).
- **En attente de David** : le choix de la phase 0 de V390.
- **Pièges** : le corrigé (Shantell Sans, Chiphre Math) est juste et doit le rester ; New Computer Modern dessine ϑ même en italique, seul le mode formule donne θ.
- **Worktree** : `../ubumaths-wt-ecarts-typst-tableaux-figures`, branche `fix/ecarts-typst-tableaux-figures`.

## V389 : sorti du lot, sans code

Le « 0 » sur une borne d'un tableau de signes manque au PDF parce que vartable 0.2.1 n'y dessine que
la double barre : un « 0 » final fait planter la compilation, un « 0 » initial est ignoré. David a
choisi le 2026-11-05 de laisser la borne sans marque jusqu'à la montée de vartable, jamais par un
patch local ([outils-manquants.md](outils-manquants.md)). Rangé dans « Suspendus ou reportés ».

## V390 : phase 0

Rendu comparé avec le compilateur de prod (`compile-prod.mjs`), 2026-12-25 : en texte simple,
l'énoncé dessine ϑ ; en formule, θ. Les autres minuscules grecques changent seulement de droites à
penchées ; κ change aussi un peu de dessin.

- **Nominal** : `texte(…, "θ")` s'imprime comme le θ des formules du texte.
- **Limite** : étiquette mêlée (`"a + δ"`) : seule la lettre grecque passe en formule, le reste ne bouge pas.
- **Inchangé** : majuscules grecques (Ω), noms de points, étiquettes sans lettre grecque, écran, descriptions.
- **Choix à faire** : (A) toutes les minuscules grecques des étiquettes, (B) θ seul.
