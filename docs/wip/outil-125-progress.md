---
title: Outil 125 — nombre aléatoire dans le programme de calcul à écrire
date: 2026-12-23
status: phase 0 écrite, en attente de la réponse de David
---

# Outil 125 : « nombre aléatoire entre a et b » dans le bloc `calcul`

## Reprendre ici

- **État** : phase 0 écrite (ci-dessous), rien de codé.
- **Prochaine action** : après la réponse de David, tests rouges (interpréteur, notation, jugement), puis code.
- **En attente de David** : validation de la phase 0, surtout la façon de juger (§ Jugement).
- **Pièges** : la tortue de 3e partage le moteur et la notation du calcul (ne pas lui donner le bloc
  sans le dire) ; `nombre` et `et` sont déjà des mots de la notation ; `CalculCorrige` rejoue les
  programmes de son côté (tableau par nombre d'essai).
- **Worktree** : `../ubumaths-wt-outil-125`, branche `feat/outil-125`.

## Constat dans le code (2026-12-23)

- `calcul/interpreteur.ts`, `notation.ts`, `toolbox.ts` : aucun tirage au hasard. L'outil manque bien.
- La page « Blocs » et les exercices de blocs l'ont déjà (`math_random_int`, `programme/interpreteur.ts`,
  bornes comprises, ordre indifférent). Les exercices comparent la solution et l'élève avec **les mêmes
  tirages dans le même ordre** (`exercices/verification.ts`).
- Le jugement actuel de `calcul` compare les nombres affichés, essai par essai : inutilisable tel quel
  avec du hasard.
- Points du programme : 3-034 (simuler des expériences indépendantes), 3-051 (écrire un programme).

## Phase 0 (proposée, NON validée)

**Nominal**

1. Bloc « nombre aléatoire entre [1] et [6] », catégorie Calcul, niveau 3e seulement (questions déjà
   publiées de 3e comprises). Entier, bornes comprises, ordre des bornes indifférent.
2. « Lancer » tire de nouveaux nombres à chaque fois. Programme qui tire au hasard sans « nombre
   choisi » : le champ « Essayer avec » disparaît.
3. Auteur : `attendu: afficher nombre aléatoire entre 1 et 6 + nombre aléatoire entre 1 et 6`
   (niveau: 3e) ; une borne calculée se met entre parenthèses, comme pour `reste de a par b`.

**Jugement** (recommandation : mêmes résultats possibles avec les mêmes chances)

4. Peu de tirages (deux dés : 36 cas) : tous les cas sont énumérés, comparaison exacte.
5. Trop de cas (100 lancers) : les deux programmes sont lancés plusieurs centaines de fois, avec des
   tirages fixés (même réponse = même verdict), et leurs résultats sont comparés. Un écart minuscule
   de probabilité peut passer.
6. Écarté : mêmes tirages dans le même ordre (faux pour un élève qui lance ses dés dans un autre ordre).

**Limite et erreur**

7. Borne non entière : arrêt avec « il faut deux nombres entiers ». Limite de 10 000 pas gardée
   (à mesurer pour 1 000 lancers).
8. Corrigé : les résultats possibles et leurs chances, pour l'élève et pour l'attendu, à la place du
   tableau par nombre choisi ; en moyennes quand il y a trop de cas.
9. Attendu sans hasard, élève avec hasard (ou l'inverse) : faux, avec un message qui le dit.

**Hors du lot** : le bloc dans la tortue ; les modèles de questions qui s'en serviront.
