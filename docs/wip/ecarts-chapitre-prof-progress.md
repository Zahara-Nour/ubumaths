---
title: Lot d'écarts chapitre-prof (D66, D67)
date: 2026-12-27
status: phase 0, attend la réponse de David
---

# Lot `chapitre-prof` : D66, D67

## Reprendre ici

- **État** : les deux écarts sont vérifiés dans le code, encore vrais. Rien n'est codé.
- **Prochaine action** : avec l'accord de David sur la phase 0, tests rouges puis correction, une seule PR.
- **En attente de David** : valider la phase 0 ci-dessous.
- **Pièges** : la page passe `data.checklistItems` en entier au plan ET au tableau ; ne filtrer que pour le
  tableau. Un élément masqué n'est jamais publié : `publishedAt` suffit.
- **Worktree** : `../ubumaths-wt-ecarts-chapitre-prof`, branche `fix/ecarts-chapitre-prof`.

## Phase 0 (proposée le 2026-12-27, pas encore validée)

### D66 : « Progression des élèves »

- **Nominal** : le tableau montre et compte seulement les objectifs publiés. Exemple : 4 publiés, 6 préparés,
  un élève a réussi les 4 : 100 % (aujourd'hui 40 %).
- **Limite** : un objectif retiré de la publication quitte le tableau ; republié, il revient avec les réussites
  des élèves, rien n'est effacé.
- **Limite** : aucun objectif publié : « Aucun objectif publié dans ce chapitre. » à la place du tableau.
- Le plan du chapitre, au-dessus, montre toujours tout au prof.

### D67 : boîte de l'objectif

- « Ce que **le** Galopin doit savoir faire à la fin du chapitre. », comme partout ailleurs sur le site
  (« le Galopin », « du Galopin »). C'est la seule élision fautive trouvée devant ce mot.
